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
