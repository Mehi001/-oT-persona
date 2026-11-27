# LAYİHƏNİN CARİ VƏZİYYƏTİ — SI-HOME

**Son yenilənmə:** 2026-11-27 19:07 | **Sessiya:** `SESS-2026-11-27-02` | **Məsul:** `AGT-000` | **Sahib:** Məhəmməd Zeynalov (`USR-001`)  
*(Tam tarixçə: [SESSIYA-SONU-HESABATI-2026-11-27-gunduz.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/arxiv/sessiyalar/SESSIYA-SONU-HESABATI-2026-11-27-gunduz.md) · Sürətli yol xəritəsi: [SƏNƏD-İNDEKSİ.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/SƏNƏD-İNDEKSİ.md))*

---

## 1. Təsdiqlənmiş Qərarlar (Son Vəziyyət)

| ID | Qərar | Tarix |
|---|---|---|
| `Q-001..009` | İdarə heyəti (`BRD-001..004`), Dalğa 1 (`TM-DOC/AI/HWNET-001`) + Kommersiya (`TMP-MKT-001`) aktivləşdirildi; token optimizasiyası aparıldı | 2026-11-25..27 |
| `Q-010` | Hüseyn ADR-002/003-ü "Şərtlə Təsdiq" etdi; PM Faiq P-12/P-13-ü Master Plana əlavə etdi | 2026-11-27 |
| `Q-011..012` | Avadanlıqlı büdcə (**$499.52** icra / **$406.80/ay** prod) təsdiqləndi; **Dalğa 2** (`TM-BE-001`, `TM-FE-001`) işə salındı; **İdarə Heyəti kod yazmır, yalnız işçi heyəti yazır**; `si-home/` monorepo quruldu | 2026-11-27 |

---

## 2. Aktiv İştirakçılar (Cəmi: 12 — [İŞTİRAKÇI-REYESTRİ.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/İŞTİRAKÇI-REYESTRİ.md))

- **Rəhbərlik:** `USR-001` Məhəmməd Zeynalov, `AGT-000` Mərkəzi Agent.
- **İdarə Heyəti (Kod yazmırlar):** `BRD-001` Səadət (Gemini), `BRD-002` CTO Əlyağa (DeepSeek), `BRD-003` PM Faiq (Claude Sonnet 5.5 — *limit azdır!*), `BRD-004` Hüseyn (Gemini).
- **Dalğa 1 + Kommersiya:** `TM-DOC-001` Mulan (ChatGPT), `TM-AI-001` Emilya (Gemini), `TM-HWNET-001` Yasir (DeepSeek), `TMP-MKT-001` Fəridə (ChatGPT+Search).
- **Dalğa 2 (Kod yazan işçi heyəti):** `TM-BE-001` Backend Lead (DeepSeek), `TM-FE-001` Frontend Lead (ChatGPT).

---

## 3. Hazır Artefaktlar və Kod Bazası

- **Sənədlər (`idarə-etmə/sənədlər/`):** `DOC-001 v0.2` (30KB), `FIN-BUD-001` (Büdcə), `IL-2 v0.1` (JSON-RPC + VLAN + <100ms latency), `SEC-AUD-001` (Audit).
- **Kod Bazası (`si-home/`):**
  - `contracts/il-2-device.json` (Mənbə həqiqəti)
  - `backend/app/` (9 Python/FastAPI faylı: `rpc/`, `core/security.py`, `core/middleware/latency.py`, `main.py` + `memory_isolation.py`/`fail_safe.py` stubları)
  - `frontend/src/` (5 React/TS faylı: `DashboardPage.tsx`, `ContextMemoryPage.tsx`, `ApprovalFlow.tsx`, `LatencyBadge.tsx`, `FailSafeBannerStub.tsx`)

---

## 4. Sıradakı Addımlar (Növbəti Sessiya)

1. **S1 Kontrakt Donması & Lokal Testlər:** `backend-frontend.yaml` (OpenAPI) yaradılması, `FE-2` mock qatının bağlanması, `backend` Python və `frontend` Vite/TS əsas konfiqurasiya fayllarının (`pyproject.toml`, `package.json`) yazılıb lokal test edilməsi.
2. **B3 / B5 Bağlanması:** Emilya ↔ Hüseyn guardrails detalları + Yasirin `IL-2`-yə CTO-nun 2 sənəd əlavəsini (adapter gecikməsi, 500ms watchdog) yazması → sonra `BE-4/5` və `FE-4` stublarının açılması.
3. **S2 Plan–Kod Sinxronizasiyası & Dalğa 3 (QA):** PM Faiq və CTO ilə kod–plan uyğunluğu yoxlaması; `TM-QA-001` (Testing/QA) rolunun aktivləşdirilməsi hazırlığı.
4. **Açıq Qərarlar:** `P-13` (SDK endpointləri bu sprintdə çıxarılıbmı / dondurulurmu?) və Hüquqi Danışman vakansiyası.
