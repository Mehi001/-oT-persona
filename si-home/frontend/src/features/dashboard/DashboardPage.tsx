// TƏLƏB (xarici fayl): FailSafeBannerStub import yolu və props-u mənə məlum deyil.
//   Fərz: '../../shared/ui/FailSafeBannerStub', default export, props: { reason: string }.
//   Fərqlidirsə yalnız aşağıdakı import və <FailSafeBannerStub .../> sətri dəyişdirilməlidir.
// FRAZA: GET /api/dashboard/status → DashboardStatus, GET /health → { status: string }.
import { useCallback, useEffect, useState, useSyncExternalStore } from 'react';
import {
  apiFetch,
  describeError,
  getLatencyStats,
  subscribeLatency,
  toErrorResponse,
  type ErrorResponse,
} from '../../shared/api/client';
import FailSafeBannerStub from '../../shared/components/FailSafeBannerStub';

interface DashboardStatus {
  mode: 'normal' | 'failsafe';
  [key: string]: unknown;
}
interface Health {
  status: string;
}

const POLL_MS = 5000;

export default function DashboardPage() {
  const [status, setStatus] = useState<DashboardStatus | null>(null);
  const [health, setHealth] = useState<Health | null>(null);
  const [errors, setErrors] = useState<ErrorResponse[]>([]);
  const [forbidden, setForbidden] = useState(false);
  const latency = useSyncExternalStore(subscribeLatency, getLatencyStats);


  const refresh = useCallback(async (signal: AbortSignal) => {
    const [s, h] = await Promise.allSettled([
      apiFetch<DashboardStatus>('/api/dashboard/status', { signal }),
      apiFetch<Health>('/health', { signal }),
    ]);
    if (signal.aborted) return;

    const errs: ErrorResponse[] = [];
    if (s.status === 'fulfilled') setStatus(s.value);
    else errs.push(toErrorResponse(s.reason));
    if (h.status === 'fulfilled') setHealth(h.value);
    else errs.push(toErrorResponse(h.reason));

    setErrors(errs);
    setForbidden(errs.some((e) => e.status === 403));
  }, []);

  useEffect(() => {
    const ac = new AbortController();
    void refresh(ac.signal);
    if (forbidden) return () => ac.abort(); // 403 → polling dayandırılır, retry yoxdur
    const t = setInterval(() => void refresh(ac.signal), POLL_MS);
    return () => {
      ac.abort();
      clearInterval(t);
    };
  }, [refresh, forbidden]);

  const failSafeReason = forbidden
    ? errors.filter((e) => e.status === 403).map(describeError).join(' | ')
    : status?.mode === 'failsafe'

      ? 'Sistem FailSafe rejimindədir'
      : health && health.status !== 'ok'
        ? `Health: ${health.status}`
        : errors.length > 0
          ? errors.map(describeError).join(' | ')
          : null;

  return (
    <main>
      <h1>Dashboard</h1>

      {failSafeReason && <FailSafeBannerStub reason={failSafeReason} />}

      <section aria-label="Status">
        <h2>Status</h2>
        <pre>{status ? JSON.stringify(status, null, 2) : '—'}</pre>
      </section>

      <section aria-label="Health">
        <h2>Health</h2>
        <p>{health?.status ?? '—'}</p>
      </section>

      <section aria-label="Latency">
        <h2>Latency</h2>
        <p>
          Son: {latency.last ? `${latency.last.total_ms.toFixed(1)} ms (${latency.last.path})` : '—'}
          {' | '}Adapter: {latency.last?.adapter_ms != null ? `${latency.last.adapter_ms.toFixed(1)} ms` : '—'}
          {' | '}Orta: {latency.samples ? `${latency.avg_ms.toFixed(1)} ms` : '—'} ({latency.samples} ölçmə)
        </p>
      </section>
    </main>

  );
}
