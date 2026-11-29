// TƏLƏB (xarici fayl): vite.config.ts-də server.proxy olmalıdır, bu fayl onu dəyişmir:
//   server: { proxy: { '/api': 'http://<BE_HOST>:<PORT>', '/health': 'http://<BE_HOST>:<PORT>' } }
// FRAZA: backend xəta gövdəsi { code?, message?, detail?, request_id? } formatında qəbul edilir.
// FRAZA: JSON-RPC endpoint-i POST /api/rpc, adapter latency başlığı X-Adapter-Latency-Ms (yoxdursa null).

const VLAN_ID = '20'; // Default-Deny: hər sorğuda sabit, çağıran override edə bilməz
const RPC_PATH = '/api/rpc';
const MAX_RETRIES = 2;
const RETRY_DELAY_MS = 300;
const LATENCY_WINDOW = 50;

export interface ErrorResponse {
  status: number; // HTTP status (0 = şəbəkə xətası)
  code: string;
  message: string;
  detail?: unknown;
  retryable: boolean;
  rpc_code?: number;
  request_id?: string;
}

export class ApiError extends Error {
  readonly error: ErrorResponse;
  constructor(error: ErrorResponse) {
    super(error.message);
    this.name = 'ApiError';
    this.error = error;
  }
}

export const isApiError = (e: unknown): e is ApiError => e instanceof ApiError;


export const toErrorResponse = (e: unknown): ErrorResponse =>
  isApiError(e)
    ? e.error
    : { status: 0, code: 'UNKNOWN', message: e instanceof Error ? e.message : String(e), retryable: false };

export function describeError(e: ErrorResponse): string {
  if (e.status === 403) return `Giriş qadağandır (403) [${e.code}]: ${e.message}`;
  if (e.rpc_code === -32601) return `RPC metodu tapılmadı (-32601): ${e.message}`;
  if (e.rpc_code === -32602) return `RPC parametrləri yanlışdır (-32602): ${e.message}`;
  if (e.status === 0) return `Şəbəkə xətası: ${e.message}`;
  return `Xəta ${e.status} [${e.code}]: ${e.message}`;
}

// ---- Latency (I5) ----
export interface LatencySample {
  path: string;
  total_ms: number;
  adapter_ms: number | null;
  at: number;
}
export interface LatencyStats {
  last: LatencySample | null;
  avg_ms: number;
  samples: number;
}

let samples: LatencySample[] = [];
let stats: LatencyStats = { last: null, avg_ms: 0, samples: 0 };
const listeners = new Set<() => void>();

function recordLatency(s: LatencySample) {

  samples = [...samples, s].slice(-LATENCY_WINDOW);
  stats = {
    last: s,
    avg_ms: samples.reduce((a, x) => a + x.total_ms, 0) / samples.length,
    samples: samples.length,
  };
  listeners.forEach((l) => l());
}

export const subscribeLatency = (l: () => void) => {
  listeners.add(l);
  return () => listeners.delete(l);
};
export const getLatencyStats = (): LatencyStats => stats;

// ---- apiFetch ----
const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));

async function parseError(res: Response): Promise<ErrorResponse> {
  let body: Record<string, unknown> = {};
  try {
    body = await res.json();
  } catch {
    /* gövdə JSON deyil */
  }
  const detail = body.detail;
  return {
    status: res.status,
    code: typeof body.code === 'string' ? body.code : `HTTP_${res.status}`,
    message:
      typeof body.message === 'string'
        ? body.message

        : typeof detail === 'string'
          ? detail
          : res.statusText || 'Naməlum xəta',
    detail,
    retryable: res.status >= 502 && res.status <= 504, // 4xx (xüsusən 403) heç vaxt retry olunmur
    request_id: typeof body.request_id === 'string' ? body.request_id : res.headers.get('X-Request-ID') ?? undefined,
  };
}

export async function apiFetch<T>(path: string, init: RequestInit = {}): Promise<T> {
  const headers = new Headers(init.headers);
  headers.set('Accept', 'application/json');
  if (init.body !== undefined && !headers.has('Content-Type')) headers.set('Content-Type', 'application/json');
  headers.set('X-VLAN-ID', VLAN_ID);

  const idempotent = (init.method ?? 'GET').toUpperCase() === 'GET';

  for (let attempt = 0; ; attempt++) {
    const t0 = performance.now();
    let res: Response;
    try {
      res = await fetch(path, { ...init, headers });
    } catch (e) {
      if (init.signal?.aborted) throw e;
      if (idempotent && attempt < MAX_RETRIES) {
        await sleep(RETRY_DELAY_MS * (attempt + 1));
        continue;
      }
      throw new ApiError({
        status: 0,
        code: 'NETWORK_ERROR',
        message: e instanceof Error ? e.message : 'Şəbəkə xətası',

        retryable: false,
      });
    }

    const adapter = res.headers.get('X-Adapter-Latency-Ms');
    recordLatency({
      path,
      total_ms: performance.now() - t0,
      adapter_ms: adapter !== null && !Number.isNaN(Number(adapter)) ? Number(adapter) : null,
      at: Date.now(),
    });

    if (res.ok) return (res.status === 204 ? undefined : await res.json()) as T;

    const err = await parseError(res);
    if (err.retryable && idempotent && attempt < MAX_RETRIES) {
      await sleep(RETRY_DELAY_MS * (attempt + 1));
      continue;
    }
    throw new ApiError(err);
  }
}

// ---- JSON-RPC ----
interface RpcResponse<T> {
  jsonrpc: '2.0';
  id: string | number | null;
  result?: T;
  error?: { code: number; message: string; data?: unknown };
}

const RPC_CODES: Record<number, string> = {

  [-32601]: 'METHOD_NOT_FOUND',
  [-32602]: 'INVALID_PARAMS',
};

let rpcSeq = 0;

export async function rpcCall<T>(
  method: string,
  params: Record<string, unknown>,
  id: string | number = ++rpcSeq,
): Promise<T> {
  const res = await apiFetch<RpcResponse<T>>(RPC_PATH, {
    method: 'POST',
    body: JSON.stringify({ jsonrpc: '2.0', method, params, id }),
  });
  if (res.error) {
    throw new ApiError({
      status: 200,
      code: RPC_CODES[res.error.code] ?? `RPC_${res.error.code}`,
      message: res.error.message,
      detail: res.error.data,
      retryable: false,
      rpc_code: res.error.code,
    });
  }
  return res.result as T;
}
