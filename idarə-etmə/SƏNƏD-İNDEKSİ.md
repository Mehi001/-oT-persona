# SƏNƏD İNDEKSİ (AZ TOKENLİ SÜRƏTLİ KEÇİD) — SI-HOME

**Məqsəd:** Bütün əsas layihə sənədlərinin, qərarların və rol çıxışlarının yerini 1 baxışda tapmaq.

---

## 1. Əsas Rəsmi Çıxışlar (`idarə-etmə/sənədlər/`)
| Sənəd ID | Başlıq | Məsul | Status | Fayl |
|---|---|---|---|---|
| `DOC-001 v0.2` | D1 Master Skelet + ADR-001..005 İnteqrasiyası | Mulan (`TM-DOC-001`) | Hazır (30KB) | [DOC-001-D1-Master-Skelet-v0.2.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/sənədlər/DOC-001-D1-Master-Skelet-v0.2.md) |
| `FIN-BUD-001` | Tam və Detallı Büdcə Profili (API, Edge, Cloud, Limit) | Səadət (`BRD-001`) | Hazır | [FIN-BUD-001-Tam-Budce-Profili.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/sənədlər/FIN-BUD-001-Tam-Budce-Profili.md) |
| `IL-2 v0.1` | Hardware ↔ Networking İnterfeys Müqaviləsi & Latency (<100ms) | Yasir (`TM-HWNET-001`) | Hazır | [IL-2-Hardware-Network-Muqavilesi-v0.1.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/sənədlər/IL-2-Hardware-Network-Muqavilesi-v0.1.md) |
| `SEC-AUD-001` | ADR-002 və ADR-003 Təhlükəsizlik Auditi + Fail-Safe v1 | Hüseyn (`BRD-004`) | Şərtlə Təsdiq | [SEC-AUD-001-ADR002-ADR003-Audit.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/sənədlər/SEC-AUD-001-ADR002-ADR003-Audit.md) |

---

## 2. İdarəetmə Mərkəzi (`idarə-etmə/`)
- **Cari Vəziyyət & Qərarlar:** [LAYİHƏNİN-CARİ-VƏZİYYƏTİ.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/LAYİHƏNİN-CARİ-VƏZİYYƏTİ.md)
- **Tapşırıq & Mesaj Jurnalı:** [KOMMUNİKASİYA-VƏ-TAPŞIRIQ-QEYDLƏRİ.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/KOMMUNİKASİYA-VƏ-TAPŞIRIQ-QEYDLƏRİ.md)
- **Aktiv İştirakçı Reyestri:** [İŞTİRAKÇI-REYESTRİ.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/İŞTİRAKÇI-REYESTRİ.md)
- **Sessiya Sonu Hesabatı (28.11):** [SESSIYA-SONU-HESABATI-2026-11-28.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/arxiv/sessiyalar/SESSIYA-SONU-HESABATI-2026-11-28.md)
- **Sessiya Sonu Hesabatı (29.11):** [SESSIYA-SONU-HESABATI-2026-11-29.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/arxiv/sessiyalar/SESSIYA-SONU-HESABATI-2026-11-29.md)
- **İdarəetmə Qaydaları & Struktur:** [İDARƏETMƏ QAYDALARI.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/İDARƏETMƏ%20QAYDALARI.md) · [TƏŞKİLATİ STRUKTUR.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/TƏŞKİLATİ%20STRUKTUR.md)

---

## 3. Rol və İşçi Qovluqları
- **İdarə Heyəti (`idarə-etmə/idarə heyəti/`):** `CTO/`, `PM/`, `Resursların İdarəsi Rəhbəri/`, `Təhlükəsizlik Rəhbəri/`, `Test və Keyfiyyət Rəhbəri/`
- **İşçi Heyəti (`idarə-etmə/işçi heyəti/`):**
  - `DEV-BE-002-Teymur/` — Backend Core (`methods.py` fail-closed dispatch)
  - `DEV-SEC-001-Kamran/` — Guardrail & Policy (`policy_engine.py` sərt tip yoxlaması)

---

## 4. Kod Bazası (`si-home/`)
- **Kontraktlar:** [il-2-device.json](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/si-home/contracts/il-2-device.json)
- **Backend (`si-home/backend/app/`):** `main.py`, `rpc/{errors,schemas,methods}.py`, `core/security.py`, `core/middleware/latency.py`, `domain/device/service.py`, `core/{memory_isolation,fail_safe}.py` (stub)
- **Frontend (`si-home/frontend/src/`):** `features/dashboard/DashboardPage.tsx`, `features/context/ContextMemoryPage.tsx`, `features/approval/ApprovalFlow.tsx`, `shared/components/{LatencyBadge,FailSafeBannerStub}.tsx`
