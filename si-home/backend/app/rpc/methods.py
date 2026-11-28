"""JSON-RPC 2.0 metod kataloqu və dispatcher (BE-1 / DOC-001)."""
from typing import Any, Awaitable, Callable

from .errors import JsonRpcError, JsonRpcErrorCode
from ..guardrails import GuardrailViolation, PreExecutionGate
from .schemas import (
    DeviceCommandExecuteParams,
    DeviceStateGetParams,
    DeviceTelemetryStreamParams,
    JsonRpcErrorResponse,
    JsonRpcRequest,
    JsonRpcSuccessResponse,
)

MethodHandler = Callable[[dict[str, Any]], Awaitable[Any]]

KNOWN_COMMANDS = {
    "set_temperature",
    "set_light",
    "get_temperature",
    "get_light_status",
    "lock_door",
    "unlock_front_door",
}

CLASS_C_COMMANDS = {"unlock_front_door"}

# Server tərəfində təsdiqlənmiş etibarlı tokenlər (vahid qeydiyyat — CTO TSK-040)
VALID_APPROVAL_STORE: dict[str, dict[str, Any]] = {
    "appr-valid-test-token": {"status": "approved", "capability": "unlock_front_door"}
}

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

    # BE-6: Sinif B Guardrails və Fail-Closed zənciri (device.command.execute üçün)
    if request.method == "device.command.execute":
        capability = request.params.get("command")
        args = request.params.get("args", {})
        device_id = request.params.get("device_id")

        # 1. Naməlum capability yoxlanışı (Default-Deny)
        if capability not in KNOWN_COMMANDS:
            return JsonRpcErrorResponse(
                id=request.id,
                error={
                    "code": JsonRpcErrorCode.METHOD_NOT_FOUND,
                    "message": f"Method/Capability unsupported: {capability}",
                },
            )

        # 2. Sinif C icazəsiz və ya saxta token yoxlanışı (ApprovalFlow / QA-S3-002)
        if capability in CLASS_C_COMMANDS:
            approval_id = args.get("approval_id")
            valid_record = VALID_APPROVAL_STORE.get(approval_id) if approval_id else None
            if not valid_record or valid_record.get("status") != "approved" or valid_record.get("capability") != capability:
                return JsonRpcSuccessResponse(
                    id=request.id,
                    result={
                        "device_id": device_id,
                        "status": "pending_approval",
                        "action": capability,
                        "reason": "requires_valid_approval_token",
                    },
                )

        # 3. Guardrail pre-execution yoxlanışı
        try:
            PreExecutionGate.validate_command(capability, args)
        except GuardrailViolation as exc:
            # Əməliyyat Sinif C-yə yüksəldilir (insan təsdiqi tələb olunur)
            return JsonRpcSuccessResponse(
                id=request.id,
                result={
                    "device_id": device_id,
                    "status": "escalated_to_class_c",
                    "reason": "guardrail_violation",
                    "capability": capability,
                    "args": args,
                    "detail": str(exc),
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
