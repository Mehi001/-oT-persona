"""Hər hop üzrə latency ölçmə middleware-i — BE-3 / DOC-001.
<100ms büdcə yoxlanışı.
"""
import time
from typing import Awaitable, Callable

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

from ..fail_safe import fail_safe_controller

LATENCY_BUDGET_MS = 100.0


class LatencyMiddleware(BaseHTTPMiddleware):
    """Sorğunun emal müddətini ölçür və büdcəni aşırsa Fail-Safe nəzarətçisini məlumatlandırır."""

    async def dispatch(
        self, request: Request, call_next: Callable[[Request], Awaitable[Response]]
    ) -> Response:
        fail_safe_controller.heartbeat()
        start = time.perf_counter()
        response = await call_next(request)
        elapsed_ms = (time.perf_counter() - start) * 1000.0

        response.headers["X-Latency-Ms"] = f"{elapsed_ms:.2f}"
        fail_safe_controller.record_latency(elapsed_ms)

        if elapsed_ms > LATENCY_BUDGET_MS:
            print(
                f"[LATENCY BUDGET EXCEEDED] "
                f"{request.method} {request.url.path} "
                f"- {elapsed_ms:.2f}ms > {LATENCY_BUDGET_MS}ms"
            )

        return response
