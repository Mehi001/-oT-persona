import { useState } from "react";

export interface ApprovalRequest {
  id: string;
  title: string;
  description: string;
  class: "A" | "B" | "C";
  requestedBy: string;
  reversible: boolean;
}

type ApprovalDecision = "approved" | "rejected";

interface ApprovalFlowProps {
  request: ApprovalRequest;
  onDecision: (
    id: string,
    decision: ApprovalDecision
  ) => Promise<void>;
}

export default function ApprovalFlow({
  request,
  onDecision,
}: ApprovalFlowProps) {
  const [decision, setDecision] =
    useState<ApprovalDecision | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const isClassC = request.class === "C";

  async function submit(next: ApprovalDecision) {
    if (!isClassC || loading || decision) return;

    setLoading(true);
    setError(null);

    try {
      await onDecision(request.id, next);
      setDecision(next);
    } catch {
      setError("Qərar serverə ötürülmədi. Yenidən yoxlayın.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="space-y-4 rounded-lg border p-5">
      <header>
        <h2 className="text-lg font-semibold">
          {request.title}
        </h2>
        <p className="text-sm text-muted-foreground">
          Tələb edən: {request.requestedBy}
        </p>
      </header>

      <p>{request.description}</p>

      <div className="flex flex-wrap gap-2 text-sm">
        <span className="rounded border px-3 py-1">
          Sinif {request.class}
        </span>
        <span className="rounded border px-3 py-1">
          {request.reversible ? "Geri qaytarıla bilər" : "Geri qaytarılmır"}
        </span>
      </div>

      {isClassC && !decision && (
        <div className="space-y-3">
          <p role="alert">
            Bu əməliyyat insan təsdiqi tələb edir.
            Təsdiq olmadan icra qadağandır.
          </p>

          <div className="flex gap-3">
            <button
              disabled={loading}
              onClick={() => void submit("approved")}
              className="rounded-md bg-primary px-4 py-2 text-primary-foreground disabled:opacity-50"
            >
              {loading ? "Göndərilir..." : "Təsdiq et"}
            </button>

            <button
              disabled={loading}
              onClick={() => void submit("rejected")}
              className="rounded-md border px-4 py-2 disabled:opacity-50"
            >
              Rədd et
            </button>
          </div>
        </div>
      )}

      {!isClassC && (
        <p className="text-sm text-muted-foreground">
          Bu interfeys yalnız Sinif C təsdiqlərini idarə edir.
        </p>
      )}

      {decision && (
        <p role="status">
          Qərar qeydə alındı: {decision}
        </p>
      )}

      {error && <p role="alert">{error}</p>}
    </section>
  );
}
