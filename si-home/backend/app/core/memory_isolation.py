"""Yaddaş izolyasiyası və sızma filtri — BE-4 / DOC-001 / ADR-003 / B3.
İstifadəçi kontekstlərinin ayrılması və paylaşılan mühitə məlumat sızmasının qarşısının alınması.
"""
import re
from typing import Any


class ContextLeakageFilter:
    """Fərdi məlumatların paylaşılan ev kontekstinə sızmasının qarşısını alan filtr (Hüseyn / TSK-018)."""

    SENSITIVE_PATTERNS = [
        re.compile(r"\b(?:\d{4}[ -]?){3}\d{4}\b"),  # Bank kartı
        re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"),  # E-poçt
        re.compile(
            r"(?i)\b(?:şifrə|parol|password|api[_-]?key|secret|token)\s*[:=]\s*\S+"
        ),  # Gizli açarlar
    ]

    @classmethod
    def sanitize(cls, text: str) -> str:
        """Həssas fərdi məlumatları maskalayır."""
        sanitized = text
        for pattern in cls.SENSITIVE_PATTERNS:
            sanitized = pattern.sub("[REDACTED_SENSITIVE]", sanitized)
        return sanitized


class MemoryIsolationManager:
    """Kontekst əsaslı yaddaş izolyasiyası və kvota idarəçisi."""

    def __init__(self):
        self._store: dict[str, dict[str, Any]] = {}

    def allocate(
        self, context_id: str, record_id: str, data: dict[str, Any]
    ) -> str:
        if context_id not in self._store:
            self._store[context_id] = {}
        self._store[context_id][record_id] = data
        return record_id

    def get_records(self, context_id: str) -> list[dict[str, Any]]:
        return list(self._store.get(context_id, {}).values())

    def free(self, context_id: str, record_id: str) -> bool:
        if context_id in self._store and record_id in self._store[context_id]:
            del self._store[context_id][record_id]
            return True
        return False

    def verify_isolation(self, context_a: str, context_b: str) -> bool:
        """İki müxtəlif kontekst arasında yaddaş kəsişməsinin olmadığını yoxlayır."""
        records_a = set(self._store.get(context_a, {}).keys())
        records_b = set(self._store.get(context_b, {}).keys())
        return len(records_a.intersection(records_b)) == 0


# Qlobal menecer
memory_isolation_manager = MemoryIsolationManager()
