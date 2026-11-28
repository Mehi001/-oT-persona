# 🔧 Backend Tapşırıq Faylı — TM-BE-001 (Rəşad)

**Repo:** `https://github.com/Mehi001/-oT-persona` (budaq: `main`, commit: `ab77fae`)  
**Sənin sahən:** `si-home/backend/`  
**Stek:** Python 3.14 · FastAPI · Pydantic v2 · pytest  
**Əsas təlimat mənbələri:** 
* CTO Əlyağanın S2 rəyi: `idarə-etmə/idarə heyəti/CTO/cavablar/TSK-032-cto-s2-sinxronizasiya-qebulu.md`
* IL-2 cihaz müqaviləsi: `si-home/contracts/il-2-device.json`
* Şəxsiyyət sənədin: `idarə-etmə/idarə heyəti/Backend Komanda Rəhbəri/şəxsiyət.md`

---

## 📌 Sıradakı Tapşırıqların (S2 Təsdiqi Üçün İcra Planı)

> **Qeyd:** Hansı sıra ilə, addım-addım (hər tapşırığı ayrı) və ya bütöv şəkildə icra edəcəyini sən seçirsən.

### 1. Xəta Kodlarının IL-2 ilə Sinxronlaşdırılması
* **Fayl:** `app/rpc/errors.py`
* **Mənbə:** `contracts/il-2-device.json`
* **Tələb:** Xəta kodlarını IL-2 rəsmi standartına tam uyğunlaşdır:
  * `-32001`: `CAPABILITY_UNSUPPORTED`
  * `-32002`: `AUTH_FAILED`
  * `-32003`: `TIMEOUT`
  * `-32004`: `DEGRADED_MODE_UNAUTHORIZED`
  * `-32005`: `PHYSICAL_DEVICE_FAILURE`

### 2. `/api/` üçün Sərt Default-Deny Bərpası
* **Fayl:** `app/core/security.py`
* **Mənbə:** CTO TSK-032 bənd 1.2.B
* **Tələb:** Yalnız `/rpc` deyil, `/api/` sorğularında da `X-VLAN-ID` başlığı mütləq tələb edilsin, başlıqsız sorğular 403 (`AUTH_FAILED`) ilə rədd edilsin.

### 3. BE-4 Yaddaş Auditi və Silinmə Tarixçəsi
* **Fayl:** `app/core/memory_isolation.py`
* **Mənbə:** ADR-003 / CTO TSK-032 bənd 1.2.C
* **Tələb:** `MemoryIsolationManager.free()` metodu zamanı silinmə tarixçəsini və audit izini qeyd edən sistem qurulsun.

### 4. BE-6: Sinif B Guardrails (Pre-Execution Gate)
* **Qovluq:** `app/guardrails/` (yeni modullar)
* **Mənbə:** CTO TSK-032 bənd 3
* **Tələb:**
  * `limits.py`: `TEMPERATURE_MIN_C = 15.0`, `TEMPERATURE_MAX_C = 30.0`, `LIGHT_BRIGHTNESS_MIN = 0`, `LIGHT_BRIGHTNESS_MAX = 100`
  * `exceptions.py`: `GuardrailViolation` xəta sinfi
  * `policy_engine.py`: `PreExecutionGate.validate_command(capability, args)` məntiqi — limit pozulduqda `GuardrailViolation` qaldırsın və bloklasın.

### 5. Vahid Testlər
* **Fayl:** `tests/test_api.py`
* **Tələb:** Mövcud 8 testin işləkliyini qorumaqla, yuxarıdakı yeni funksionallıqları əhatə edən vahid testlər əlavə et.

---

## Qaydalar
1. Kod çıxışını tam fayl yolu ilə (`# filename: ...` və ya dəqiq fayl adı ilə) göstər.
2. Cavabını rəsmi hesabat şəklində təqdim et ki, `idarə heyəti/Backend Komanda Rəhbəri/cavablar/` qovluğuna qeyd olunsun.
