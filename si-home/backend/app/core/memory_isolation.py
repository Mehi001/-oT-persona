"""Yaddaş izolyasiyası interfeysi — BE-4 / DOC-001 (YALNIZ STUB)."""
from abc import ABC, abstractmethod


class MemoryIsolation(ABC):
    @abstractmethod
    async def allocate(self, context_id: str, size_bytes: int) -> str: ...

    @abstractmethod
    async def free(self, context_id: str, allocation_id: str) -> None: ...

    @abstractmethod
    async def verify_isolation(self, context_a: str, context_b: str) -> bool: ...
