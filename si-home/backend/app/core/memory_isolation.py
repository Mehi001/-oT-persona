# si-home/backend/app/core/memory_isolation.py
"""Yaddaş izolyasiyası və sızma filtri — BE-4 / DOC-001 / ADR-003 / B3."""
import re
import logging
from datetime import datetime, timezone
from typing import Any

logger = logging.getLogger(__name__)

class ContextLeakageFilter:
    """Fərdi məlumatların paylaşılan ev kontekstinə sızmasının qarşısını alan filtr."""
    SENSITIVE_PATTERNS = [
        re.compile(r"\b(?:\d{4}[ -]?){3}\d{4}\b"),
        re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"),
        re.compile(
            r"(?i)\b(?:şifrə|parol|password|api[_-]?key|secret|token)\s*[:=]\s*\S+"
        ),
    ]

    @classmethod
    def sanitize(cls, text: str) -> str:
        sanitized = text
        for pattern in cls.SENSITIVE_PATTERNS:
            sanitized = pattern.sub("[REDACTED_SENSITIVE]", sanitized)
        return sanitized


class MemoryIsolationManager:
    """Kontekst əsaslı yaddaş izolyasiyası və kvota idarəçisi."""
    def __init__(self):
        self._store: dict[str, dict[str, Any]] = {}
        self._audit_log: list[dict[str, Any]] = []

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
            data = self._store[context_id].pop(record_id)
            audit_entry = {
                "action": "free",
                "context_id": context_id,
                "record_id": record_id,
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "data_keys": list(data.keys()),
            }
            self._audit_log.append(audit_entry)
            logger.info("Memory freed: %s", audit_entry)
            return True
        return False

    def get_audit_log(self) -> list[dict[str, Any]]:
        """Silinmə tarixçəsini qaytarır."""
        return list(self._audit_log)

    def verify_isolation(self, context_a: str, context_b: str) -> bool:
        records_a = set(self._store.get(context_a, {}).keys())
        records_b = set(self._store.get(context_b, {}).keys())
        return len(records_a.intersection(records_b)) == 0


# Qlobal menecer
memory_isolation_manager = MemoryIsolationManager()
