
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
