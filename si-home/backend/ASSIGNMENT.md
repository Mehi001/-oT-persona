# 🔧 Backend Tapşırıq Faylı — TM-BE-001

**Repo:** `https://github.com/Mehi001/-oT-persona`  
**Sənin sahən:** `si-home/backend/`  
**Stek:** Python 3.14 · FastAPI · Pydantic v2 · pytest  
**Kontraktlar:** [`contracts/il-2-device.json`](../contracts/il-2-device.json) və [`contracts/backend-frontend.yaml`](../contracts/backend-frontend.yaml)

---

## Cari Vəziyyət (oxu, dəyişmə)

| Modul | Fayl | Status | Təsvir |
|---|---|---|---|
| **BE-1** (JSON-RPC) | `app/rpc/errors.py`, `app/rpc/schemas.py`, `app/rpc/methods.py` | ✅ Hazır | IL-2-yə izlənən xəta kodları, sxemlər, dispatch |
| **BE-2** (VLAN) | `app/core/security.py` | ✅ Hazır | Default-Deny, VLAN 10/20/30 sərhədləri |
| **BE-3** (Latency) | `app/core/middleware/latency.py` | ✅ Hazır | <100ms büdcə ölçümü, `X-Latency-Ms` header, FailSafe inteqrasiyası |
| **BE-4** (Yaddaş izolyasiyası) | `app/core/memory_isolation.py` | ✅ Real məntiq | `ContextLeakageFilter`, `MemoryIsolationManager` |
| **BE-5** (Fail-Safe) | `app/core/fail_safe.py` | ✅ Real məntiq | 500ms watchdog, degradasiya, safe_mode, bərpa |
| **REST API** | `app/main.py` | ✅ Hazır | Dashboard, Context, Approvals, Fail-Safe endpointləri |
| **Testlər** | `tests/test_api.py` | ✅ 8/8 keçir | VLAN, latency, fail-safe, leakage filter testləri |

---

## Sıradakı Tapşırıqların (oxu, bunu işlə)

### BE-6: Sinif B Guardrails (Pre-Execution Gate)
**Mənbə:** Hüseyn TSK-018 + CTO TSK-023 — ADR-002 tələbi  
**Fayl:** `app/core/guardrails.py` (yeni fayl yarat)  
**Tələblər:**
- Sinif B əməliyyatlarının fiziki limitləri (temperatur 15–30°C, işıq 0–100%) siyasət əsaslı yoxlanmalıdır.
- Limit aşıldıqda əməliyyat Sinif C-yə yüksəldilir (insan təsdiqi tələb olunur).
- `dispatch()` funksiyasından (`rpc/methods.py`) çağırılmalıdır.

### BE-7: IL-2-yə Adapter Gecikməsi Sənədləşdirməsi
**Mənbə:** CTO TSK-023 şərti  
**Fayl:** `../contracts/il-2-device.json` — `latency_budget` bölməsinə `adapter_overhead_ms` əlavə et.

### BE-8: Watchdog Gateway Nasazlıq Ssenarisi
**Mənbə:** CTO TSK-023 şərti  
**Tələb:** 500ms watchdog müddəti latency büdcəsindən 5x böyükdür — bu fərqi sənədləşdir (normal gecikmə vs gateway nasazlığı).

---

## Qaydalar

1. `contracts/backend-frontend.yaml` OpenAPI kontraktını CTO təsdiqi olmadan **dəyişmə**.
2. Mövcud `tests/test_api.py` testlərini **pozma** — yeni testlər əlavə et.
3. Kod çıxışını **tam fayl yolu ilə** göstər. `AGT-000` commit edəcək.
4. `İdarə Heyəti sahəsinə müdaxilə etmə` — sənin sahən yalnız `si-home/backend/`.
