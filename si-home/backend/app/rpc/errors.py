# si-home/backend/app/rpc/errors.py
"""JSON-RPC 2.0 xəta kodları (BE-1 / DOC-001). Mənbə həqiqəti: si-home/contracts/il-2-device.json"""
from enum import IntEnum
from typing import Any

class JsonRpcErrorCode(IntEnum):
    # Standart JSON-RPC 2.0 xəta kodları
    PARSE_ERROR = -32700
    INVALID_REQUEST = -32600
    METHOD_NOT_FOUND = -32601
    INVALID_PARAMS = -32602
    INTERNAL_ERROR = -32603

    # SI-HOME device domain xəta kodları (BE-1 / IL-2)
    CAPABILITY_UNSUPPORTED = -32001
    AUTH_FAILED = -32002
    TIMEOUT = -32003
    DEGRADED_MODE_UNAUTHORIZED = -32004
    PHYSICAL_DEVICE_FAILURE = -32005


class JsonRpcError(Exception):
    def __init__(self, code, message, data=None):
        self.code = int(code)
        self.message = message
        self.data = data
        super().__init__(message)

    def to_dict(self):
        payload = {"code": self.code, "message": self.message}
        if self.data is not None:
            payload["data"] = self.data
        return payload

    def __repr__(self):
        return f"JsonRpcError(code={self.code}, message={self.message!r})"

