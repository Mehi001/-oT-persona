# KOMMUNİKASİYA VƏ TAPŞIRIQ QEYDLƏRİ — SI-HOME

> **Qeyd:** Bütün iştirakçıların tam cavab və hesabatları ayrıca burada deyil, hər bir rolun öz qovluğunda (`idarə-etmə/idarə heyəti/<Rol>/cavablar/`) saxlanılır. Bu fayl yalnız tapşırıq və mesaj marşrutlaşdırma indeksidir.

---

## 1. Tapşırıq Reyestri (`SESS-2026-11-26-01`)

| Tapşırıq ID | Məqsəd | Məsul rol | Prioritet / Son tarix | Status | Cavabın Saxlandığı Yer |
|---|---|---|---|---|---|
| `TSK-003` | PM işə qəbul paketi, rəsmi İştirakçı Reyestri və resurs ardıcıllığı tövsiyəsi | Səadət xanım (`BRD-001`) | Kritik (P0) / 2026-11-26 | Tamamlandı (`Q-005`, `Q-006`) | [TSK-003-pm-is-e-qebul-paketi.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/idarə%20heyəti/Resursların%20İdarəsi%20Rəhbəri/cavablar/TSK-003-pm-is-e-qebul-paketi.md) |
| `TSK-004` | PM üçün ətraflı tələblər paketi və ümumi plan/gedişat sahibinin müəyyən edilməsi | Səadət xanım (`BRD-001`) | Kritik (P0) / 2026-11-26 | Tamamlandı | [TSK-004-pm-etrafli-telebler.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/idarə%20heyəti/Resursların%20İdarəsi%20Rəhbəri/cavablar/TSK-004-pm-etrafli-telebler.md) |
| `TSK-005` | 4 əsas sənədin texniki analizi və rəsmi Texniki Vəziyyət Hesabatı (Bənd 9.1) | CTO Əlyağa (`BRD-002`) | Kritik (P0) / 2026-11-26 | Cavab alındı (`Q-007` təsdiqləndi; `D1–D3, D6` gözləyir) | [TSK-005-texniki-veziyyet-hesabati.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/idarə%20heyəti/CTO/cavablar/TSK-005-texniki-veziyyet-hesabati.md) |
| `TSK-006` | Bugünkü işçilərin tələbləri (Təhlükəsizlik, Dalğa 1 komanda rəhbərləri, Bazar araşdırması) | Səadət xanım (`BRD-001`) | Kritik (P0) / 2026-11-26 | Cavab alındı (Layihə sahibinin təsdiqini gözləyir) | [TSK-006-bugunku-isci-telebleri.md](file:///run/media/mehemmed/0C18D7CA18D7B146/linux/Ders/it-layihələri/idarə-etmə/idarə%20heyəti/Resursların%20İdarəsi%20Rəhbəri/cavablar/TSK-006-bugunku-isci-telebleri.md) |

---

## 2. Marşrutlaşdırma Jurnalı

| Mesaj ID | Tarix və vaxt | Göndərən | Alıcı | Tapşırıq ID | Kanal / Platforma | Çatdırılma statusu | Cavabın yeri |
|---|---|---|---|---|---|---|---|
| `MSG-2026-11-26-001` | 2026-11-26 15:57 | `USR-001` -> `AGT-000` | `BRD-001` (Səadət xanım) | `TSK-003` | Chrome X11 / Google Gemini | Çatdırıldı | `Resursların İdarəsi Rəhbəri/cavablar/TSK-003-pm-is-e-qebul-paketi.md` |
| `MSG-2026-11-26-002` | 2026-11-26 16:22 | `USR-001` -> `AGT-000` | `BRD-001` (Səadət xanım) | `TSK-004` | Chrome X11 / Google Gemini | Çatdırıldı | `Resursların İdarəsi Rəhbəri/cavablar/TSK-004-pm-etrafli-telebler.md` |
| `MSG-2026-11-26-003` | 2026-11-26 16:30 | `USR-001` -> `AGT-000` | `BRD-002` (CTO Əlyağa) | `TSK-005` | Chrome X11 / DeepSeek | Çatdırıldı (59.52KB sənəd paketi) | `CTO/cavablar/TSK-005-texniki-veziyyet-hesabati.md` |
| `MSG-2026-11-26-004` | 2026-11-26 18:39 | `USR-001` -> `AGT-000` | `BRD-001` (Səadət xanım) | `TSK-006` | Chrome X11 / Google Gemini | Çatdırıldı | `Resursların İdarəsi Rəhbəri/cavablar/TSK-006-bugunku-isci-telebleri.md` |
| `MSG-2026-11-26-005` | 2026-11-26 18:39 | `USR-001` -> `AGT-000` | `BRD-002` (CTO Əlyağa) | `Q-007` | Chrome X11 / DeepSeek | Çatdırıldı | `CTO/cavablar/Q-007-dalga-qeydleri.md` |
