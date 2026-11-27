# TSK-032: CTO Əlyağa (BRD-002) — S2 Texniki və Arxitektura Qəbulu Rəyi

**Tarix:** 2026-11-27  
**Məsul:** CTO Əlyağa (`BRD-002` — DeepSeek / DeepThink + Search)  
**Status:** **ŞƏRTLİ TƏSDİQ (Conditional Approval)**  
**Mənbə:** GitHub repo `https://github.com/Mehi001/-oT-persona` (budaq: `main`)

---

## 1. Hazır Kod Bazasının və Kontraktların Uyğunluq Qiymətləndirməsi

### 1.1. Ümumi Qiymətləndirmə Cədvəli

| Sahə | Status | Qeyd |
|---|---|---|
| **DOC-001 v0.2 sənəd strukturu** | ✅ Uyğun | ADR-001…005 daxil edilib, lakin Təklif statusundadır. |
| **IL-2 cihaz kontraktı** | ⚠️ Qismən uyğun | JSON və MD versiyaları arasında bəzi metod adlarında uyğunsuzluq var. |
| **BE-1 (JSON-RPC kataloqu)** | ⚠️ Qismən uyğun | Metod adları düzgündür, lakin xəta kodları IL-2 ilə uyğun deyil. |
| **BE-2 (VLAN Default-Deny)** | ⚠️ Qismən uyğun | `/rpc` üçün düzgün işləyir, `/api/` üçün avtomatik VLAN B təyini default-deny-i yumşaldır. |
| **BE-3 (Latency middleware)** | ✅ Uyğun | 100 ms büdcə, `X-Latency-Ms` header, Fail-Safe inteqrasiyası mövcuddur. |
| **BE-4 (Yaddaş izolyasiyası + sızma filtri)** | ⚠️ Qismən uyğun | `ContextLeakageFilter` işləyir, lakin ADR-003 audit izi və hard-delete ziddiyyəti həll olunmalıdır. |
| **BE-5 (Fail-Safe v1)** | ⚠️ Qismən uyğun | Watchdog (500ms) və latency büdcəsi işləyir, pre-execution gate BE-6 ilə tamamlanmalıdır. |
| **Testlər (8/8)** | ✅ Keçir | Vahid testlər uğurludur, növbəti mərhələdə DAL inteqrasiyası lazımdır. |

---

## 1.2. Aşkar Edilmiş Kritik Uyğunsuzluqlar və Tələblər

### A. Xəta kodlarının semantik uyğunsuzluğu (Kritik — Bloklayıcı)
`si-home/contracts/il-2-device.json` faylında təyin edilmiş rəsmi mənalarla `errors.py` dərhal eyniləşdirilməlidir:
- `-32001`: `CAPABILITY_UNSUPPORTED` (əvvəl: `DEVICE_NOT_FOUND`)
- `-32002`: `AUTH_FAILED` (əvvəl: `COMMAND_EXECUTION_FAILED`)
- `-32003`: `TIMEOUT` (əvvəl: `TELEMETRY_STREAM_ERROR`)
- `-32004`: `DEGRADED_MODE_UNAUTHORIZED` (əvvəl: `STATE_RETRIEVAL_ERROR`)
- `-32005`: `PHYSICAL_DEVICE_FAILURE` (əvvəl: `VLAN_ACCESS_DENIED`)

### B. `/api/` üçün Default-Deny bərpası
`security.py`-də `/api/` sorğuları üçün də `X-VLAN-ID` başlığı mütləq tələb edilməli (frontend sorğularında `X-VLAN-ID: 20` göndərilməli), başlıqsız sorğular qəbul edilməməlidir.

### C. BE-4-də audit izi əlavəsi
`MemoryIsolationManager.free()` metodu qeydi silərkən silinmə tarixçəsini və audit izini qeyd etməlidir.

---

## 2. S2 Qapısı Qərarı: ŞƏRTLİ TƏSDİQ

S2 qapısı **Şərtli Təsdiq** edilir:
1. Xəta kodlarının IL-2 ilə sinxronlaşdırılması və `/api/` Default-Deny tənzimlənməsi dərhal həll edilməlidir.
2. `BE-6` (Sinif B Guardrails: temperatur 15–30°C, işıq 0–100% pre-execution gate) implementasiyası yazılmalıdır.

---

## 3. BE-6 (Sinif B Guardrails) Texniki Göstərişləri

- Qovluq: `si-home/backend/app/guardrails/`
- `limits.py`:
  - `TEMPERATURE_MIN_C = 15.0`, `TEMPERATURE_MAX_C = 30.0`
  - `LIGHT_BRIGHTNESS_MIN = 0`, `LIGHT_BRIGHTNESS_MAX = 100`
- `policy_engine.py`:
  - `PreExecutionGate.validate_command(capability, args)`
  - Limit pozulduqda `GuardrailViolation` qaldırılır və əməliyyat bloklanır/Sinif C-yə yönləndirilir.
- `exceptions.py`:
  - `GuardrailViolation` sinfi.
