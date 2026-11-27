# TSK-009 CAVABI: Faiq (BRD-003), PM
1. Qəbul və CTO interfeysi

Şəxsiyyət (BRD-003) və aktivləşdirmə şərtləri qəbul edildi. CTO Əlyağa (BRD-002) ilə paralel işləyirik: nə və necə CTO-dur (ADR-001..005, Q-T1/Q-T2), nə vaxt və hansı ardıcıllıqla mənəm. Fikir ayrılığında hər tərəf bir dəfə yazılı mövqe bildirir, birgə rəy olmasa məsələ USR-001-ə gedir. Texniki məzmuna toxunmuram.

Faktlar və fərziyyələr:

#	Qeyd	Növ
1	Mesaj 27.11 00:55-də gəlib, yəni 27.11 artıq başlayıb. "Sabah" = 27.11 gündüzü kimi qəbul edirəm.	Fərziyyə
2	Documentation skeleti CTO brifinqinə görə 26.11-də hazır olmalı idi, komandalar aktiv olmadığı üçün 27.11-ə sürüşüb.	Fakt, ilk gecikmə
3	Q-009 (5 yeni rolun təsdiqi) olmadan Dalğa 1 başlaya bilməz.	Fakt
4	Paketdə BRD-004 (Hüseyn) və TMP-MKT-001 (Fəridə) rollarının məzmunu yoxdur. Onların tapşırıqları aşağıda fərziyyədir.	Boşluq
5	Hüquqi danışman aktiv iştirakçı deyil. AI Research yaddaş çıxışının hüquqi koordinasiyası bloklanıb.	Fakt
6	D1-in 10 bölməsinin siyahısı paketdə yoxdur. Mulan onu Təsis Sənədindən və ya CTO-dan almalıdır.	Boşluq
7	Təsis Sənədinin 6-cı bölməsi yarımçıqdır (# s ilə bitir).	Qeyd
2. Master İcra Planı
Tarix	Dalğa	Əsas iş	Qapı
27.11 (Cüm)	D1 + D2 başlanğıcı	USR-001 Q-009 təsdiqi (son vaxt 10:00), D1 icrası, CTO ADR qısa versiyaları, D2 (Back+Front) start 15:00-dan sonra	IL-1..IL-5 (bax §3)
28.11 (Şən)	D2 davamı + D3	Sec+QA qapısı (ADR-002/003 nəzərdən keçirmə, D2 çıxışlarının testi). D1 paketi yığılır.	Security veto, QA təsdiqi
29.11 (Baz)	İnteqrasiya	D1 paketi + D2 nəticələri birləşir, düzəlişlər. 12:00 scope-cut qərar nöqtəsi.	QA yenidən yoxlama
30.11 (B.e.)	Təhvil	12:00 freeze, yekun yoxlama, USR-001-ə təhvil (saat fərziyyədir, USR-001 təsdiqləməlidir)	Yekun qapı

Critical Path: Q-009 → komandaların aktivləşməsi → ADR-001 (edge/cloud) → IL-3 kilidi → D2 → Sec+QA qapısı (28.11) → inteqrasiya (29.11) → freeze (30.11).

Float praktik olaraq sıfırdır. D2 eyni gün D1 ilə paralel başlayır, D3 isə D2 bitməmiş başlayır.

3. Sabahkı (27.11) atomar bölgü
ID	Sahib	Tapşırıq	Çıxış	Son vaxt	Asılılıq
P-01	AGT-000	Dalğa 1 brifinqini (CTO Q-T1/Q-T2) komandalara ötürmək	Çatdırılma təsdiqi	10:30	Q-009
P-02	Mulan (TM-DOC-001)	D1 skeleti: 10 bölmə başlığı + "məsul komanda" etiketi	Markdown skelet	12:00	P-01, bölmə siyahısı
P-03	Mulan	ADR-001..005 alt-bölmə yuvaları (kontekst, problem, alternativlər, seçim, risk)	Yuvalar	12:00	P-02
P-04	Mulan	İnterfeys müqavilələri şablonu (əlavə) + Markdown→PDF/mermaid build yoxlaması	Şablon, test build	14:00	P-02
P-05	Emilya (TM-AI-001)	Avtonom icra modeli, risk sinifləri A/B/C, insan təsdiqi qaydası (1–2 səh.)	Layihə mətni	14:00	—
P-06	Emilya	P-05-i Təhlükəsizlik rəhbəri ilə koordinasiya, sonra yekunlaşdırma	Final (ADR-002 xammalı)	17:00 (IL-4)	Security aktivliyi
P-07	Emilya	Fərdi yaddaş/kontekst arxitekturası: izolyasiya, silinmə protokolu (1–2 səh.)	Layihə (ADR-003 xammalı)	16:00	Hüquqi baxış yoxdur, "hüquqi baxış gözləyir" etiketi ilə
P-08	Emilya	Empatiya simulyasiyası: davranış məntiqi yanaşması (1–2 səh.)	Layihə	18:00	—
P-09	Yasir (TM-HWNET-001)	Capability-based cihaz modeli, protokoldan asılı olmayan (Q-T5 açıq qalır)	1–2 səh. + diaqram	13:00 (IL-2)	—
P-10	Yasir	Lokal şəbəkə: gecikmə hədəfi təklifi, offline davranış, edge/cloud sərhədi	Layihə, ADR-001 gəlincə final	16:00	ADR-001
P-11	CTO (BRD-002)	ADR-001..005 qısa versiyası, ilk növbədə ADR-001	ADR paketi	ADR-001 14:00, qalanı 18:00	—
P-12	Hüseyn (BRD-004)	Fərziyyə: Təhlükəsizlik rolu isə ADR-002/003-ü nəzərdən keçirməyə hazırlıq, 28.11 qapı meyarlarının siyahısı	Meyar siyahısı	18:00	Rolun təsdiqi
P-13	Fəridə (TMP-MKT-001)	Fərziyyə: təhvil paketi üçün satış/təqdimat girişi (30.11-dən sonra müqavilələr başlayır)	Qısa plan	18:00	Rolun təsdiqi

İnterfeys kilidləri (27.11):

Kilid	Vaxt	Məzmun	Tərəflər
IL-1	12:00	D1 bölmə strukturu, bundan sonra başlıqlar dəyişmir	Mulan, bütün komandalar
IL-2	13:00	Hardware↔Networking: cihaz-kəşf və protokol adapter sərhədi	Yasir
IL-3	15:00	ADR-001 edge/cloud sərhədi. Bundan sonra D2 başlayır.	CTO, Yasir, Backend
IL-4	17:00	AI Research↔Security: avtonom icra sərhədləri	Emilya, Təhlükəsizlik
IL-5	18:00	Backend↔Frontend müqaviləsi (məzmun CTO-dan)	CTO, D2

Orta yoxlama 14:00, gün sonu hesabatı 22:00. Bloklar CTO-ya (texniki) və Security/QA-ya (qapı) yönləndirilir.

4. USR-001-ə brifinq

İlk 3 prioritet:

Q-009 təsdiqi (5 rol + reyestr) 27.11 10:00-a qədər. Bu olmadan Dalğa 1 başlamır.
ADR-001 (edge/cloud) 27.11 14:00-a qədər. D2 bunun kilidindən asılıdır.
Təhlükəsizlik rəhbəri və QA lideri 28.11 09:00-a qədər aktiv olmalıdır. Qapılar müstəqildir, onsuz keçmək olmaz.

Kritik risk (eskalasiya):

Fakt: Dalğa 1 hələ aktiv deyil, ADR-lər şablon mərhələsindədir. Critical Path-də float sıfırdır.
Risk: Q-009 və ya ADR-001 gecikərsə D2 gecikir. Sec+QA qapısı (28.11) üçün baxılacaq iş yetişmir və 30.11 təhvili pozulur.
Təklif: 29.11 12:00-da scope-cut qərarı: ADR-001..003 prioritet, ADR-004/005 minimal həcmdə. Security/QA qapıları ixtisar olunmur.
Sizdən lazım olanlar
Q-009 təsdiqi nə vaxt gözlənilir?
BRD-004 və TMP-MKT-001 rollarının şəxsiyət.md məzmunu nədir? P-12 və P-13 ona görə düzəldiləcək.
30.11 təhvil saatı (12:00 freeze, 18:00 təhvil) sizin üçün uyğundurmu?
