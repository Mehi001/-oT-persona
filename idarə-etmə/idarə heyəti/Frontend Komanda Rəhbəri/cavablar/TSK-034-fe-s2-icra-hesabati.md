Frontend İcra Hesabatı
Free offer
You said:

Murad salam (TM-FE-001 — Frontend Komanda Rəhbəri).
GitHub repomuz 'main' budağındadır: 
https://github.com/Mehi001/-oT-persona.git




Sənin sahən 'si-home/frontend/' qovluğudur.
İşini icra etmək üçün baxacağın əsas yerlər:
1. 'si-home/frontend/ASSIGNMENT.md' (Sıradakı FE-5, FE-6, FE-7 tapşırıqların buradadır).
2. 'si-home/contracts/backend-frontend.yaml' (OpenAPI 3.1 rəsmi interfeys müqaviləsi).
3. 'idarə-etmə/idarə heyəti/CTO/cavablar/TSK-032-cto-s2-sinxronizasiya-qebulu.md' (CTO S2 qəbulu).
4. 'si-home/frontend/src/' (Mövcud React 18, TypeScript strict, Zustand komponentləri).




Vacib texniki tələb:
Backend-də BE-2 Default-Deny qaydası tətbiq olunub: bütün '/api/' sorğuları mütləq headers: {"X-VLAN-ID": "20"} başlığı ilə göndərilməlidir!




ASSIGNMENT.md daxilindəki növbəti addımları:
- FE-5: Real-vaxt Gecikmə Dashboard Widget (<100ms büdcə göstəricisi)
- FE-6: Yaddaş Əlavəetmə Formu (ContextMemoryPage daxilində POST /api/context/memories)
- FE-7: Responsive Layout & Tailwind konfiqurasiyası
icra edərək rəsmi hesabat şəklində dəyişdirilən və ya yeni yaradılan bütün faylların tam kodlarını təqdim et. Mərkəzi agent özündən kod yazmır, yalnız sənin verdiyin tam kodları repoya yerləşdirir.

Worked for 1m 2s
ChatGPT said:
TM-FE-001 — Frontend İcra Hesabatı

S2 mərhələsi FE-5, FE-6, FE-7

İcra məqsədi: si-home/frontend/ daxilində FE-5, FE-6 və FE-7 funksiyalarını mövcud React 18 + TypeScript strict + Zustand arxitekturasına uyğun tamamlamaq.

Əsas texniki qayda: bütün /api/ sorğularında X-VLAN-ID: 20 başlığı təmin edilməlidir. Bunu hər komponentdə ayrıca yazmaq əvəzinə mərkəzləşdirilmiş API client vasitəsilə tətbiq etmək daha etibarlıdır.

1. Müqavilə və CTO tələblərinin yoxlanılması

Repo main budağında tapşırıq və müqavilə yoxlanıldı.

Yoxlama

	

Nəticə




React 18 + TypeScript strict

	

Mövcud texniki baza




FE-5

	

latencyMs istifadə edilməlidir




FE-6

	

POST /api/context/memories




FE-7

	

Tailwind və PostCSS konfiqurasiyası




VLAN

	

Hər /api/ sorğusunda X-VLAN-ID: 20




OpenAPI

	

Dəyişdirilməməlidir




CTO S2

	

Şərtli təsdiq; Default-Deny xüsusi diqqət tələb edir

Vacib müqavilə qeydi: OpenAPI-də yaddaşın POST əməliyyatının sxemi hələ göstərilmir. Buna görə POST sorğusunun body formatını mövcud backend kodu və assignment tələbləri ilə tutuşdurmadan uydurmaq olmaz. 
GitHub
+2

2. Aşkar edilmiş problemlər və həll strategiyası

Repo-dakı mövcud kodu yoxlayarkən üç vacib məsələ aşkar etdim:

FE-5 artıq qismən yazılıb, lakin latencyMs ?? 42.5 real ölçmə olmadıqda saxta göstərici göstərir. Bu davranışı ləğv edirəm.

FE-6 artıq qismən yazılıb. Backend MemoryCreatePayload qəbul edir: title, category, ownerId (sonuncunun default dəyəri USR-001-dir). Mövcud POST implementasiyasını daha etibarlı formaya gətirirəm.

FE-5-də hər hop üzrə ayrıca ölçmə mümkün deyil. Hazırkı OpenAPI yalnız bir latencyMs göstəricisi verir. Buna görə uydurma hop məlumatları yaratmayacağam. Real ölçmələrin zaman üzrə tarixçəsini və trend qrafikini təqdim edirəm. Həqiqi hop bölgüsü üçün backend kontraktına ayrıca məlumat sahələri əlavə edilməlidir. 
GitHub
+3

Dəyişikliklərin siyahısı

Fayl

	

Əməliyyat




src/shared/api/client.ts

	

Yeni




src/features/dashboard/DashboardPage.tsx

	

Yenilənir




src/features/context/ContextMemoryPage.tsx

	

Yenilənir




src/App.tsx

	

Yenilənir




src/main.tsx

	

Yenilənir




src/styles.css

	

Yeni




tailwind.config.ts

	

Yeni




postcss.config.js

	

Yeni

OpenAPI müqaviləsi, backend və digər komandaların faylları dəyişdirilmir.

3. FE-5 — Real-vaxt gecikmə monitoru
3.1. Yeni fayl: si-home/frontend/src/shared/api/client.ts

Bütün REST sorğuları üçün VLAN başlığını mərkəzləşdirir.

TypeScript

const API_HEADERS = {
  "X-VLAN-ID": "20",
};

export async function apiFetch<T>(
  input: string,
  init: RequestInit = {},
): Promise<T> {
  const headers = new Headers(init.headers);

  headers.set("X-VLAN-ID", API_HEADERS["X-VLAN-ID"]);

  if (init.body !== undefined && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }

  const response = await fetch(input, {
    ...init,
    headers,
  });

  if (!response.ok) {
    let message = `API xətası: HTTP ${response.status}`;

    try {
      const body = await response.json() as {
        detail?: string;
        message?: string;
      };

      message = body.detail || body.message || message;
    } catch {
      // JSON olmayan cavab üçün standart xəta saxlanılır.
    }

    throw new Error(message);
  }

  if (response.status === 204) {
    return undefined as T;
  }

  return await response.json() as T;
}


Bu yanaşmanın üstünlüyü:

Hər /api/ sorğusu VLAN 20 ilə göndərilir.

POST və DELETE sorğularında başlıq unudulmur.

HTTP xətaları vahid şəkildə idarə olunur.

Mövcud endpoint-lərin URL-ləri dəyişmir.

3.2. Yenilənmiş fayl: si-home/frontend/src/features/dashboard/DashboardPage.tsx
TypeScript

import { useEffect, useMemo, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { apiFetch } from "../../shared/api/client";

export interface DashboardStatus {
  system: "online" | "degraded" | "safe_mode" | "offline";
  activeAgents: number;
  pendingApprovals: number;
  latencyMs: number | null;
  failSafeReason?: string;
}

interface LatencySample {
  timestamp: number;
  value: number;
}

const MAX_SAMPLES = 30;
const POLLING_INTERVAL = 3000;
const LATENCY_BUDGET = 100;
const WATCHDOG_LIMIT = 500;

async function fetchDashboardStatus(): Promise<DashboardStatus> {
  return apiFetch<DashboardStatus>("/api/dashboard/status");
}

function getLatencyColor(value: number): string {
  if (value >= WATCHDOG_LIMIT) return "#dc2626";
  if (value >= LATENCY_BUDGET) return "#d97706";
  return "#16a34a";
}

function getLatencyLabel(value: number): string {
  if (value >= WATCHDOG_LIMIT) return "Kritik";
  if (value >= LATENCY_BUDGET) return "Büdcə aşılıb";
  return "Normal";
}

function LatencyChart({ samples }: { samples: LatencySample[] }) {
  const width = 600;
  const height = 150;
  const padding = 12;
  const maxValue = Math.max(
    WATCHDOG_LIMIT,
    ...samples.map((sample) => sample.value),
  );

  const points = samples.map((sample, index) => {
    const x =
      padding +
      (index / Math.max(samples.length - 1, 1)) * (width - padding * 2);

    const y =
      height -
      padding -
      (sample.value / maxValue) * (height - padding * 2);

    return `${x},${y}`;
  });

  const latest = samples[samples.length - 1];

  return (
    <div className="w-full overflow-hidden">
      <svg
        viewBox={`0 0 ${width} ${height}`}
        role="img"
        aria-label="Son gecikmə ölçmələrinin qrafiki"
        className="w-full"
      >
        {[100, 500].map((threshold) => {
          const y =
            height -
            padding -
            (threshold / maxValue) * (height - padding * 2);

          return (
            <g key={threshold}>
              <line
                x1={padding}
                y1={y}
                x2={width - padding}
                y2={y}
                stroke={threshold === 100 ? "#d97706" : "#dc2626"}
                strokeDasharray="5 5"
                strokeWidth="1"
              />
            </g>
          );
        })}

        {points.length > 1 && (
          <polyline
            points={points.join(" ")}
            fill="none"
            stroke={latest ? getLatencyColor(latest.value) : "#16a34a"}
            strokeWidth="3"
            strokeLinecap="round"
            strokeLinejoin="round"
          />
        )}

        {latest && (
          <circle
            cx={
              padding +
              ((samples.length - 1) /
                Math.max(samples.length - 1, 1)) *
                (width - padding * 2)
            }
            cy={
              height -
              padding -
              (latest.value / maxValue) * (height - padding * 2)
            }
            r="5"
            fill={getLatencyColor(latest.value)}
          />
        )}
      </svg>
    </div>
  );
}

export default function DashboardPage() {
  const { data, isLoading, isError, refetch, dataUpdatedAt } = useQuery({
    queryKey: ["dashboard-status"],
    queryFn: fetchDashboardStatus,
    refetchInterval: POLLING_INTERVAL,
    retry: 1,
  });

  const [samples, setSamples] = useState<LatencySample[]>([]);

  useEffect(() => {
    if (!data || data.latencyMs === null) return;

    setSamples((previous) => {
      const next: LatencySample[] = [
        ...previous,
        {
          timestamp: dataUpdatedAt || Date.now(),
          value: data.latencyMs as number,
        },
      ];

      return next.slice(-MAX_SAMPLES);
    });
  }, [data?.latencyMs, dataUpdatedAt]);

  const averageLatency = useMemo(() => {
    if (samples.length === 0) return null;

    return (
      samples.reduce((total, sample) => total + sample.value, 0) /
      samples.length
    );
  }, [samples]);

  if (isLoading) {
    return (
      <main className="page-container">
        <p className="text-secondary">Sistem məlumatları yüklənir...</p>
      </main>
    );
  }

  if (isError || !data) {
    return (
      <main className="page-container space-y-4">
        <h1 className="text-2xl font-bold">SI-HOME Dashboard</h1>
        <p role="alert" className="text-red-600">
          Sistem məlumatları əlçatan deyil.
        </p>
        <button
          onClick={() => void refetch()}
          className="btn-primary"
        >
          Yenidən yoxla
        </button>
      </main>
    );
  }

  const latency = data.latencyMs;
  const color = latency === null ? "#64748b" : getLatencyColor(latency);

  return (
    <main className="page-container space-y-6">
      <header className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h1 className="text-2xl font-bold tracking-tight">
            SI-HOME Dashboard
          </h1>
          <p className="text-secondary">
            Sistem vəziyyəti və real-vaxt monitorinqi
          </p>
        </div>

        <span className="status-chip">
          Sprint: S2 Aktiv
        </span>
      </header>

      <section className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
        <article className="surface-card">
          <p className="text-secondary text-sm">Sistem rejimi</p>
          <p className="mt-3 text-2xl font-bold capitalize">
            {data.system}
          </p>
          <p className="mt-2 text-xs text-secondary">
            {data.failSafeReason || "Alt sistemlərin vəziyyəti"}
          </p>
        </article>

        <article className="surface-card">
          <p className="text-secondary text-sm">Aktiv agentlər</p>
          <p className="mt-3 text-2xl font-bold">
            {data.activeAgents}
          </p>
        </article>

        <article className="surface-card">
          <p className="text-secondary text-sm">Gözləyən təsdiqlər</p>
          <p className="mt-3 text-2xl font-bold">
            {data.pendingApprovals}
          </p>
          <p className="mt-2 text-xs text-secondary">
            Sinif C
          </p>
        </article>
      </section>

      <section className="surface-card space-y-5">
        <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h2 className="text-lg font-semibold">
              Real-vaxt gecikmə monitoru
            </h2>
            <p className="text-secondary text-sm">
              Son 30 ölçmənin zaman üzrə dinamikası
            </p>
          </div>

          <span
            className="text-2xl font-bold"
            style={{ color }}
          >
            {latency === null ? "N/A" : `${latency.toFixed(1)} ms`}
          </span>
        </div>

        <div className="flex flex-wrap gap-3 text-xs">
          <span className="text-green-700">
            ● Normal: 0–99.9 ms
          </span>
          <span className="text-amber-700">
            ● Xəbərdarlıq: 100–499.9 ms
          </span>
          <span className="text-red-700">
            ● Kritik: 500 ms+
          </span>
        </div>

        <LatencyChart samples={samples} />

        <div className="grid grid-cols-1 gap-3 sm:grid-cols-3">
          <div className="metric-card">
            <p className="text-secondary text-xs">Orta gecikmə</p>
            <p className="mt-1 font-bold">
              {averageLatency === null
                ? "N/A"
                : `${averageLatency.toFixed(1)} ms`}
            </p>
          </div>

          <div className="metric-card">
            <p className="text-secondary text-xs">Ölçmə sayı</p>
            <p className="mt-1 font-bold">{samples.length}</p>
          </div>

          <div className="metric-card">
            <p className="text-secondary text-xs">Son ölçmə statusu</p>
            <p className="mt-1 font-bold" style={{ color }}>
              {latency === null
                ? "Ölçülmür"
                : getLatencyLabel(latency)}
            </p>
          </div>
        </div>

        <div className="flex items-center justify-between border-t pt-3 text-xs text-secondary">
          <span>Hədəf: 70 ms · Büdcə: 100 ms · Watchdog: 500 ms</span>
          <span>Yenilənmə: 3 saniyə</span>
        </div>
      </section>

      <section className="grid grid-cols-1 gap-4 sm:grid-cols-3">
        <article className="metric-card">
          <p className="text-secondary text-xs">Şəbəkə təhlükəsizliyi</p>
          <p className="mt-2 font-semibold">Default-Deny</p>
          <p className="text-xs text-green-700">VLAN izolyasiyası</p>
        </article>

        <article className="metric-card">
          <p className="text-secondary text-xs">BE-6 Guardrails</p>
          <p className="mt-2 font-semibold">Pre-Execution Gate</p>
          <p className="text-xs text-secondary">HVAC 15–30°C</p>
        </article>

        <article className="metric-card">
          <p className="text-secondary text-xs">ADR-003</p>
          <p className="mt-2 font-semibold">Yaddaş mühafizəsi</p>
          <p className="text-xs text-secondary">Sızma filtri və audit</p>
        </article>
      </section>
    </main>
  );
}


FE-5 texniki qərar: Qrafikdəki göstəricilər yalnız backend-dən gələn ölçmələrdir. Backend cavabında null olarsa, sıfır və ya uydurma gecikmə göstərilmir. Tarixçə son 30 ölçmə ilə məhdudlaşdırılır.

4. FE-6 — Yaddaş əlavəetmə formu
Yenilənmiş fayl: si-home/frontend/src/features/context/ContextMemoryPage.tsx
TypeScript

import { useState } from "react";
import {
  useMutation,
  useQuery,
  useQueryClient,
} from "@tanstack/react-query";
import { apiFetch } from "../../shared/api/client";

export interface MemoryRecord {
  id: string;
  title: string;
  category: string;
  createdAt: string;
  ownerId: string;
}

interface MemoryCreatePayload {
  title: string;
  category: string;
}

const MEMORY_QUERY_KEY = ["context", "memories"];

async function fetchMemory(): Promise<MemoryRecord[]> {
  return apiFetch<MemoryRecord[]>("/api/context/memories");
}

async function createMemory(
  payload: MemoryCreatePayload,
): Promise<MemoryRecord> {
  return apiFetch<MemoryRecord>("/api/context/memories", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

async function deleteMemory(recordId: string): Promise<void> {
  await apiFetch<{
    status: string;
    record_id: string;
    audit_logged: boolean;
  }>(`/api/context/memories/${encodeURIComponent(recordId)}`, {
    method: "DELETE",
  });
}

export default function ContextMemoryPage() {
  const queryClient = useQueryClient();

  const [title, setTitle] = useState("");
  const [category, setCategory] = useState("preferences");
  const [formError, setFormError] = useState<string | null>(null);
  const [successMessage, setSuccessMessage] = useState<string | null>(null);

  const {
    data,
    isLoading,
    isError,
    error,
  } = useQuery({
    queryKey: MEMORY_QUERY_KEY,
    queryFn: fetchMemory,
  });

  const addMutation = useMutation({
    mutationFn: createMemory,

    onSuccess: async () => {
      setTitle("");
      setCategory("preferences");
      setFormError(null);
      setSuccessMessage("Yaddaş qeydi uğurla əlavə edildi.");

      await queryClient.invalidateQueries({
        queryKey: MEMORY_QUERY_KEY,
      });
    },

    onError: (err: Error) => {
      setFormError(err.message);
      setSuccessMessage(null);
    },
  });

  const deleteMutation = useMutation({
    mutationFn: deleteMemory,

    onSuccess: async () => {
      await queryClient.invalidateQueries({
        queryKey: MEMORY_QUERY_KEY,
      });
    },
  });

  function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();

    const cleanTitle = title.trim();

    setFormError(null);
    setSuccessMessage(null);

    if (!cleanTitle) {
      setFormError("Qeyd başlığı boş ola bilməz.");
      return;
    }

    if (cleanTitle.length > 500) {
      setFormError("Qeyd maksimum 500 simvol ola bilər.");
      return;
    }

    addMutation.mutate({
      title: cleanTitle,
      category,
    });
  }

  return (
    <main className="page-container space-y-6">
      <header>
        <h1 className="text-2xl font-bold tracking-tight">
          Fərdi Kontekst Yaddaşı
        </h1>
        <p className="text-secondary">
          İstifadəçi məlumatlarının izolyasiyalı idarəsi
        </p>
      </header>

      <section className="surface-card space-y-4">
        <div>
          <h2 className="text-lg font-semibold">
            Yeni yaddaş qeydi əlavə et
          </h2>

          <p className="mt-1 text-sm text-secondary">
            Həssas məlumatların təmizlənməsi backend-də
            ContextLeakageFilter tərəfindən həyata keçirilir.
          </p>
        </div>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label
              htmlFor="memory-title"
              className="form-label"
            >
              Qeyd başlığı / Mətni
            </label>

            <textarea
              id="memory-title"
              value={title}
              onChange={(event) => setTitle(event.target.value)}
              placeholder="Məsələn: Qonaq otağı üçün axşam temperatur tərcihi 22°C"
              maxLength={500}
              rows={3}
              disabled={addMutation.isPending}
              className="form-control w-full resize-y"
              required
            />

            <p className="mt-1 text-right text-xs text-secondary">
              {title.length}/500
            </p>
          </div>

          <div className="flex flex-col gap-3 sm:flex-row sm:items-end">
            <div className="flex-1">
              <label
                htmlFor="memory-category"
                className="form-label"
              >
                Kateqoriya
              </label>

              <select
                id="memory-category"
                value={category}
                onChange={(event) => setCategory(event.target.value)}
                disabled={addMutation.isPending}
                className="form-control w-full"
              >
                <option value="preferences">
                  Tərcihlər
                </option>
                <option value="automation">
                  Avtomatlaşdırma
                </option>
                <option value="security">
                  Təhlükəsizlik
                </option>
                <option value="notes">
                  Qeydlər
                </option>
              </select>
            </div>

            <button
              type="submit"
              disabled={addMutation.isPending}
              className="btn-primary disabled:cursor-not-allowed disabled:opacity-50"
            >
              {addMutation.isPending
                ? "Yaddaşa yazılır..."
                : "Yaddaşa əlavə et"}
            </button>
          </div>

          {formError && (
            <p role="alert" className="text-sm text-red-600">
              {formError}
            </p>
          )}

          {successMessage && (
            <p role="status" className="text-sm text-green-700">
              {successMessage}
            </p>
          )}
        </form>
      </section>

      <section className="space-y-4">
        <h2 className="text-lg font-semibold">
          Mövcud qorunan yaddaş qeydləri
        </h2>

        {isLoading && (
          <p className="text-secondary text-sm">
            Yaddaş yüklənir...
          </p>
        )}

        {isError && (
          <p role="alert" className="text-sm text-red-600">
            {error instanceof Error
              ? error.message
              : "Yaddaş məlumatlarına giriş mümkün olmadı."}
          </p>
        )}

        {data && (
          <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
            {data.map((record) => (
              <article
                key={record.id}
                className="surface-card flex flex-col justify-between gap-4"
              >
                <div>
                  <div className="flex items-center justify-between gap-2">
                    <span className="status-chip">
                      {record.category}
                    </span>

                    <span className="text-xs text-secondary font-mono">
                      {record.id}
                    </span>
                  </div>

                  <h3 className="mt-3 text-sm font-medium">
                    {record.title}
                  </h3>
                </div>

                <div className="flex flex-wrap items-center justify-between gap-3 border-t pt-3">
                  <span className="text-xs text-secondary">
                    {new Date(record.createdAt).toLocaleString("az-AZ")}
                  </span>

                  <button
                    type="button"
                    onClick={() => deleteMutation.mutate(record.id)}
                    disabled={deleteMutation.isPending}
                    className="text-sm font-medium text-red-600 hover:text-red-800 disabled:opacity-50"
                  >
                    {deleteMutation.isPending
                      ? "İcra edilir..."
                      : "Sil"}
                  </button>
                </div>
              </article>
            ))}

            {data.length === 0 && (
              <p className="text-sm text-secondary">
                Yaddaşda qeyd mövcud deyil.
              </p>
            )}
          </div>
        )}

        {deleteMutation.isError && (
          <p role="alert" className="text-sm text-red-600">
            Qeyd silinə bilmədi: {deleteMutation.error.message}
          </p>
        )}
      </section>
    </main>
  );
}


FE-6 qeydləri:

ownerId backend-in USR-001 default dəyərinə buraxılır.

Həssas məlumat filtri frontend-də təkrarlanmır.

POST uğurlu olduqda React Query cache yenilənir.

İstifadəçi server cavabını görür, saxta uğur mesajı göstərilmir.

Mövcud silmə və audit izi funksionallığı saxlanılır.

5. FE-7 — Responsive Layout və Tailwind
5.1. Yeni fayl: si-home/frontend/tailwind.config.ts
TypeScript

import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: "#2563eb",
          foreground: "#ffffff",
        },
        secondary: {
          DEFAULT: "#64748b",
          foreground: "#ffffff",
        },
        surface: "#ffffff",
        background: "#f8fafc",
      },
      maxWidth: {
        dashboard: "1280px",
      },
    },
  },
  plugins: [],
};

export default config;

5.2. Yeni fayl: si-home/frontend/postcss.config.js
JavaScript

export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
};

5.3. Yeni fayl: si-home/frontend/src/styles.css
CSS

@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  * {
    box-sizing: border-box;
  }

  html {
    min-width: 320px;
    scroll-behavior: smooth;
  }

  body {
    @apply min-h-screen bg-slate-50 text-slate-900 antialiased;
    margin: 0;
    font-family: Inter, ui-sans-serif, system-ui, sans-serif;
  }

  button,
  input,
  select,
  textarea {
    font: inherit;
  }

  button:focus-visible,
  input:focus-visible,
  select:focus-visible,
  textarea:focus-visible {
    @apply outline-none ring-2 ring-blue-500 ring-offset-2;
  }
}

@layer components {
  .page-container {
    @apply mx-auto w-full max-w-dashboard p-4 sm:p-6 lg:p-8;
  }

  .surface-card {
    @apply rounded-xl border border-slate-200 bg-white p-4 shadow-sm sm:p-6;
  }

  .metric-card {
    @apply rounded-lg border border-slate-200 bg-slate-50 p-4;
  }

  .text-secondary {
    @apply text-sm text-slate-500;
  }

  .status-chip {
    @apply inline-flex w-fit items-center rounded-full border border-blue-200 bg-blue-50 px-3 py-1 text-xs font-semibold text-blue-700;
  }

  .btn-primary {
    @apply inline-flex items-center justify-center rounded-lg bg-blue-600 px-5 py-2.5 text-sm font-semibold text-white shadow-sm transition-colors hover:bg-blue-700 disabled:opacity-50;
  }

  .form-label {
    @apply mb-2 block text-sm font-medium text-slate-700;
  }

  .form-control {
    @apply rounded-lg border border-slate-300 bg-white px-3 py-2.5 text-sm text-slate-900 shadow-sm transition-colors focus:border-blue-500 focus:ring-1 focus:ring-blue-500 disabled:bg-slate-100;
  }
}

@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    scroll-behavior: auto !important;
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}

5.4. Yenilənmiş fayl: si-home/frontend/src/main.tsx
TypeScript

import React from "react";
import ReactDOM from "react-dom/client";
import {
  QueryClient,
  QueryClientProvider,
} from "@tanstack/react-query";

import App from "./App";
import "./styles.css";

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 1000,
      refetchOnWindowFocus: true,
      retry: 1,
    },
    mutations: {
      retry: 0,
    },
  },
});

ReactDOM.createRoot(
  document.getElementById("root")!,
).render(
  <React.StrictMode>
    <QueryClientProvider client={queryClient}>
      <App />
    </QueryClientProvider>
  </React.StrictMode>,
);

5.5. Yenilənmiş fayl: si-home/frontend/src/App.tsx

Bu yeniləmə tab naviqasiyasını mobil ekranlara uyğunlaşdırır və mövcud Fail-Safe, təsdiq axını və latency indikatorunu saxlayır.

TypeScript

import { useEffect, useState } from "react";

import DashboardPage from "./features/dashboard/DashboardPage";
import ContextMemoryPage from "./features/context/ContextMemoryPage";
import ApprovalFlow, {
  type ApprovalRequest,
} from "./features/approval/ApprovalFlow";

import LatencyBadge from "./shared/components/LatencyBadge";
import FailSafeBanner from "./shared/components/FailSafeBanner";
import { apiFetch } from "./shared/api/client";

type ActiveTab = "dashboard" | "context" | "approvals";

interface StatusResponse {
  latencyMs: number | null;
  system: string;
  failSafeReason?: string;
}

export default function App() {
  const [activeTab, setActiveTab] = useState<ActiveTab>("dashboard");
  const [approvals, setApprovals] = useState<ApprovalRequest[]>([]);
  const [latency, setLatency] = useState<number | null>(null);
  const [failSafeActive, setFailSafeActive] = useState(false);
  const [failSafeReason, setFailSafeReason] = useState("");
  const [approvalError, setApprovalError] = useState<string | null>(null);

  useEffect(() => {
    let mounted = true;

    const loadApprovals = async () => {
      try {
        const data = await apiFetch<ApprovalRequest[]>("/api/approvals");

        if (mounted) {
          setApprovals(data);
        }
      } catch {
        if (mounted) {
          setApprovalError("Təsdiqlər yüklənə bilmədi.");
        }
      }
    };

    const checkStatus = async () => {
      try {
        const data = await apiFetch<StatusResponse>(
          "/api/dashboard/status",
        );

        if (!mounted) return;

        setLatency(data.latencyMs);

        if (data.system === "safe_mode") {
          setFailSafeActive(true);
          setFailSafeReason(
            data.failSafeReason || "Watchdog / Təhlükəsizlik tətiyi",
          );
        } else {
          setFailSafeActive(false);
          setFailSafeReason("");
        }
      } catch {
        // Əvvəlki status saxlanılır; uğursuz sorğu normal status sayılmır.
      }
    };

    void loadApprovals();
    void checkStatus();

    const interval = window.setInterval(() => {
      void checkStatus();
    }, 3000);

    return () => {
      mounted = false;
      window.clearInterval(interval);
    };
  }, []);

  const handleDecision = async (
    id: string,
    decision: "approved" | "rejected",
  ): Promise<void> => {
    await apiFetch<{
      id: string;
      status: string;
      recordedAt: string;
    }>(`/api/approvals/${encodeURIComponent(id)}/decision`, {
      method: "POST",
      body: JSON.stringify({ decision }),
    });

    setApprovals((previous) =>
      previous.filter((approval) => approval.id !== id),
    );
  };

  const handleRecoverFailSafe = async (): Promise<void> => {
    await apiFetch<{ status: string }>("/api/failsafe/recover", {
      method: "POST",
    });

    setFailSafeActive(false);
    setFailSafeReason("");
  };

  const tabs: { id: ActiveTab; label: string }[] = [
    { id: "dashboard", label: "Dashboard" },
    { id: "context", label: "Yaddaş" },
    { id: "approvals", label: "Təsdiqlər" },
  ];

  return (
    <div className="flex min-h-screen flex-col">
      <FailSafeBanner
        active={failSafeActive}
        reason={failSafeReason}
        onRecover={handleRecoverFailSafe}
      />

      <header className="border-b border-slate-200 bg-white shadow-sm">
        <div className="mx-auto flex w-full max-w-dashboard flex-col gap-4 px-4 py-4 sm:px-6 lg:flex-row lg:items-center lg:justify-between">
          <div className="flex items-center justify-between gap-3">
            <span className="text-xl font-bold tracking-tight text-blue-600">
              SI-HOME
            </span>

            <span className="status-chip">
              Dalğa 2
            </span>
          </div>

          <nav
            aria-label="Əsas naviqasiya"
            className="flex flex-wrap gap-2"
          >
            {tabs.map((tab) => (
              <button
                key={tab.id}
                type="button"
                onClick={() => setActiveTab(tab.id)}
                aria-current={activeTab === tab.id ? "page" : undefined}
                className={`rounded-lg px-3 py-2 text-sm font-medium transition-colors ${
                  activeTab === tab.id
                    ? "bg-slate-900 text-white"
                    : "text-slate-600 hover:bg-slate-100"
                }`}
              >
                {tab.label}

                {tab.id === "approvals" && approvals.length > 0 && (
                  <span className="ml-2 rounded-full bg-red-500 px-2 py-0.5 text-xs text-white">
                    {approvals.length}
                  </span>
                )}
              </button>
            ))}
          </nav>

          <div className="flex items-center">
            <LatencyBadge
              latencyMs={latency}
              thresholdMs={100}
            />
          </div>
        </div>
      </header>

      <main className="w-full flex-1">
        {activeTab === "dashboard" && <DashboardPage />}

        {activeTab === "context" && <ContextMemoryPage />}

        {activeTab === "approvals" && (
          <section className="page-container space-y-4">
            <h1 className="text-2xl font-bold">
              Gözləyən Sinif C təsdiqləri
            </h1>

            {approvalError && (
              <p role="alert" className="text-sm text-red-600">
                {approvalError}
              </p>
            )}

            {approvals.length === 0 ? (
              <p className="text-secondary">
                Gözləyən təsdiq sorğusu yoxdur.
              </p>
            ) : (
              <div className="grid gap-4">
                {approvals.map((request) => (
                  <ApprovalFlow
                    key={request.id}
                    request={request}
                    onDecision={handleDecision}
                  />
                ))}
              </div>
            )}
          </section>
        )}
      </main>

      <footer className="mt-auto border-t border-slate-200 bg-white px-4 py-4 text-center text-xs text-slate-500">
        SI-HOME · S2 · Frontend Interface
      </footer>
    </div>
  );
}

6. Texniki qəbul və yoxlama planı
Kod təqdimatı tamamlandı
6.1. VLAN Default-Deny yoxlaması

Yeni API client bütün API sorğularına avtomatik başlıq əlavə edir.

Endpoint

	

Metod

	

VLAN 20




/api/dashboard/status

	

GET

	

Bəli




/api/context/memories

	

GET

	

Bəli




/api/context/memories

	

POST

	

Bəli




/api/context/memories/{id}

	

DELETE

	

Bəli




/api/approvals

	

GET

	

Bəli




/api/approvals/{id}/decision

	

POST

	

Bəli




/api/failsafe/recover

	

POST

	

Bəli

6.2. Build və funksional test ssenariləri

Mərkəzi agent aşağıdakı yoxlamaları aparmalıdır:

Bash
cd si-home/frontend

npm install
npm run build
npm run dev

ID

	

Test

	

Gözlənilən nəticə




FE5-T1

	

latencyMs = 42.5

	

Yaşıl göstərici




FE5-T2

	

latencyMs = 120

	

Sarı göstərici




FE5-T3

	

latencyMs = 550

	

Qırmızı göstərici




FE5-T4

	

latencyMs = null

	

N/A




FE5-T5

	

30-dan çox ölçmə

	

Yalnız son 30 ölçmə




FE6-T1

	

Boş qeyd göndərilməsi

	

Validasiya xətası




FE6-T2

	

Düzgün qeyd göndərilməsi

	

POST və siyahının yenilənməsi




FE6-T3

	

Backend 403 qaytarır

	

Xəta istifadəçiyə göstərilir




FE7-T1

	

320px ekran

	

Horizontal overflow olmamalıdır




FE7-T2

	

768px ekran

	

Responsive grid




FE7-T3

	

1440px ekran

	

Tam desktop layout

Vacib backend bloklayıcısı: Hazırkı main.py daxilində /api/dashboard/status hələ latencyMs: 42.5 sabit dəyəri qaytarır. Frontend qrafiki real backend ölçmələrini qəbul etməyə hazırdır, lakin backend telemetriya inteqrasiyası tamamlanmadan real gecikmə monitorinqi təsdiqlənə bilməz.

6.3. Mərkəzi agent üçün qəbul qeydi
Writing
TM-FE-001 — FE-5 / FE-6 / FE-7 Təhvil Hesabatı

Status: Kod təhvil verilib, build və inteqrasiya təsdiqi gözlənilir.

İcra edilmiş işlər

FE-5: Gecikmə tarixçəsi, SVG trend qrafiki, 100ms büdcə və 500ms watchdog rəng indikatorları.

FE-6: Yaddaş əlavəetmə forması, POST inteqrasiyası, validasiya, xəta idarəetməsi və React Query cache yenilənməsi.

FE-7: Tailwind konfiqurasiyası, PostCSS, responsive layout və əsas stil sistemi.

API: Bütün REST sorğuları üçün mərkəzləşdirilmiş X-VLAN-ID: 20 başlığı.

Dəyişdirilmiş / yaradılmış fayllar

si-home/frontend/src/shared/api/client.ts — YENİ

si-home/frontend/src/features/dashboard/DashboardPage.tsx — YENİLƏNİB

si-home/frontend/src/features/context/ContextMemoryPage.tsx — YENİLƏNİB

si-home/frontend/src/App.tsx — YENİLƏNİB

si-home/frontend/src/main.tsx — YENİLƏNİB

si-home/frontend/src/styles.css — YENİ

si-home/frontend/tailwind.config.ts — YENİ

si-home/frontend/postcss.config.js — YENİ

Məhdudiyyətlər və açıq məsələlər

OpenAPI müqaviləsində POST request body ayrıca sənədləşdirilməyib. Mövcud backend MemoryCreatePayload implementasiyasına uyğun inteqrasiya edilib.

Backend gecikmə göstəricisi hazırda statik 42.5ms-dir.

Hop üzrə ayrıca telemetriya backend tərəfindən təqdim edilmir.

Build və inteqrasiya testləri bu təhvil zamanı icra edilməyib.

Qəbul tələbi

Mərkəzi agent:

Faylları göstərilən yollarla yerləşdirməlidir.

npm run build nəticəsini təqdim etməlidir.

VLAN 20 başlığını Network panelində yoxlamalıdır.

FE-5, FE-6 və FE-7 testlərini icra etməlidir.

Nəticələrdən sonra commit hazırlamalıdır.

Müqavilə və backend fayllarına dəyişiklik edilməyib.

7. Yekun texniki qiymətləndirmə

Mənim qiymətləndirməm:

FE-5: Frontend vizuallaşdırması hazırlanıb; real telemetriya backend-dən asılıdır.

FE-6: Mövcud backend POST implementasiyasına uyğun hazırlanıb.

FE-7: Əsas responsive və Tailwind infrastrukturu hazırlanıb.

VLAN: Mərkəzləşdirilmiş qoruma tətbiq edilib.

Bu təhvil build-dən keçmiş və ya production-ready elan edilmir. Mərkəzi agentin test nəticələri olmadan belə iddia düzgün olmaz.

Rəsmi mənbələr: SI-HOME GitHub repository · Frontend Assignment.

TM-FE-001 — Murad: Kod təhvil verildi. Commit və push AGT-000 tərəfindən həyata keçirilməlidir.

ChatGPT can make mistakes. Check important info.
Latest response




Think