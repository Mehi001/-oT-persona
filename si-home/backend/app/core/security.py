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

ALLOWED_VLAN_TRANSITIONS: dict[int, set[int]] = {
    VLAN_A: {VLAN_A},
    VLAN_B: {VLAN_B},
    VLAN_C: {VLAN_C},
}


class VLANBoundaryMiddleware(BaseHTTPMiddleware):
    """Hər sorğuda VLAN sərhədini yoxlayır və default-deny tətbiq edir."""

    EXEMPT_PATHS = {"/health", "/docs", "/openapi.json"}

    async def dispatch(
        self, request: Request, call_next: Callable[[Request], Awaitable]
    ):
        if request.url.path in self.EXEMPT_PATHS:
            return await call_next(request)

        # /api/ sorğuları frontend/istifadəçi kontekstində (VLAN B / 20) qəbul edilə bilər
        vlan_header = request.headers.get("X-VLAN-ID")
        if vlan_header is None:
            if request.url.path.startswith("/api/"):
                source_vlan = VLAN_B
            else:
                return self._deny("VLAN ID təqdim edilməyib")
        else:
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
                    "code": -32005,
                    "message": message,
                },
                "id": None,
            },
        )
