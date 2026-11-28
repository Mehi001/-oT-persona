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
        if capability == "set_temperature":
            temp = args.get("temperature")
            if temp is None:
                raise GuardrailViolation("temperature parametri mütləqdir", capability, args)
            if not isinstance(temp, (int, float)):
                raise GuardrailViolation("temperature parametri rəqəm (int/float) olmalıdır", capability, args)
            if not (TEMPERATURE_MIN_C <= temp <= TEMPERATURE_MAX_C):
                raise GuardrailViolation(
                    f"Temperatur {temp} dərəcə icazə verilən aralıqdan kənardadır [{TEMPERATURE_MIN_C}, {TEMPERATURE_MAX_C}]",
                    capability,
                    args,
                )
        elif capability == "set_light":
            brightness = args.get("brightness")
            if brightness is None:
                raise GuardrailViolation("brightness parametri mütləqdir", capability, args)
            if not isinstance(brightness, int):
                raise GuardrailViolation("brightness parametri int olmalıdır", capability, args)
            if not (LIGHT_BRIGHTNESS_MIN <= brightness <= LIGHT_BRIGHTNESS_MAX):
                raise GuardrailViolation(
                    f"İşıq parlaqlığı {brightness} faiz icazə verilən aralıqdan kənardadır [{LIGHT_BRIGHTNESS_MIN}, {LIGHT_BRIGHTNESS_MAX}]",
                    capability,
                    args,
                )
