import { useQuery } from "@tanstack/react-query";

export interface DashboardStatus {
  system: "online" | "degraded" | "offline";
  activeAgents: number;
  pendingApprovals: number;
  latencyMs: number | null;
}

async function fetchDashboardStatus(): Promise<DashboardStatus> {
  const response = await fetch("/api/dashboard/status");

  if (!response.ok) {
    throw new Error("Dashboard məlumatları əldə edilmədi");
  }

  return response.json() as Promise<DashboardStatus>;
}

export default function DashboardPage() {
  const { data, isLoading, isError, refetch } = useQuery({
    queryKey: ["dashboard-status"],
    queryFn: fetchDashboardStatus,
    refetchInterval: 5000,
    retry: 1,
  });

  if (isLoading) {
    return <main className="p-6">Sistem məlumatları yüklənir...</main>;
  }

  if (isError || !data) {
    return (
      <main className="p-6 space-y-3">
        <h1 className="text-xl font-semibold">Dashboard</h1>
        <p role="alert">Sistem məlumatları əlçatan deyil.</p>
        <button
          onClick={() => void refetch()}
          className="rounded-md border px-4 py-2"
        >
          Yenidən yoxla
        </button>
      </main>
    );
  }

  return (
    <main className="space-y-6 p-6">
      <header>
        <h1 className="text-2xl font-bold">SI-HOME Dashboard</h1>
        <p className="text-sm text-muted-foreground">
          Sistem vəziyyətinin ümumi görünüşü
        </p>
      </header>

      <section className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        <article className="rounded-lg border p-4">
          <h2 className="text-sm text-muted-foreground">Sistem</h2>
          <p className="mt-2 font-semibold">{data.system}</p>
        </article>

        <article className="rounded-lg border p-4">
          <h2 className="text-sm text-muted-foreground">Aktiv agentlər</h2>
          <p className="mt-2 text-2xl font-semibold">
            {data.activeAgents}
          </p>
        </article>

        <article className="rounded-lg border p-4">
          <h2 className="text-sm text-muted-foreground">
            Gözləyən təsdiqlər
          </h2>
          <p className="mt-2 text-2xl font-semibold">
            {data.pendingApprovals}
          </p>
        </article>
      </section>
    </main>
  );
}
