# TAPŞIRIQ — Teymur (DEV-BE-002)

**Tapşırıq Kodu:** `TSK-DEV-001`  
**Hədəf Fayl:** `si-home/backend/app/rpc/methods.py`  
**Məqsəd:** 4 uğursuz testi bağlamaq üçün `dispatch` funksiyasında fail-closed ardıcıllığını təmin etmək.

---

## Texniki Tələb (Kod Spesifikasiyası)

`si-home/backend/app/rpc/methods.py` faylında `dispatch` metodu daxilində aşağıdakı yoxlamaları ardıcıl yerləşdir:

1. **Naməlum capability yoxlanışı:**
   - İcazə verilən capability-lər: `set_temperature`, `set_light`, `get_temperature`, `get_light_status`, `lock_door`, `unlock_front_door`.
   - Əgər `command` bu siyahıda yoxdursa, dərhal JSON-RPC xətası qaytar:
     `{"code": -32601, "message": f"Method/Capability unsupported: {command}"}`

2. **Parametr mövcudluğu və tip yoxlanışı:**
   - `command == "set_temperature"` olduqda:
     - `args` içində `"temperature"` açarı olmalıdır. Əgər yoxdursa və ya `None` olarsa → xəta `-32602` ("Missing required parameter: temperature").
     - Əgər `temperature` dəyəri `int` və ya `float` deyilsə (məsələn, string "isti") → dərhal xəta `-32602` ("Invalid parameter type: temperature must be numeric").
   - `command == "set_light"` olduqda:
     - `args` içində `"brightness"` açarı int olmalıdır (0..100). Əks halda `-32602`.

3. **Sinif C Əməliyyatı və ApprovalFlow yoxlanışı:**
   - Sinif C əməliyyatları (məsələn: `unlock_front_door`):
     - Əgər `args` içində etibarlı `approval_id` yoxdursa, sorğu birbaşa `queued` ola bilməz!
     - Nəticə kimi qaytar: `{"device_id": device_id, "status": "pending_approval", "action": command}` (və ya `"status": "escalated_to_class_c"`).

Xahiş edirik `si-home/backend/app/rpc/methods.py` üçün TAM işlək Python kodunu təqdim et.
