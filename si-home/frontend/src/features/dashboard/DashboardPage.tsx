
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
