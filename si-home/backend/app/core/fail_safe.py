"""Fail-Safe v1 nəzarətçisi — BE-5 / DOC-001 / ADR-002 / P-12.
İcra öncəsi qapılar, <100ms gecikmə büdcəsi və 500ms watchdog inteqrasiyası.
"""
from enum import Enum
import time


class FailSafeState(str, Enum):
    NORMAL = "normal"
    DEGRADED = "degraded"
    SAFE_MODE = "safe_mode"


class FailSafeController:
    """Sistemin təhlükəsizlik vəziyyətini tənzimləyən mərkəzi nəzarətçi."""

    def __init__(
        self,
        watchdog_timeout_ms: float = 500.0,
        latency_budget_ms: float = 100.0,
    ):
        self._state = FailSafeState.NORMAL
        self._reason = ""
        self._last_heartbeat = time.perf_counter()
        self.watchdog_timeout_ms = watchdog_timeout_ms
        self.latency_budget_ms = latency_budget_ms
        self._consecutive_latency_violations = 0

    def get_state(self) -> FailSafeState:
        # 500ms Watchdog gecikmə yoxlanışı (CTO TSK-023 tələbi)
        elapsed_since_heartbeat = (
            time.perf_counter() - self._last_heartbeat
        ) * 1000.0
        if (
            self._state != FailSafeState.SAFE_MODE
            and elapsed_since_heartbeat > self.watchdog_timeout_ms
        ):
            self._state = FailSafeState.SAFE_MODE
            self._reason = (
                f"Watchdog timeout: {elapsed_since_heartbeat:.1f}ms > "
                f"{self.watchdog_timeout_ms}ms"
            )
        return self._state

    def get_reason(self) -> str:
        return self._reason

    def heartbeat(self) -> None:
        """Daimi xidmət nəbzi."""
        self._last_heartbeat = time.perf_counter()
        if (
            self._state == FailSafeState.SAFE_MODE
            and "Watchdog" in self._reason
        ):
            self._state = FailSafeState.DEGRADED

    def record_latency(self, latency_ms: float) -> None:
        """Hər hop gecikməsini qeyd edir və büdcə hədlərini yoxlayır."""
        if latency_ms > self.watchdog_timeout_ms:
            self.trigger_safe_mode(
                f"Kritik gecikmə watchdog həddini aşdı: {latency_ms:.1f}ms"
            )
        elif latency_ms > self.latency_budget_ms:
            self._consecutive_latency_violations += 1
            if self._consecutive_latency_violations >= 3:
                self._state = FailSafeState.DEGRADED
                self._reason = (
                    f"Ardıcıl 3 sorğuda gecikmə büdcəsi aşıldı "
                    f"(> {self.latency_budget_ms}ms)"
                )
        else:
            self._consecutive_latency_violations = 0
            if self._state == FailSafeState.DEGRADED:
                self._state = FailSafeState.NORMAL
                self._reason = ""

    def trigger_safe_mode(self, reason: str) -> None:
        """Kritik xəta zamanı sistemi Fail-Safe rejiminə keçirir."""
        self._state = FailSafeState.SAFE_MODE
        self._reason = reason

    def recover(self) -> None:
        """Sistemi normal iş rejiminə qaytarır."""
        self._state = FailSafeState.NORMAL
        self._reason = ""
        self._consecutive_latency_violations = 0
        self._last_heartbeat = time.perf_counter()


# Qlobal tək instansiya
fail_safe_controller = FailSafeController()
