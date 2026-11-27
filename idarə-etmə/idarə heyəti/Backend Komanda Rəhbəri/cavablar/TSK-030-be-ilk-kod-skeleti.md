Təsdiq: Tapşırıqlar qəbul edilir. BE-1, BE-2 və BE-3 üzrə ilk işlək kod skeletləri aşağıda təqdim olunur. BE-4 və BE-5 yalnız interfeys/stub səviyyəsində saxlanılır. Bütün kod vahidləri BE-1/BE-2/BE-3 və DOC-001 ilə sinxron şəkildə qeyd olunub.

BE-1 — JSON-RPC 2.0 metod kataloqu, Pydantic sxemləri və xəta kodları

fastapi-jsonrpc kitabxanası JSON-RPC 2.0-ı FastAPI üzərində qurmaq üçün standart yanaşma təqdim edir; lakin biz layihənin tələb etdiyi xüsusi xəta kodlarını (-32001…-32005) özümüz təyin edirik. Standart JSON-RPC xəta kodları -32700…-32603 aralığındadır; -32001…-32005 isə application-specific (device domain) kodlardır.-
1
-
31

si-home/backend/app/rpc/errors.py
python
Copy
Download
"""JSON-RPC 2.0 xəta kodları (BE-1 / DOC-001).
Mənbə həqiqəti: si-home/contracts/il-2-device.json
"""
from enum import IntEnum


class JsonRpcErrorCode(IntEnum):
    # Standart JSON-RPC 2.0 xəta kodları
    PARSE_ERROR = -32700
    INVALID_REQUEST = -32600
    METHOD_NOT_FOUND = -32601
    INVALID_PARAMS = -32602
    INTERNAL_ERROR = -32603

    # SI-HOME device domain xəta kodları (BE-1)
    DEVICE_NOT_FOUND = -32001
    COMMAND_EXECUTION_FAILED = -32002
    TELEMETRY_STREAM_ERROR = -32003
    STATE_RETRIEVAL_ERROR = -32004
    VLAN_ACCESS_DENIED = -32005


class JsonRpcError(Exception):
    """JSON-RPC xətası üçün əsas sinif."""

    def __init__(self, code: int, message: str, data: dict | None = None):
        self.code = code
        self.message = message
        self.data = data or {}
        super().__init__(message)
si-home/backend/app/rpc/schemas.py
python
Copy
Download
"""JSON-RPC 2.0 sorğu/cavab sxemləri (BE-1 / DOC-001)."""
from typing import Any, Literal

from pydantic import BaseModel, Field


class JsonRpcRequest(BaseModel):
    jsonrpc: Literal["2.0"] = "2.0"
    id: str | int | None = None
    method: str
    params: dict[str, Any] = Field(default_factory=dict)


class JsonRpcErrorResponse(BaseModel):
    jsonrpc: Literal["2.0"] = "2.0"
    id: str | int | None = None
    error: dict[str, Any]


class JsonRpcSuccessResponse(BaseModel):
    jsonrpc: Literal["2.0"] = "2.0"
    id: str | int | None = None
    result: Any


# Device metodları üçün xüsusi parametr sxemləri
class DeviceCommandExecuteParams(BaseModel):
    device_id: str
    command: str
    args: dict[str, Any] = Field(default_factory=dict)


class DeviceStateGetParams(BaseModel):
    device_id: str


class DeviceTelemetryStreamParams(BaseModel):
    device_id: str
    stream_id: str | None = None
si-home/backend/app/rpc/methods.py
python
Copy
Download
"""JSON-RPC 2.0 metod kataloqu və dispatcher (BE-1 / DOC-001)."""
from typing import Any, Awaitable, Callable

from .errors import JsonRpcError, JsonRpcErrorCode
from .schemas import (
    DeviceCommandExecuteParams,
    DeviceStateGetParams,
    DeviceTelemetryStreamParams,
    JsonRpcErrorResponse,
    JsonRpcRequest,
    JsonRpcSuccessResponse,
)

MethodHandler = Callable[[dict[str, Any]], Awaitable[Any]]

METHOD_CATALOG: dict[str, MethodHandler] = {}


def register_method(name: str):
    def decorator(handler: MethodHandler) -> MethodHandler:
        METHOD_CATALOG[name] = handler
        return handler

    return decorator


@register_method("device.command.execute")
async def device_command_execute(params: dict[str, Any]) -> dict[str, Any]:
    try:
        parsed = DeviceCommandExecuteParams(**params)
    except Exception as exc:
        raise JsonRpcError(
            code=JsonRpcErrorCode.INVALID_PARAMS,
            message="Invalid params for device.command.execute",
            data={"detail": str(exc)},
        )
    # BE-2 VLAN yoxlaması burada inteqrasiya olunacaq
    return {"device_id": parsed.device_id, "status": "queued"}


@register_method("device.state.get")
async def device_state_get(params: dict[str, Any]) -> dict[str, Any]:
    try:
        parsed = DeviceStateGetParams(**params)
    except Exception as exc:
        raise JsonRpcError(
            code=JsonRpcErrorCode.INVALID_PARAMS,
            message="Invalid params for device.state.get",
            data={"detail": str(exc)},
        )
    return {"device_id": parsed.device_id, "state": "online"}


@register_method("device.telemetry.stream")
async def device_telemetry_stream(params: dict[str, Any]) -> dict[str, Any]:
    try:
        parsed = DeviceTelemetryStreamParams(**params)
    except Exception as exc:
        raise JsonRpcError(
            code=JsonRpcErrorCode.INVALID_PARAMS,
            message="Invalid params for device.telemetry.stream",
            data={"detail": str(exc)},
        )
    return {"device_id": parsed.device_id, "stream_id": parsed.stream_id or "default"}


async def dispatch(
    request: JsonRpcRequest,
) -> JsonRpcSuccessResponse | JsonRpcErrorResponse:
    handler = METHOD_CATALOG.get(request.method)
    if handler is None:
        return JsonRpcErrorResponse(
            id=request.id,
            error={
                "code": JsonRpcErrorCode.METHOD_NOT_FOUND,
                "message": f"Method not found: {request.method}",
            },
        )
    try:
        result = await handler(request.params)
        return JsonRpcSuccessResponse(id=request.id, result=result)
    except JsonRpcError as exc:
        return JsonRpcErrorResponse(
            id=request.id,
            error={"code": exc.code, "message": exc.message, "data": exc.data},
        )
    except Exception as exc:
        return JsonRpcErrorResponse(
            id=request.id,
            error={
                "code": JsonRpcErrorCode.INTERNAL_ERROR,
                "message": "Internal error",
                "data": {"detail": str(exc)},
            },
        )
BE-2 — VLAN A/B/C sərhəd marşrutlaşdırması (default-deny)

VLAN A:10, B:20, C:30. Default-deny prinsipi: heç bir çarpaz VLAN keçidi açıq şəkildə icazə verilmədikcə qadağandır.

si-home/backend/app/core/security.py
python
Copy
Download
"""VLAN sərhəd marşrutlaşdırması (default-deny) — BE-2 / DOC-001.
VLAN A:10, B:20, C:30.
"""
from typing import Awaitable, Callable

from fastapi import Request, status
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

VLAN_A = 10
VLAN_B = 20
VLAN_C = 30

# Default-deny: yalnız açıq şəkildə icazə verilən keçidlər
ALLOWED_VLAN_TRANSITIONS: dict[int, set[int]] = {
    VLAN_A: {VLAN_A},
    VLAN_B: {VLAN_B},
    VLAN_C: {VLAN_C},
}


class VLANBoundaryMiddleware(BaseHTTPMiddleware):
    """Hər sorğuda VLAN sərhədini yoxlayır və default-deny tətbiq edir."""

    async def dispatch(
        self, request: Request, call_next: Callable[[Request], Awaitable]
    ):
        vlan_header = request.headers.get("X-VLAN-ID")
        if vlan_header is None:
            return self._deny("VLAN ID təqdim edilməyib")

        try:
            source_vlan = int(vlan_header)
        except ValueError:
            return self._deny("Yanlış VLAN ID formatı")

        target_header = request.headers.get("X-Target-VLAN")
        target_vlan = source_vlan
        if target_header is not None:
            try:
                target_vlan = int(target_header)
            except ValueError:
                return self._deny("Yanlış hədəf VLAN ID formatı")

        if target_vlan not in ALLOWED_VLAN_TRANSITIONS.get(source_vlan, set()):
            return self._deny(
                f"VLAN {source_vlan} -> VLAN {target_vlan} keçidi qadağandır"
            )

        return await call_next(request)

    @staticmethod
    def _deny(message: str) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_403_FORBIDDEN,
            content={
                "jsonrpc": "2.0",
                "error": {
                    "code": -32005,  # VLAN_ACCESS_DENIED
                    "message": message,
                },
                "id": None,
            },
        )
si-home/backend/app/domain/device/service.py (VLAN-aware domain interfeysi)
python
Copy
Download
"""Device domain xidməti — BE-2 / DOC-001.
VLAN yoxlaması device əməliyyatlarından əvvəl aparılmalıdır.
"""
from typing import Any, Protocol


class DeviceService(Protocol):
    async def execute_command(
        self, device_id: str, command: str, args: dict[str, Any]
    ) -> dict[str, Any]: ...

    async def get_state(self, device_id: str) -> dict[str, Any]: ...

    async def stream_telemetry(
        self, device_id: str, stream_id: str | None
    ) -> dict[str, Any]: ...
BE-3 — Hər hop üzrə latency ölçmə middleware-i (<100ms büdcə)

Middleware hər sorğunun emal müddətini ölçür, X-Latency-Ms header-i əlavə edir və 100 ms büdcə aşıldıqda xəbərdarlıq yazır. Bənzər yanaşma FastAPI ekosistemində geniş istifadə olunur.-
22

si-home/backend/app/core/middleware/latency.py
python
Copy
Download
"""Hər hop üzrə latency ölçmə middleware-i — BE-3 / DOC-001.
<100ms büdcə yoxlanışı.
"""
import time
from typing import Awaitable, Callable

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

LATENCY_BUDGET_MS = 100.0


class LatencyMiddleware(BaseHTTPMiddleware):
    """Sorğunun emal müddətini ölçür və büdcəni aşırsa xəbərdarlıq edir."""

    async def dispatch(
        self, request: Request, call_next: Callable[[Request], Awaitable[Response]]
    ) -> Response:
        start = time.perf_counter()
        response = await call_next(request)
        elapsed_ms = (time.perf_counter() - start) * 1000.0

        response.headers["X-Latency-Ms"] = f"{elapsed_ms:.2f}"

        if elapsed_ms > LATENCY_BUDGET_MS:
            # Real sistemdə structured logging / metrics istifadə edilməlidir
            print(
                f"[LATENCY BUDGET EXCEEDED] "
                f"{request.method} {request.url.path} "
                f"- {elapsed_ms:.2f}ms > {LATENCY_BUDGET_MS}ms"
            )

        return response
si-home/backend/app/main.py (middleware-lərin qoşulması)
python
Copy
Download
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
BE-4 & BE-5 — Yalnız interfeys və stub
si-home/backend/app/core/memory_isolation.py
python
Copy
Download
"""Yaddaş izolyasiyası interfeysi — BE-4 / DOC-001 (YALNIZ STUB)."""
from abc import ABC, abstractmethod


class MemoryIsolation(ABC):
    @abstractmethod
    async def allocate(self, context_id: str, size_bytes: int) -> str: ...

    @abstractmethod
    async def free(self, context_id: str, allocation_id: str) -> None: ...

    @abstractmethod
    async def verify_isolation(self, context_a: str, context_b: str) -> bool: ...
si-home/backend/app/core/fail_safe.py
python
Copy
Download
"""Fail-Safe v1 interfeysi — BE-5 / DOC-001 (YALNIZ STUB)."""
from abc import ABC, abstractmethod
from enum import Enum


class FailSafeState(Enum):
    NORMAL = "normal"
    DEGRADED = "degraded"
    SAFE_MODE = "safe_mode"


class FailSafeController(ABC):
    @abstractmethod
    async def get_state(self) -> FailSafeState: ...

    @abstractmethod
    async def trigger_safe_mode(self, reason: str) -> None: ...

    @abstractmethod
    async def recover(self) -> None: ...
Qeydlər və növbəti addımlar

Xəta kodlarının dəqiqləşdirilməsi: -32001…-32005 kodlarının mənaları si-home/contracts/il-2-device.json faylından təsdiqlənməlidir. Yuxarıdakı təyinatlar ilkin versiyadır; kontraktda fərqli mesajlar varsa, errors.py uyğunlaşdırılmalıdır.

VLAN mənbəyi: Stubda VLAN ID X-VLAN-ID header-indən oxunur. Real sistemdə JWT claims-dən (vlan_id) götürülməlidir.

Latency loglaması: print əvəzinə structured logging (məsələn, structlog) və ya Prometheus metriki inteqrasiya edilməlidir.

BE-4/BE-5: Bu sprintdə yalnız interfeyslər təqdim olunub; real implementasiya növbəti sprintə planlaşdırılmalıdır.