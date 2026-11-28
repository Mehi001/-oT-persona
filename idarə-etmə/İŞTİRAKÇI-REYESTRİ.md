# İŞTİRAKÇI REYESTRİ — SI-HOME

**Hazırlayan:** Səadət xanım (`BRD-001` — Resursların İdarəsi Rəhbəri)  
**Qeydiyyata alan:** Mərkəzi Agent (`AGT-000`)  
**Yenilənmə:** 2026-11-28 (`TSK-027` / Dalğa 3 — Yeni İşçi Heyəti İnteqrasiyası)  
**Status:** 14 aktiv iştirakçı (`Q-005`, `Q-009`, `Q-012`, `Q-014`, `TSK-DEV-001..002`)

---

| ID | Ad | Rol | Sahə / Bölmə | Təyin Edilmiş Model | Fallback Modeli | S2 Statusu | Məhdudiyyətlər və Səlahiyyətlər |
|---|---|---|---|---|---|---|---|
| `USR-001` | Məhəmməd Zeynalov | Project Owner | Ümumi Rəhbərlik | — (İnsan) | — | Aktiv | Yekun veto və büdcə təsdiqi |
| `AGT-000` | Koordinator | Sistem Orkestratoru | Mərkəzi İdarəetmə | Gemini 2.5 Flash | DeepSeek V3.2 | Aktiv | Tapşırıq yönləndirmə, kvota nəzarəti |
| `BRD-001` | Səadət | Resursların İdarəsi Rəhbəri | İdarə Heyəti (Maliyyə/HR) | Gemini 2.5 Pro | Claude Haiku 4.5 | Aktiv | Büdcə bloku, kvota dondurma; Kod yazmaq qadağandır |
| `BRD-002` | Əlyağa | CTO (Texniki Direktor) | İdarə Heyəti (Memarlıq) | DeepSeek R1 / V3.2 | Gemini 2.5 Pro | Aktiv | Texniki qəbul (TSK-032), L1–L4 nəzarət; Kod yazmaq qadağandır |
| `BRD-003` | Faiq | PM (Layihə Meneceri) | İdarə Heyəti (Planlama) | Claude Sonnet (Qənaət) | Gemini 2.5 Pro | Aktiv (Limitli) | Yalnız kritik sprint qərarları; Kod yazmaq qadağandır |
| `BRD-004` | Yasir | Təhlükəsizlik Rəhbəri | İdarə Heyəti (Security) | Claude Haiku 4.5 | DeepSeek V3.2 | Hazırlıq (D3) | Audit və kritik risk vetosu; S2-də yalnız təhlükəsizlik rəyi |
| `TM-DOC-001` | Mulan | Sənədləşmə Rəhbəri | Dalğa 1 — Dok. | Gemini 2.5 Flash | DeepSeek V3.2 | Dəstək (S2) | DOC-001 və API müqavilə yeniləmələri |
| `TM-AI-001` | Emilya | AI Tədqiqat Rəhbəri | Dalğa 1 — AI/ADR | Gemini 2.5 Pro | DeepSeek R1 | Dəstək (S2) | ADR-002/003 inteqrasiya konsultasiyası |
| `TM-HWNET-001` | Hüseyn | Hardware & Şəbəkə Rəhbəri | Dalğa 1 — İnfrastruktur | DeepSeek V3.2 | Gemini 2.5 Flash | Dəstək (S2) | VLAN/Edge konfiqurasiyası; Tətbiq kodu yazmaq qadağandır |
| `TM-BE-001` | Rəşad | Backend Team Lead | Dalğa 2 — Backend | DeepSeek V3.2 | Gemini 2.5 Flash | Aktiv (Əsas) | FastAPI, WebSockets, DB sxemləri, L2/L3 API-lər |
| `TM-FE-001` | Murad | Frontend Team Lead | Dalğa 2 — Frontend | Claude Haiku 4.5 | DeepSeek V3.2 | Aktiv (Əsas) | React 18, TypeScript, Zustand, Tailwind, Class C UI |
| `TM-QA-001` | Fəridə | Test və QA Rəhbəri | Dalğa 3 — Keyfiyyət | Gemini 2.5 Flash | DeepSeek V3.2 | Gözləmədə (D3) | S2 sonunda inteqrasiya test planını təhvil alır |
| `DEV-BE-002` | Teymur | Backend Core Developer | Dalğa 3 — İşçi Heyəti | DeepSeek V3.2 | Gemini 2.5 Pro | Aktiv (Kod) | Sırf kod yazır; RPC dispatch, fail-closed qapısı və metodlar |
| `DEV-SEC-001` | Kamran | Guardrail & Policy Developer | Dalğa 3 — İşçi Heyəti | Gemini 3.1 Pro | DeepSeek V3.2 | Aktiv (Kod) | Sırf kod yazır; PreExecutionGate siyasətləri və limit qorunması |
