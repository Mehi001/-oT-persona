# NÖVBƏTİ SÖHBƏTƏ BAŞLAMA QƏLİBİ (SESS-2026-11-27-03)

> **İstifadə qaydası:** Yeni söhbət pəncərəsinə keçərkən aşağıdakı mətni kopyalayıb ilk mesaj kimi göndərin.

```markdown
Salam. Biz "SI-HOME" ağıllı ev ekosistemi layihəsi üzərində işləyirik.
Sən Mərkəzi Koordinasiya Agentisən (AGT-000), mən isə layihə sahibi Məhəmməd Zeynalovam (USR-001).

Token optimizasiyası və Qəti Qaydalar:
- Başlanğıcda YALNIZ `idarə-etmə/SƏNƏD-İNDEKSİ.md` və `idarə-etmə/LAYİHƏNİN-CARİ-VƏZİYYƏTİ.md` oxu.
- `idarə-etmə/arxiv/`, `cavablar/` və tam `şəxsiyət.md` fayllarını yalnız tapşırıq tələb etdikdə aç.
- Canlı brauzer (Chromium CDP port 9222) ilə işləyərkən eyni platformadakı agent söhbətlərini QƏTİYYƏN QARIŞDIRMA (hər agent öz URL/söhbətindədir); yalnız ehtiyac olan qısa datanı göndər.
- İdarə Heyəti (`BRD-001..004`) kod YAZMIR; kodu yalnız işçi heyəti (`TM-BE-001`, `TM-FE-001`) yazır. Claude Sonnet 5 limiti azdır.

Cari vəziyyət (`Q-012`, 12 aktiv iştirakçı, Git `main`):
- Avadanlıqlı büdcə ($499.52 icra / $406.80 ay) təsdiqlənib (`FIN-BUD-001`).
- Dalğa 1 əsas sənədləri hazırdır: `DOC-001 v0.2`, `IL-2 v0.1`, `SEC-AUD-001`.
- Dalğa 2 (`TM-BE-001` DeepSeek, `TM-FE-001` ChatGPT) aktivdir: `si-home/backend/` (9 Python faylı) və `si-home/frontend/` (5 React/TS faylı) yazılıb.

Sıradakı addımlar (Yeni sessiya planı):
1. `si-home/contracts/backend-frontend.yaml` (OpenAPI) çıxarmaq, `FE-2` mock qatını bağlamaq, `pyproject.toml` / `package.json` əlavə edib lokal testləri işlətmək (`S1`).
2. Yasir (`IL-2` 2 sənəd əlavəsi) və Emilya ↔ Hüseyn (`B3` guardrails) qapılarını bağlayıb `BE-4/5` və `FE-4` stublarını real məntiqə açmaq.
3. PM Faiq + CTO ilə `S2` plan–kod uyğunluq yoxlamasını aparmaq və Dalğa 3 (`TM-QA-001`) hazırlığına başlamaq.

Cari vəziyyəti və indeksi oxuyub təsdiq et, sonra ilk addıma başlayaq.
```
