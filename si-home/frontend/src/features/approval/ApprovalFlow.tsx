// FRAZA: siyahı endpoint-i GET /api/approvals?status=pending (ApprovalRecord[] qaytarır).
// FRAZA: qərar endpoint-i cavabda yenilənmiş ApprovalRecord qaytarır.
// FRAZA: status dəyərləri: pending | approved | rejected | expired (backend-frontend.yaml ilə yoxlanmalıdır).
import { useCallback, useEffect, useState } from 'react';
import { apiFetch, describeError, toErrorResponse, type ErrorResponse } from '../../shared/api/client';

export type ApprovalStatus = 'pending' | 'approved' | 'rejected' | 'expired';
export type ApprovalDecision = 'approved' | 'rejected';

export interface ApprovalRecord {
  approval_id: string;
  status: ApprovalStatus;
  command_type: string;
  target_device_id: string;
}

export default function ApprovalFlow() {
  const [records, setRecords] = useState<ApprovalRecord[]>([]);
  const [loading, setLoading] = useState(true);
  const [busyId, setBusyId] = useState<string | null>(null);
  const [error, setError] = useState<ErrorResponse | null>(null);

  const load = useCallback(async (signal?: AbortSignal) => {
    setLoading(true);
    try {
      setRecords(await apiFetch<ApprovalRecord[]>('/api/approvals?status=pending', { signal }));
      setError(null);
    } catch (e) {
      if (!signal?.aborted) setError(toErrorResponse(e));
    } finally {
      if (!signal?.aborted) setLoading(false);

    }
  }, []);

  useEffect(() => {
    const ac = new AbortController();
    void load(ac.signal);
    return () => ac.abort();
  }, [load]);

  const decide = async (id: string, decision: ApprovalDecision) => {
    if (busyId) return;
    setBusyId(id);
    try {
      const updated = await apiFetch<ApprovalRecord>(`/api/approvals/${encodeURIComponent(id)}/decision`, {
        method: 'POST',
        body: JSON.stringify({ decision }),
      });
      setRecords((rs) => rs.map((r) => (r.approval_id === updated.approval_id ? updated : r)));
      setError(null);
    } catch (e) {
      setError(toErrorResponse(e)); // 403-də retry yoxdur, istifadəçi yalnız strukturlu mesajı görür
    } finally {
      setBusyId(null);
    }
  };

  return (
    <section aria-label="Approval Flow">
      <h2>Təsdiq sorğuları</h2>

      {error && (
        <div role="alert" data-status={error.status}>

          <strong>{describeError(error)}</strong>
          {error.request_id && <div>request_id: {error.request_id}</div>}
          {error.status !== 403 && !loading && (
            <button type="button" onClick={() => void load()}>
              Yenidən yüklə
            </button>
          )}
        </div>
      )}

      {loading && <p>Yüklənir...</p>}
      {!loading && !error && records.length === 0 && <p>Gözləyən sorğu yoxdur.</p>}

      <ul>
        {records.map((r) => (
          <li key={r.approval_id} data-status={r.status}>
            <code>{r.approval_id}</code> | {r.command_type} → {r.target_device_id} | <b>{r.status}</b>
            {r.status === 'pending' && (
              <>
                <button type="button" disabled={busyId !== null} onClick={() => void decide(r.approval_id, 'approved')}>
                  Təsdiq
                </button>
                <button type="button" disabled={busyId !== null} onClick={() => void decide(r.approval_id, 'rejected')}>
                  İmtina
                </button>
              </>
            )}
          </li>
        ))}
      </ul>
    </section>
  );

}
