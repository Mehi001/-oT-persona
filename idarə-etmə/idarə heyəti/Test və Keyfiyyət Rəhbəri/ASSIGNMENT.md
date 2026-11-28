# GÜNLÜK TAPŞIRIQ VƏ TƏLİMAT (ASSIGNMENT) — TM-QA-001

**İcraçı:** Fəridə (`TM-QA-001` — Test və QA Komanda Rəhbəri)  
**Təyin edən:** Layihə Sahibi (`USR-001`) / Mərkəzi Agent (`AGT-000`) vasitəsilə  
**Tapşırıq Kodu:** `TSK-036`  
**Tarix:** 28 Noyabr 2026  
**Status:** İcrada  

---

## 1. Məqsəd və Kontekst

Dalğa 2 / S2 mərhələsi uğurla başa çatıb. Backend Lead Rəşad (`TM-BE-001`) BE-6 Guardrails və 19/19 keçən testləri, Frontend Lead Murad (`TM-FE-001`) FE-5..7 və Default-Deny `apiFetch` inteqrasiyasını təhvil verib. CTO Əlyağa `TSK-035` ilə S2-ni rəsmi təsdiqləyib və S3 (İnteqrasiya və QA) mərhələsinə keçidi tövsiyə edib.

Layihə Sahibinin (`USR-001`) əmrinə əsasən, S3 çərçivəsində **müstəqil test və keyfiyyət auditi** birbaşa sizin tərəfinizdən icra edilməlidir. Mərkəzi agent kod yazmır; bütün audit nəticələri və test strategiyası sizin rəsmi hesabatınız əsasında repoya daxil ediləcək və idarə heyətinin müvafiq üzvlərinə (PM, CTO, Təhlükəsizlik) təqdim olunacaqdır.

---

## 2. Nəzərdən Keçiriləcək Əsas Mənbələr (Repo)

1. `si-home/contracts/backend-frontend.yaml` (OpenAPI 3.1) və `si-home/contracts/il-2-device.json`.
2. `si-home/backend/` (FastAPI, `guardrails/`, `core/security.py`, 19 keçən test).
3. `si-home/frontend/` (React/TS, `shared/api/client.ts` `X-VLAN-ID: 20`, `DashboardPage`, `ContextMemoryPage`, `ApprovalFlow`).
4. `idarə-etmə/idarə heyəti/CTO/cavablar/TSK-035-cto-s2-baglanmasi-ve-s3-reyi.md` (CTO S3 tələbləri).
5. `idarə-etmə/idarə heyəti/Təhlükəsizlik Rəhbəri/cavablar/TSK-018-huseyn-adr002-adr003-audit-reyi.md` (Təhlükəsizlik qapıları).

---

## 3. İcra Tələbləri və Gözlənilən Nəticələr

Zəhmət olmasa aşağıdakı istiqamətlər üzrə müstəqil keyfiyyət auditini aparın:

1. **BE↔FE Kontrakt və Default-Deny Uyğunluğu:**
   - Frontend `client.ts` sorğularında `X-VLAN-ID: 20` başlığının avtomatik göndərilməsi və Backend `security.py` Default-Deny qaydalarına uyğunluq.
2. **BE-6 Guardrails və Sərhəd Qiymətləri:**
   - Temperatur (15.0–30.0°C) və İşıq (0–100%) limitlərinin pozulduqda Sinif C-yə avtomatik eskalasiya mexanizminin yoxlanması.
3. **Latency və Fail-Safe Qorunması:**
   - Sub-100ms latency büdcəsi və hədd aşıldıqda Fail-Safe reaksiyası.
4. **Sinif C İnsan Təsdiqi Axını:**
   - İnsan təsdiqi olmadan kritik əməliyyatların icra edilməməsi zəmanəti.
5. **Rəsmi QA Qərarı və Hesabat (`QA-S3-001` / `TSK-036`):**
   - Nəticələrin İdarə Heyətinə (PM Faiq, CTO Əlyağa, Təhlükəsizlik Hüseyn) təqdimatı üçün yekun qərar: **TƏSDİQ**, **ŞƏRTLİ TƏSDİQ** və ya **VETO/BLOK**.
