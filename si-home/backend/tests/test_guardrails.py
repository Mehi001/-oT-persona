"""BE-6 Guardrails testləri."""
import pytest
from app.guardrails import GuardrailViolation, PreExecutionGate
from app.guardrails.limits import (
    TEMPERATURE_MIN_C,
    TEMPERATURE_MAX_C,
    LIGHT_BRIGHTNESS_MIN,
    LIGHT_BRIGHTNESS_MAX,
)

def test_temperature_within_limits():
    PreExecutionGate.validate_command("set_temperature", {"temperature": 22.0})
    # Heç bir istisna qalxmamalıdır

def test_temperature_below_min():
    with pytest.raises(GuardrailViolation):
        PreExecutionGate.validate_command("set_temperature", {"temperature": 10.0})

def test_temperature_above_max():
    with pytest.raises(GuardrailViolation):
        PreExecutionGate.validate_command("set_temperature", {"temperature": 35.0})

def test_light_within_limits():
    PreExecutionGate.validate_command("set_light", {"brightness": 50})

def test_light_below_min():
    with pytest.raises(GuardrailViolation):
        PreExecutionGate.validate_command("set_light", {"brightness": -10})

def test_light_above_max():
    with pytest.raises(GuardrailViolation):
        PreExecutionGate.validate_command("set_light", {"brightness": 150})
