# TSK-038 — S3 Test İcra Nəticələri və Mənfi Ssenari Auditi

**Mərhələ:** S3 (İnteqrasiya və Mənfi Test Ssenariləri)  
**Tarix:** 28 Noyabr 2026  
**İcra Edən:** Test runner (Pytest)  
**Test Sənədi:** `si-home/backend/tests/test_negative_s3.py` (Müəllif: TM-BE-001 Rəşad)  
**Ümumi Nəticə:** 27 testdən 23 PASSED, 4 FAILED  

---

## 1. İcra Xülasəsi

QA Lead Fəridənin `QA-S3-001` hesabatında tələb etdiyi 8 mənfi ssenari testi backend komandası tərəfindən yazılaraq icra edildi. Nəticələr QA-nın audit qeydlərini və narahatlıqlarını faktiki olaraq təsdiqlədi:

| Test | Kateqoriya | Status | Səbəb / Qeyd |
|---|---|---|---|
| `test_missing_vlan_rejected` | Default-Deny | **PASSED** | VLAN başlığı olmadıqda 403 və -32005 qayıdır |
| `test_invalid_vlan_rejected` | Default-Deny | **PASSED** | İcazəsiz VLAN (99) 403 ilə bloklanır |
| `test_unknown_capability_rejected` | Guardrail / RPC | **FAILED** | Naməlum capability qeydiyyatdan keçmədən birbaşa `queued` olur |
| `test_guardrail_missing_temperature` | Guardrail | **FAILED** | Parametrsiz `set_temperature` çağırışı bloklanmır, `queued` olur |
| `test_guardrail_invalid_param_type` | Guardrail | **FAILED** | String arqument (`temperature: "isti"`) 500 `TypeError` atır |
| `test_unapproved_class_c_rejected` | Authorization | **FAILED** | Təsdiqsiz Sinif C əməliyyatı (`unlock_front_door`) birbaşa `queued` olur |
| `test_cross_vlan_memory_isolation` | Memory Isolation | **PASSED** | VLAN kontekstləri arasında yaddaş sızması yoxdur |
| `test_memory_delete_isolation` | Memory / Audit | **PASSED** | ContextMemory DELETE və audit izlənməsi işləyir |

---

## 2. İdarə Heyətinə Təqdimat və Bloklayıcı Məsələlər

1. **Guardrails & ApprovalFlow Boşluğu (Kritik):**
   - Backend `device.command.execute` çağırışında naməlum komandaları və təsdiqsiz Class C komandalarını yoxlamadan qəbul edir.
   - Parametr tipləri (`float/int`) yoxlanmadığı üçün sistem xətası yaranır.
2. **Həll Tələbi:**
   - `PreExecutionGate` parametr tipi və mövcudluq yoxlaması aparmalıdır.
   - Naməlum capability `-32001` və ya `-32602` xətası qaytarmalıdır.
   - Sinif C komandaları `ApprovalFlow` təsdiqi olmadan icra edilməməlidir (`escalated_to_class_c` və ya `pending_approval`).
