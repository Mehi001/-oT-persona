import { useEffect, useState } from "react";

interface LatencyBadgeProps {
  latencyMs: number | null;
  thresholdMs?: number;
  staleAfterMs?: number;
}

export default function LatencyBadge({
  latencyMs,
  thresholdMs = 100,
  staleAfterMs = 3000,
}: LatencyBadgeProps) {
  const [lastUpdate, setLastUpdate] = useState(Date.now());

  useEffect(() => {
    setLastUpdate(Date.now());
  }, [latencyMs]);

  const [now, setNow] = useState(Date.now());

  useEffect(() => {
    const timer = window.setInterval(
      () => setNow(Date.now()),
      500
    );

    return () => window.clearInterval(timer);
  }, []);

  const stale = now - lastUpdate > staleAfterMs;
  const degraded =
    latencyMs === null || latencyMs >= thresholdMs || stale;

  const label = stale
    ? "Məlumat köhnəlib"
    : latencyMs === null
      ? "Gecikmə ölçülmür"
      : `${latencyMs} ms`;

  return (
    <div
      role="status"
      aria-live="polite"
      className={`inline-flex items-center gap-2 rounded-full border px-3 py-1 text-sm ${
        degraded
          ? "border-amber-500 text-amber-700"
          : "border-green-500 text-green-700"
      }`}
    >
      <span
        aria-hidden="true"
        className={`h-2 w-2 rounded-full ${
          degraded ? "bg-amber-500" : "bg-green-500"
        }`}
      />

      <span>
        {degraded ? "Deqradasiya" : "Normal"}: {label}
      </span>
    </div>
  );
}
