# TAPŞIRIQ — Kamran (DEV-SEC-001)

**Tapşırıq Kodu:** `TSK-DEV-002`  
**Hədəf Fayl:** `si-home/backend/app/guardrails/policy_engine.py`  
**Məqsəd:** `PreExecutionGate.validate_command` metodunda tip xətalarının (TypeError) və çatışmayan arqumentlərin qarşısını almaq.

---

## Texniki Tələb (Kod Spesifikasiyası)

`si-home/backend/app/guardrails/policy_engine.py` faylında `PreExecutionGate.validate_command(capability: str, args: dict)` funksiyasını təkmilləşdir:

1. `set_temperature` əməliyyatı:
   - `temperature = args.get("temperature")`
   - Əgər `temperature is None` olarsa: `GuardrailViolation("set_temperature üçün temperature parametri mütləqdir", capability, args)` qaldır.
   - Əgər `not isinstance(temperature, (int, float))` olarsa: `GuardrailViolation("temperature parametri rəqəm (int/float) olmalıdır", capability, args)` qaldır.
   - Əgər `temperature < TEMPERATURE_MIN_C or temperature > TEMPERATURE_MAX_C` olarsa: `GuardrailViolation(...)` qaldır.

2. `set_light` əməliyyatı:
   - `brightness = args.get("brightness")`
   - Əgər `brightness is None` və ya `not isinstance(brightness, int)` və ya limitdən kənardırsa → `GuardrailViolation` qaldır.

Xahiş edirik `si-home/backend/app/guardrails/policy_engine.py` üçün TAM işlək Python kodunu təqdim et.
