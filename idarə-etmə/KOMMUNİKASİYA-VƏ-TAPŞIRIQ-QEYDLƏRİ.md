# KOMMUNİKASİYA VƏ TAPŞIRIQ QEYDLƏRİ — SI-HOME

> **Qeyd:** Bütün iştirakçıların tam cavab və hesabatları ayrıca burada deyil, hər bir rolun öz qovluğunda (`idarə-etmə/idarə heyəti/<Rol>/cavablar/`) saxlanılır. Bu fayl yalnız tapşırıq və mesaj marşrutlaşdırma indeksidir.

---

## 1. Tapşırıq Reyestri (`SESS-2026-11-26-01`)

| Tapşırıq ID | Məqsəd | Məsul rol | Prioritet / Son tarix | Status | Cavabın Saxlandığı Yer |
|---|---|---|---|---|---|
| `TSK-003` | PM işə qəbul paketi, rəsmi İştirakçı Reyestri və resurs ardıcıllığı tövsiyəsi | Səadət xanım (`BRD-001`) | Kritik (P0) / 2026-11-26 | Tamamlandı (`Q-005`, `Q-006`) | [TSK-003-pm-is-e-qebul-paketi.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/idarə%20heyəti/Resursların%20İdarəsi%20Rəhbəri/cavablar/TSK-003-pm-is-e-qebul-paketi.md) |
| `TSK-004` | PM üçün ətraflı tələblər paketi və ümumi plan/gedişat sahibinin müəyyən edilməsi | Səadət xanım (`BRD-001`) | Kritik (P0) / 2026-11-26 | Tamamlandı | [TSK-004-pm-etrafli-telebler.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/idarə%20heyəti/Resursların%20İdarəsi%20Rəhbəri/cavablar/TSK-004-pm-etrafli-telebler.md) |
| `TSK-005` | 4 əsas sənədin texniki analizi və rəsmi Texniki Vəziyyət Hesabatı (Bənd 9.1) | CTO Əlyağa (`BRD-002`) | Kritik (P0) / 2026-11-26 | Tamamlandı (`D1–D6` çatdırıldı, `Q-T1..Q-T2` cavablandırıldı) | [TSK-005-texniki-veziyyet-hesabati.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/idarə%20heyəti/CTO/cavablar/TSK-005-texniki-veziyyet-hesabati.md) · [D1-D6-adr-ve-texniki-plan.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/idarə%20heyəti/CTO/cavablar/D1-D6-adr-ve-texniki-plan.md) |
| `TSK-006` | Bugünkü işçilərin tələbləri (Təhlükəsizlik, Dalğa 1 komanda rəhbərləri, Bazar araşdırması) | Səadət xanım (`BRD-001`) | Kritik (P0) / 2026-11-26 | Cavab alındı (Layihə sahibinin təsdiqini gözləyir) | [TSK-006-bugunku-isci-telebleri.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/idarə%20heyəti/Resursların%20İdarəsi%20Rəhbəri/cavablar/TSK-006-bugunku-isci-telebleri.md) |
| `TSK-007` | 5 yeni vəzifənin səlahiyyət limitləri, kommunikasiya və müdaxilə sərhədləri | Səadət xanım (`BRD-001`) | Kritik (P0) / 2026-11-26 | Cavab alındı (Layihə sahibinin təsdiqini gözləyir) | [TSK-007-vezife-limitleri-ve-serhedler.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/idarə%20heyəti/Resursların%20İdarəsi%20Rəhbəri/cavablar/TSK-007-vezife-limitleri-ve-serhedler.md) |
| `TSK-008` | Q-T1 və Q-T2 qərarlarının CTO-ya çatdırılması və Dalğa 1 Texniki Brifinqinin alınması | CTO Əlyağa (`BRD-002`) | Yüksək (P1) / 2026-11-26 | Tamamlandı | [Q-T1-Q-T2-cavablar.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/idarə%20heyəti/CTO/cavablar/Q-T1-Q-T2-cavablar.md) |

---

## 2. Marşrutlaşdırma Jurnalı

| Mesaj ID | Tarix və vaxt | Göndərən | Alıcı | Tapşırıq ID | Kanal / Platforma | Çatdırılma statusu | Cavabın yeri |
|---|---|---|---|---|---|---|---|
| `MSG-2026-11-26-001` | 2026-11-26 15:57 | `USR-001` -> `AGT-000` | `BRD-001` (Səadət xanım) | `TSK-003` | Chrome X11 / Google Gemini | Çatdırıldı | `Resursların İdarəsi Rəhbəri/cavablar/TSK-003-pm-is-e-qebul-paketi.md` |
| `MSG-2026-11-26-002` | 2026-11-26 16:22 | `USR-001` -> `AGT-000` | `BRD-001` (Səadət xanım) | `TSK-004` | Chrome X11 / Google Gemini | Çatdırıldı | `Resursların İdarəsi Rəhbəri/cavablar/TSK-004-pm-etrafli-telebler.md` |
| `MSG-2026-11-26-003` | 2026-11-26 16:30 | `USR-001` -> `AGT-000` | `BRD-002` (CTO Əlyağa) | `TSK-005` | Chrome X11 / DeepSeek | Çatdırıldı (59.52KB sənəd paketi) | `CTO/cavablar/TSK-005-texniki-veziyyet-hesabati.md` |
| `MSG-2026-11-26-004` | 2026-11-26 18:39 | `USR-001` -> `AGT-000` | `BRD-001` (Səadət xanım) | `TSK-006` | Chrome X11 / Google Gemini | Çatdırıldı | `Resursların İdarəsi Rəhbəri/cavablar/TSK-006-bugunku-isci-telebleri.md` |
| `MSG-2026-11-26-005` | 2026-11-26 18:39 | `USR-001` -> `AGT-000` | `BRD-002` (CTO Əlyağa) | `Q-007` | Chrome X11 / DeepSeek | Çatdırıldı | `CTO/cavablar/Q-007-dalga-qeydleri.md` |
| `MSG-2026-11-26-006` | 2026-11-26 20:05 | `USR-001` -> `AGT-000` | `BRD-002` (CTO Əlyağa) | `D1–D6` | Chrome X11 / DeepSeek | Çatdırıldı (orijinal mesaj) | `CTO/cavablar/D1-D6-adr-ve-texniki-plan.md` |
| `MSG-2026-11-26-007` | 2026-11-26 20:05 | `USR-001` -> `AGT-000` | `BRD-001` (Səadət xanım) | `TSK-007` | Chrome X11 / Google Gemini | Çatdırıldı | `Resursların İdarəsi Rəhbəri/cavablar/TSK-007-vezife-limitleri-ve-serhedler.md` |
| `MSG-2026-11-26-008` | 2026-11-26 21:16 | `USR-001` -> `AGT-000` | `BRD-002` (CTO Əlyağa) | `TSK-008` | Chrome X11 / DeepSeek | Çatdırıldı və cavab alındı | `CTO/cavablar/Q-T1-Q-T2-cavablar.md` |
| `MSG-2026-11-26-009` | 2026-11-26 21:13 | `USR-001` -> `AGT-000` | `BRD-003` (PM Faiq) | Aktivləşdirmə | Chrome X11 / Claude | Dayandırıldı (Claude platforma limiti bitdi) | Növbəti sessiyaya saxlanıldı |
