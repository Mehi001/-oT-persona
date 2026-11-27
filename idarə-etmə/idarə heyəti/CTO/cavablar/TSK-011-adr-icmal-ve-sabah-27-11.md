# TSK-011 — CTO GÜNÜN SON HESABATI
Göndərən: Əlyağa — CTO
Alıcı: USR-001 (Mərkəzi Agent vasitəsilə) / PM Faiq, Dalğa 1 komandaları, Təhlükəsizlik rəhbəri
Tarix: 2026-11-27 00:55 / SESS-2026-11-26-01
Status: Günün son hesabatı

1. ADR-001…005 — 5 SƏHİFƏLİK TEXNİKİ ARXİTEKTURA İCMALI (ilkin mətn)
Qeyd: Q-T1-ə uyğun olaraq qısa format. Hər ADR: kontekst + problem + alternativlər + seçim + risk. Tam əsaslandırma sonrakı iterasiyaya saxlanılır. Documentation komandası bunu D1 skeletinin “Texniki arxitektura” bölməsinə yerləşdirir.

ADR-001 — Edge/Cloud Sərhədi
Kontekst: Aşağı gecikmə, offline davranış və məxfilik tələbi; eyni zamanda “düşünən sistem” ağır analitika tələb edir.
Problem: Hansı funksiya harada icra olunur?
Alternativlər: (A) tam cloud — sadə, gecikmə/offline zəif; (B) tam edge — məxfilik güclü, cihaz gücü məhdud; (C) hibrid.
Seçim (təklif): C — idarəetmə edge-də, analitika cloud-da. Kritik idarəetmə (cihaz komandaları, təhlükəsizlik qapıları) edge-də → offline işləyir, gecikmə aşağı; ağır analitika (kontekst, uzunmüddətli yaddaş) cloud-da → cihaz yükü azalır.
Risk: sinxronizasiya mürəkkəbliyi; şəbəkə kəsildikdə kontekst uyğunsuzluğu; cloud xərci.
Geri dönüş: modul sərhədləri edge-ə əlavə funksiya köçürməyə imkan verir.

ADR-002 — Avtonom İcra İcazə Modeli
Kontekst: İnsan təsdiqi olmadan fiziki/virtual icra tələbi — ən yüksək risk sinfi.
Problem: Hansı əməliyyat hansı nəzarət altında?
Alternativlər: (A) vahid icazə modeli — sadə, risk fərqini nəzərə almır; (B) risk sinifləri + default-deny.
Seçim (təklif): B.

Sinif	Nümunə	Nəzarət
A	Məlumat oxuma, status	Avtomatik + audit
B	Daxili vəziyyət dəyişikliyi (işıq, temperatur)	Siyasət əsaslı avtomatik + audit
C	Fiziki təsir, xarici öhdəlik, məlumat paylaşımı	İnsan təsdiqi məcburi
Prinsiplər: default-deny; fail-stop (şübhədə dayan); hər B/C üçün audit izi + geri qaytarma planı.
Risk: C sinfinin həddinin yanlış təyini.
Q-T2 hibrid veto: yenidən başlama qərarında CTO texniki rəyi alınır, son söz Təhlükəsizlik rəhbərinə.
Status: Təhlükəsizlik rəhbəri ilə rəsmiləşdirmə tələb edir.

ADR-003 — Fərdi Yaddaş İzolyasiyası
Kontekst: “İstifadəçinin tam idarəsində yaddaş” + silinmə protokolu tələbi.
Problem: Fərqli ailə üzvlərinin kontekstləri necə ayrılır və silinir?
Alternativlər: (A) vahid yaddaş + giriş nəzarəti — sadə, sızma riski yüksək; (B) fərdi izolyasiya edilmiş kontekstlər + paylaşılan “ev kontekst”i.
Seçim (təklif): B. İzolyasiya arxitektura səviyyəsində (defense in depth), silinmə protokolu hər kontekst üçün ayrıca.
Risk: paylaşılan kontekstin sərhədi; silinmənin geri qaytarılmazlığı.
Status: Hüquqi danışman + Təhlükəsizlik rəhbəri ilə koordinasiya tələb edir.

ADR-004 — Multi-Agent Koordinasiya Modeli
Kontekst: “Düşünən sistem” çoxlu agent funksiyası tələb edir.
Problem: Agentlər necə koordinasiya edir?
Alternativlər: (A) peer-to-peer — elastik, idarəolunmaz mürəkkəblik; (B) mərkəzi orkestrator + mesaj müqavilələri.
Seçim (təklif): B. “Əvvəl sadə həll” prinsipi; P2P sonrakı mərhələyə saxlanılır.
Risk: orkestrator tək nasazlıq nöqtəsi → redundansiya tələb edir.

ADR-005 — Vahid Cihaz Abstraksiya Modeli
Kontekst: “Bütün dəstəklənən cihazların idarəsi”; protokollar fərqlidir.
Problem: Fərqli protokollu cihazlar vahid şəkildə necə idarə olunur?
Alternativlər: (A) hər protokol üçün ayrı idarəetmə — sürətli, miqyaslanmır; (B) capability-based vahid model + protokol adapterləri.
Seçim (təklif): B. Cihaz “nədir” deyil, “nə edə bilir” əsasında modelləşir; yeni cihazlar adapterlə əlavə olunur. Q-T5 təxirə salındığı üçün konkret protokollar (Matter/Zigbee/WiFi) hələ açıq qalır — model protokoldan asılı olmayan şəkildə yazılır.
Risk: adapter qatının gecikməsi; hər protokolun capability xəritəsi fərqli.
Status: Hardware + Networking ilə birgə.

Ümumi qeyd: Bütün 5 ADR “Təklif” statusundadır. Təhlükəsizlik rəhbəri (BRD-004 Hüseyn) ADR-002/003-ü nəzərdən keçirdikdən sonra “Təsdiqlənib” statusuna keçiriləcək.

2. SABAH (27 NOYABR) ÜÇÜN TEXNİKİ PLAN
2.1. Dalğa 1 çıxışlarının qəbul meyarları
Komanda	Çıxış	Qəbul meyarları (CTO)
Documentation (Mulan)	D1 skeleti + ADR-lərin yerləşdirilməsi	10 bölmə başlığı mövcud; hər bölmədə “məsul komanda” etiketi; ADR-001…005 alt-bölmə kimi; interfeys müqaviləsi şablonu əlavə; Markdown + PDF ixracı işləyir
AI Research (Emilya)	3 konseptual təklif (avtonom icra, yaddaş, empatiya)	Hər biri 1-2 səhifə; alternativlər + seçim + risk; ADR-002/003-ə birbaşa xammal; implementasiya detalı yoxdur
Hardware/Networking (Yasir)	Cihaz modeli + şəbəkə arxitekturası	Capability-based model; protokoldan asılı olmayan; Hardware↔Networking interfeys müqaviləsi; ADR-001 ilə uyğunluq; diaqram
Qəbul qaydası: hər çıxış CTO tərəfindən yoxlanılır; “qəbul / şərtlə qəbul / rədd” statusu verilir. Security rəhbəri ADR-002/003-ə ayrıca rəy verir (D3 çərçivəsində).

2.2. Dalğa 2 (Backend + Frontend) üçün minimum texniki brifinq
Ümumi kontekst: Dalğa 2 komandaları ADR-001, ADR-004 və ADR-005-ə əsaslanır. Onların çıxışı D1-in “texniki arxitektura” bölməsinə servis/UI səviyyəsində xammal verir.

Backend komandasına:

Servis arxitekturası: ADR-001-ə uyğun edge/cloud bölgüsü; ADR-004-ə uyğun mərkəzi orkestrator.

API/interface planı: ən azı 3 əsas interfeys — cihaz telemetriyası (Hardware↔Backend), kontekst sorğusu (Backend↔AI Research), istifadəçi API (Backend↔Frontend).

Data axını: ADR-003-ə uyğun fərdi kontekst izolyasiyası; silinmə protokolu.

Format: 1-2 səhifə + diaqram.

Frontend komandasına:

İstifadəçi təcrübəsi planı: əsas ekranlar (ev statusu, fərdi kontekst, avtonom icra təsdiqi).

İdarəetmə paneli: istifadəçi nəzarəti (yaddaş, icazələr) — ADR-003 ilə uyğun.

C sinfi təsdiq axını: istifadəçiyə necə təqdim olunur (ADR-002).

Format: 1-2 səhifə + wireframe eskizi (aşağı dəqiqlik).

Asılılıq: Dalğa 2 komandaları Dalğa 1-in interfeys müqavilələrini gözləyir — xüsusilə Hardware↔Backend və Backend↔AI Research. Brifinq “hazır olmalı minimum” səviyyədədir; tam brifinq Dalğa 1 çıxışları qəbul edildikdən sonra verilir.

3. GÜNÜN YEKUNU
Tamamlanan: ADR-001…005 ilkin mətn (5 səhifəlik icmal), Dalğa 1 brifinqi ötürüldü, Dalğa 1 qəbul meyarları və Dalğa 2 minimum brifinqi hazır.

Gözləyən: Təhlükəsizlik rəhbərinin ADR-002/003 rəyi; Dalğa 1 komandalarının çıxışları (sabah).

Risk: Q-T5 (protokollar) açıq qaldığı üçün ADR-005 ilkin versiyada ümumi qalır — bu, qəbul edilmiş məhdudiyyətdir, gizlədilmir.

Hörmətlə,
Əlyağa
CTO — SI-HOME
