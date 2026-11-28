# TSK-DEV-001 — Backend Methods & Fail-Closed Dispatch Kodu

**Müəllif:** `DEV-BE-002` Teymur (Backend Core Developer)  
**Model:** DeepSeek / Gemini  
**Tarix:** 28 Noyabr 2026  
**Fayl:** `si-home/backend/app/rpc/methods.py`  

---

## Təsvir
`si-home/backend/app/rpc/methods.py` faylında `dispatch` zənciri təkmilləşdirildi:
1. **Naməlum capability bloklanması:** `KNOWN_COMMANDS` siyahısında olmayan hər bir komanda icraya getmədən dərhal JSON-RPC `-32601` (`METHOD_NOT_FOUND`) xətası ilə rədd edilir.
2. **ApprovalFlow Sinif C qorunması:** `CLASS_C_COMMANDS` (məs: `unlock_front_door`) çağırıldıqda `approval_id` mövcud deyilsə, sorğu birbaşa icra olunmur (`queued` olmur); `status: "pending_approval"` ilə qayıdır.
3. **Guardrails inteqrasiyası:** `PreExecutionGate.validate_command` çağırışı zamanı `GuardrailViolation` aşkar edilərsə, əməliyyat `status: "escalated_to_class_c"` ilə qoruyucu rejimə yönləndirilir.
