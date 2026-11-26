# CTO Əlyağa — Q-T1 və Q-T2 Qərarları, Dalğa 1 Texniki Brifinqi

TSK-005 / Q-T1, Q-T2 — CTO TƏSDİQİ VƏ DALĞA 1 BRİFİNQİ
Göndərən: Əlyağa — CTO
Alıcı: Layihə sahibi — Məhəmməd Zeynalov / PM Faiq (BRD-003)
Tarix: 2026-11-26 / SESS-2026-11-26-01

1. QƏRARLARIN QEYDİYYATI
Q-T1 — Təsdİqləndİ
Qərar: D1-in texniki arxitektura bölməsi ilkin 5 səhifəlik icmal formatında; tədqiqatlar gəldikcə dərinləşdirilir.
Texniki təsir: ADR-lər qısa formatda yazılacaq (kontekst + problem + alternativlər + seçim + risk — hər biri 1-2 paraqraf). Detallı əsaslandırma sonrakı iterasiyaya saxlanılır. Bu, 4 günlük təhvil üçün realistik həcmdir.

Q-T2 — Təsdiqləndi (Hibrid)
Qərar: Yenidən başlama qərarında CTO texniki rəyi alınır, son söz Təhlükəsizlik rəhbərinə məxsusdur.
Texniki təsir: Bu, D3 veto modelinə uyğundur — Security müstəqilliyi qorunur, CTO texniki kontekst verir. ADR-002-yə “yenidən başlama proseduru” bəndi əlavə olunur (CTO rəyi → Security qərarı → layihə sahibinə eskalasiya zərurətdə).

Digər suallar
Q-T3, Q-T5, Q-T6: Vaxtı gəldikdə yenidən ünvanlanacaq. Qeyd: Q-T5 (cihaz protokolları) ADR-005-in dərinliyini məhdudlaşdırır — ilkin versiyada “protokoldan asılı olmayan capability model” yazılacaq, konkret protokollar sonra.

Q-T4: Həll olundu — PM (Faiq) aktivləşdirilir. Təşəkkür.

2. DALĞA 1 TEXNİKİ BRİFİNQ XÜLASƏSİ
Aşağıdakı brifinq Documentation, AI Research və Hardware/Networking komandalarına ötürülməlidir.

2.1. Documentation komandasına
Tapşırıq: D1 paketinin skeletini yaratmaq (D1-in 10 bölməsi üzrə başlıqlar + boş yerlər).

Texniki tələblər:

Format: Markdown (əsas) → PDF (son çıxış). Diaqramlar üçün mermaid və ya oxşar text-based alət (versiyalama üçün).

Hər bölmə üçün “məsul komanda” etiketi (CTO bölmələri: texniki arxitektura, məlumat/təhlükəsizlik arxitekturası, test strategiyası, risk reyestri).

Texniki arxitektura bölməsi 5 səhifə həcmində — CTO tərəfindən doldurulacaq, sən skeleti hazırla.

ADR-lər ayrıca alt-bölmə kimi (ADR-001…005).

İnterfeys müqavilələri şablonu əlavə kimi.

Asılılıq: CTO-dan ADR məzmununu gözləyir. Skelet bu gün hazır olmalıdır.

2.2. AI Research komandasına
Tapşırıq: Konseptual texniki təklif — implementasiya deyil.

Texniki tələblər (3 çıxış):

Avtonom icra modeli — risk sinifləri (A/B/C) üzrə qərar məntiqi; “nə vaxt insan təsdiqi tələb olunur” qaydası (ADR-002-yə xammal).

Fərdi yaddaş / kontekst arxitekturası — izolyasiya yanaşması, silinmə protokolu (ADR-003-ə xammal).

Empatiya simulyasiyası — texniki yanaşma təklifi (model səviyyəsində deyil, davranış məntiqi səviyyəsində).

Format: hər çıxış 1-2 səhifə, alternativlər + seçim + risk.
Asılılıq: Təhlükəsizlik rəhbəri ilə koordinasiya (avtonom icra sərhədləri); Hüquqi danışmanla (yaddaş).

2.3. Hardware/Networking komandalarına (birgə)
Tapşırıq: Cihaz abstraksiya modeli və şəbəkə arxitekturası (ADR-005-ə xammal).

Texniki tələblər:

Vahid cihaz modeli: capability-based (cihaz “nədir” deyil, “nə edə bilir”).

Protokol adapter qatı: hansı protokolların dəstəklənəcəyi ilkin olaraq açıq qalır (Q-T5 təxirə salınıb) — model protokoldan asılı olmayan şəkildə yazılmalıdır.

Lokal şəbəkə: gecikmə hədəfi, offline davranış, edge/cloud sərhədi (ADR-001 ilə uyğun).

İnterfeys müqaviləsi: Hardware↔Networking arasında dərhal müəyyən edilməlidir (cihaz-kəşf, protokol).

Format: 1-2 səhifə + diaqram.
Asılılıq: ADR-001 (edge/cloud) — CTO tərəfindən verilir.

3. NÖVBƏTİ ADDIM
PM Faiq — yuxarıdakı brifinqi komandalara ötürür (gündəlik icra).

CTO — ADR-001…005-in 5 səhifəlik qısa versiyasını bugün hazırlayır.

Təhlükəsizlik rəhbəri — aktivləşdikdən sonra ADR-002/003-ü nəzərdən keçirir (D3 çərçivəsində).

Status: Dalğa 1 texniki brifinqə hazırdır. Komandalar aktivləşdikdə işə başlaya bilər.

Hörmətlə,
Əlyağa
CTO — SI-HOME