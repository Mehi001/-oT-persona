import { useState, useEffect } from "react";
import DashboardPage from "./features/dashboard/DashboardPage";
import ContextMemoryPage from "./features/context/ContextMemoryPage";
import ApprovalFlow, { ApprovalRequest } from "./features/approval/ApprovalFlow";
import LatencyBadge from "./shared/components/LatencyBadge";
import FailSafeBanner from "./shared/components/FailSafeBanner";

export default function App() {
  const [activeTab, setActiveTab] = useState<"dashboard" | "context" | "approvals">("dashboard");
  const [approvals, setApprovals] = useState<ApprovalRequest[]>([]);
  const [latency, setLatency] = useState<number | null>(42.5);
  const [failSafeActive, setFailSafeActive] = useState<boolean>(false);
  const [failSafeReason, setFailSafeReason] = useState<string>("");

  useEffect(() => {
    // 1. Gözləyən təsdiqlər
    fetch("/api/approvals")
      .then((res) => (res.ok ? res.json() : []))
      .then((data) => setApprovals(data))
      .catch(() => setApprovals([]));

    // 2. Status və Fail-Safe yoxlanışı
    const checkStatus = () => {
      fetch("/api/dashboard/status")
        .then((res) => (res.ok ? res.json() : null))
        .then((data) => {
          if (data) {
            setLatency(data.latencyMs ?? 42.5);
            if (data.system === "safe_mode") {
              setFailSafeActive(true);
              setFailSafeReason(data.failSafeReason || "Watchdog / Təhlükəsizlik tətiyi");
            } else {
              setFailSafeActive(false);
              setFailSafeReason("");
            }
          }
        })
        .catch(() => {});
    };

    checkStatus();
    const interval = setInterval(checkStatus, 3000);
    return () => clearInterval(interval);
  }, []);

  const handleDecision = async (id: string, decision: "approved" | "rejected") => {
    const res = await fetch(`/api/approvals/${id}/decision`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ decision }),
    });
    if (res.ok) {
      setApprovals((prev) => prev.filter((a) => a.id !== id));
    }
  };

  const handleRecoverFailSafe = async () => {
    const res = await fetch("/api/failsafe/recover", { method: "POST" });
    if (res.ok) {
      setFailSafeActive(false);
      setFailSafeReason("");
    }
  };

  return (
    <div className="min-h-screen flex flex-col">
      <FailSafeBanner
        active={failSafeActive}
        reason={failSafeReason}
        onRecover={handleRecoverFailSafe}
      />

      <header className="border-b bg-white px-6 py-4 flex items-center justify-between shadow-sm">
        <div className="flex items-center space-x-4">
          <span className="text-xl font-bold tracking-tight text-blue-600">SI-HOME</span>
          <span className="text-xs px-2 py-0.5 rounded bg-blue-100 text-blue-800 font-medium">Dalğa 2 Prototip</span>
        </div>

        <nav className="flex space-x-2">
          <button
            onClick={() => setActiveTab("dashboard")}
            className={`px-3 py-1.5 text-sm font-medium rounded-md ${
              activeTab === "dashboard" ? "bg-gray-900 text-white" : "text-gray-600 hover:bg-gray-100"
            }`}
          >
            Dashboard (FE-1)
          </button>
          <button
            onClick={() => setActiveTab("context")}
            className={`px-3 py-1.5 text-sm font-medium rounded-md ${
              activeTab === "context" ? "bg-gray-900 text-white" : "text-gray-600 hover:bg-gray-100"
            }`}
          >
            Yaddaş (FE-3)
          </button>
          <button
            onClick={() => setActiveTab("approvals")}
            className={`px-3 py-1.5 text-sm font-medium rounded-md flex items-center gap-1.5 ${
              activeTab === "approvals" ? "bg-gray-900 text-white" : "text-gray-600 hover:bg-gray-100"
            }`}
          >
            Təsdiqlər (Sinif C)
            {approvals.length > 0 && (
              <span className="bg-red-500 text-white text-xs px-1.5 py-0.2 rounded-full">
                {approvals.length}
              </span>
            )}
          </button>
        </nav>

        <div>
          <LatencyBadge latencyMs={latency} thresholdMs={100} />
        </div>
      </header>

      <main className="flex-1 max-w-6xl w-full mx-auto p-6">
        {activeTab === "dashboard" && <DashboardPage />}
        {activeTab === "context" && <ContextMemoryPage />}
        {activeTab === "approvals" && (
          <div className="space-y-4">
            <h2 className="text-xl font-bold">Gözləyən Sinif C Təsdiqləri</h2>
            {approvals.length === 0 ? (
              <p className="text-muted-foreground text-sm">Gözləyən təsdiq sorğusu yoxdur.</p>
            ) : (
              approvals.map((req) => (
                <ApprovalFlow key={req.id} request={req} onDecision={handleDecision} />
              ))
            )}
          </div>
        )}
      </main>
    </div>
  );
}
