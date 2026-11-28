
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
