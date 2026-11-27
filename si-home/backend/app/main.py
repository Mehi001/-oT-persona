"""SI-HOME backend giriş nöqtəsi (BE-1, BE-2, BE-3)."""
from datetime import datetime, timezone
from typing import Literal

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from .core.fail_safe import fail_safe_controller, FailSafeState
from .core.memory_isolation import ContextLeakageFilter, memory_isolation_manager
from .core.middleware.latency import LatencyMiddleware
from .core.security import VLANBoundaryMiddleware
from .rpc.methods import dispatch
from .rpc.schemas import JsonRpcRequest

app = FastAPI(
    title="SI-HOME Backend",
    version="0.1.0",
    description="SI-HOME Backend & IoT Edge API",
)

app.add_middleware(LatencyMiddleware)
app.add_middleware(VLANBoundaryMiddleware)


# --- REST API (Frontend Müqaviləsi - FE-1, FE-3, Sinif C) ---

class DecisionPayload(BaseModel):
    decision: Literal["approved", "rejected"]


class MemoryCreatePayload(BaseModel):
    title: str
    category: str
    ownerId: str = "USR-001"


# Mock state for Dalğa 2 prototip
_PENDING_APPROVALS = [
    {
        "id": "appr-001",
        "title": "Əsas qapı kilidinin açılması",
        "description": "Kənar qonaq üçün əsas giriş qapısının açılması tələb olunur.",
        "class": "C",
        "requestedBy": "TM-HWNET-001",
        "reversible": False,
    }
]

# İlkin yaddaş izolyasiyası
memory_isolation_manager.allocate(
    "USR-001",
    "mem-001",
    {
        "id": "mem-001",
        "title": "Gecə rejimi temperatur tərcihi (21°C)",
        "category": "preferences",
        "createdAt": "2026-11-27T18:00:00Z",
        "ownerId": "USR-001",
    },
)
memory_isolation_manager.allocate(
    "USR-001",
    "mem-002",
    {
        "id": "mem-002",
        "title": "Qonaq otağı işıqlandırma ssenarisi",
        "category": "automation",
        "createdAt": "2026-11-27T18:30:00Z",
        "ownerId": "USR-001",
    },
)


@app.get("/api/dashboard/status")
async def get_dashboard_status():
    """FE-1 Dashboard statusu və Fail-Safe vəziyyəti."""
    fs_state = fail_safe_controller.get_state().value
    return {
        "system": "online" if fs_state == "normal" else fs_state,
        "activeAgents": 12,
        "pendingApprovals": len(_PENDING_APPROVALS),
        "latencyMs": 42.5,
        "failSafeReason": fail_safe_controller.get_reason(),
    }


@app.get("/api/context/memories")
async def get_context_memories(owner_id: str = "USR-001"):
    """FE-3 Qorunan fərdi yaddaş qeydləri (BE-4 izolyasiyası ilə)."""
    return memory_isolation_manager.get_records(owner_id)


@app.post("/api/context/memories")
async def create_context_memory(payload: MemoryCreatePayload):
    """FE-3 Yeni yaddaş qeydi yaradılması (Sızma filtri tətbiq olunur)."""
    sanitized_title = ContextLeakageFilter.sanitize(payload.title)
    rec_id = f"mem-{len(memory_isolation_manager.get_records(payload.ownerId)) + 1:03d}"
    record = {
        "id": rec_id,
        "title": sanitized_title,
        "category": payload.category,
        "createdAt": datetime.now(timezone.utc).isoformat(),
        "ownerId": payload.ownerId,
    }
    memory_isolation_manager.allocate(payload.ownerId, rec_id, record)
    return record


@app.get("/api/approvals")
async def get_approvals():
    """Sinif C gözləyən təsdiq sorğuları."""
    return _PENDING_APPROVALS


@app.post("/api/approvals/{approval_id}/decision")
async def post_approval_decision(approval_id: str, payload: DecisionPayload):
    """Sinif C əməliyyatına qərar verilməsi."""
    global _PENDING_APPROVALS
    target = next((a for a in _PENDING_APPROVALS if a["id"] == approval_id), None)
    if not target:
        raise HTTPException(status_code=404, detail="Təsdiq sorğusu tapılmadı")

    _PENDING_APPROVALS = [a for a in _PENDING_APPROVALS if a["id"] != approval_id]
    return {
        "id": approval_id,
        "status": payload.decision,
        "recordedAt": datetime.now(timezone.utc).isoformat(),
    }


@app.post("/api/failsafe/trigger")
async def trigger_failsafe(reason: str = "Manual təhlükəsizlik tətiyi"):
    """Fail-Safe tətiyi (BE-5 / Hüseyn P-12)."""
    fail_safe_controller.trigger_safe_mode(reason)
    return {"status": "safe_mode", "reason": reason}


@app.post("/api/failsafe/recover")
async def recover_failsafe():
    """Fail-Safe rejimindən bərpa."""
    fail_safe_controller.recover()
    return {"status": "normal"}


# --- JSON-RPC 2.0 (Cihaz İdarəetmə - BE-1, BE-2) ---

@app.post("/rpc")
async def json_rpc_endpoint(request: Request):
    body = await request.json()
    try:
        rpc_request = JsonRpcRequest(**body)
    except Exception as exc:
        return JSONResponse(
            status_code=400,
            content={
                "jsonrpc": "2.0",
                "error": {
                    "code": -32600,
                    "message": "Invalid JSON-RPC request",
                    "data": {"detail": str(exc)},
                },
                "id": None,
            },
        )
    return await dispatch(rpc_request)


@app.get("/health")
async def health():
    return {"status": "ok"}

