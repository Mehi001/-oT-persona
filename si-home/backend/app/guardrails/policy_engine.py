"""Siyasət əsaslı pre-execution gate (BE-6 / CTO TSK-023)."""
from .exceptions import GuardrailViolation
from .limits import (
    TEMPERATURE_MIN_C,
    TEMPERATURE_MAX_C,
    LIGHT_BRIGHTNESS_MIN,
    LIGHT_BRIGHTNESS_MAX,
)

class PreExecutionGate:
    """Sinif B əməliyyatlarını icradan əvvəl yoxlayır."""

    @staticmethod
    def validate_command(capability: str, args: dict) -> None:
        """
        capability: əməliyyatın növü (məs. 'set_temperature', 'set_light')
        args: əməliyyatın arqumentləri
        """
        if capability == "set_temperature":
            temp = args.get("temperature")
            if temp is not None and not (TEMPERATURE_MIN_C <= temp <= TEMPERATURE_MAX_C):
                raise GuardrailViolation(
                    f"Temperatur {temp}°C icazə verilən aralıqdan kənardadır "
                    f"[{TEMPERATURE_MIN_C}, {TEMPERATURE_MAX_C}]",
                    capability,
                    args,
                )
        elif capability == "set_light":
            brightness = args.get("brightness")
            if brightness is not None and not (LIGHT_BRIGHTNESS_MIN <= brightness <= LIGHT_BRIGHTNESS_MAX):
                raise GuardrailViolation(
                    f"İşıq parlaqlığı {brightness}% icazə verilən aralıqdan kənardadır "
                    f"[{LIGHT_BRIGHTNESS_MIN}, {LIGHT_BRIGHTNESS_MAX}]",
                    capability,
                    args,
                )
        # Digər Sinif B əməliyyatları üçün genişləndirmə buraya əlavə oluna bilər.
