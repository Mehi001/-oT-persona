"""SI-HOME backend giriş nöqtəsi (BE-1, BE-2, BE-3)."""
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from .core.middleware.latency import LatencyMiddleware
from .core.security import VLANBoundaryMiddleware
from .rpc.methods import dispatch
from .rpc.schemas import JsonRpcRequest

app = FastAPI(title="SI-HOME Backend")

app.add_middleware(LatencyMiddleware)
app.add_middleware(VLANBoundaryMiddleware)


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
