import { useQuery } from "@tanstack/react-query";

export interface MemoryRecord {
  id: string;
  title: string;
  category: string;
  createdAt: string;
  ownerId: string;
}

async function fetchMemory(): Promise<MemoryRecord[]> {
  const response = await fetch("/api/context/memories");

  if (!response.ok) {
    throw new Error("Yaddaş məlumatları əldə edilmədi");
  }

  return response.json() as Promise<MemoryRecord[]>;
}

export default function ContextMemoryPage() {
  const { data, isLoading, isError } = useQuery({
    queryKey: ["context", "memories"],
    queryFn: fetchMemory,
  });

  return (
    <main className="space-y-6 p-6">
      <header>
        <h1 className="text-2xl font-bold">Fərdi yaddaş</h1>
        <p className="text-sm text-muted-foreground">
          İstifadəçi məlumatlarının idarəsi
        </p>
      </header>

      {isLoading && <p>Yaddaş yüklənir...</p>}

      {isError && (
        <p role="alert">Yaddaş məlumatlarına giriş mümkün olmadı.</p>
      )}

      {data && (
        <section className="space-y-3">
          {data.map((record) => (
            <article
              key={record.id}
              className="rounded-lg border p-4"
            >
              <h2 className="font-semibold">{record.title}</h2>
              <p className="text-sm text-muted-foreground">
                {record.category}
              </p>
              <p className="text-xs text-muted-foreground">
                {new Date(record.createdAt).toLocaleString()}
              </p>
            </article>
          ))}

          {data.length === 0 && (
            <p>Yaddaşda göstəriləcək qeyd yoxdur.</p>
          )}
        </section>
      )}
    </main>
  );
}
