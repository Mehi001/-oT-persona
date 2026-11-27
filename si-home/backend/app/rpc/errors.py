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

    # SI-HOME device domain xəta kodları (BE-1 / IL-2)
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
