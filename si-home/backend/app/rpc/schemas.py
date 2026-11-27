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


class DeviceCommandExecuteParams(BaseModel):
    device_id: str
    command: str
    args: dict[str, Any] = Field(default_factory=dict)


class DeviceStateGetParams(BaseModel):
    device_id: str


class DeviceTelemetryStreamParams(BaseModel):
    device_id: str
    stream_id: str | None = None
