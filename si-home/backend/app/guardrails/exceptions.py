"""Guardrail pozuntusu üçün xüsusi istisna (BE-6)."""

class GuardrailViolation(Exception):
    """Sinif B əməliyyatı fiziki limiti aşdıqda qaldırılır."""
    def __init__(self, message: str, capability: str, args: dict):
        self.capability = capability
        self.args = args
        super().__init__(message)
