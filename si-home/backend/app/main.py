"""SI-HOME backend giriş nöqtəsi (BE-1, BE-2, BE-3)."""
from datetime import datetime, timezone
from typing import Literal

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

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

_CONTEXT_MEMORIES = [
    {
        "id": "mem-001",
        "title": "Gecə rejimi temperatur tərcihi (21°C)",
        "category": "preferences",
        "createdAt": "2026-11-27T18:00:00Z",
        "ownerId": "USR-001",
    },
    {
        "id": "mem-002",
        "title": "Qonaq otağı işıqlandırma ssenarisi",
        "category": "automation",
        "createdAt": "2026-11-27T18:30:00Z",
        "ownerId": "USR-001",
    },
]


@app.get("/api/dashboard/status")
async def get_dashboard_status():
    """FE-1 Dashboard statusu."""
    return {
        "system": "online",
        "activeAgents": 12,
        "pendingApprovals": len(_PENDING_APPROVALS),
        "latencyMs": 42.5,
    }


@app.get("/api/context/memories")
async def get_context_memories():
    """FE-3 Qorunan fərdi yaddaş qeydləri."""
    return _CONTEXT_MEMORIES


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

