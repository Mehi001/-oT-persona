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
