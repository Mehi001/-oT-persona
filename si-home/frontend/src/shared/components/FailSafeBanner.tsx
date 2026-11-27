import { useState } from "react";

interface FailSafeBannerProps {
  active?: boolean;
  reason?: string;
  onRecover?: () => Promise<void>;
}

export default function FailSafeBanner({
  active = false,
  reason,
  onRecover,
}: FailSafeBannerProps) {
  const [loading, setLoading] = useState(false);

  if (!active) return null;

  const handleRecover = async () => {
    if (!onRecover || loading) return;
    setLoading(true);
    try {
      await onRecover();
    } finally {
      setLoading(false);
    }
  };

  return (
    <aside
      role="alert"
      className="border-b border-red-500 bg-red-50 p-4 text-red-900 flex items-center justify-between"
    >
      <div>
        <h2 className="font-semibold flex items-center gap-2">
          <span className="inline-block h-3 w-3 rounded-full bg-red-600 animate-pulse" />
          Fail-Safe Rejimi Aktivdir (Hüseyn ADR-002 / P-12)
        </h2>
        <p className="mt-1 text-sm text-red-800">
          {reason || "Sistem təhlükəsizlik səbəbilə kritik əməliyyatları dayandırıb."}
        </p>
      </div>

      {onRecover && (
        <button
          onClick={handleRecover}
          disabled={loading}
          className="rounded-md bg-red-600 px-3 py-1.5 text-xs font-semibold text-white shadow-sm hover:bg-red-700 disabled:opacity-50"
        >
          {loading ? "Bərpa edilir..." : "Bərpa et (Reset)"}
        </button>
      )}
    </aside>
  );
}
