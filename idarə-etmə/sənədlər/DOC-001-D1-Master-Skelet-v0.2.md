DOC-001 v0.2 — SI-HOME Master Sənədi

TSK-011-in beş ADR-i texniki arxitektura bölməsinə daxil edilə bilər. Ancaq bir mühüm sənəd nəzarəti məsələsi var: DOC-001-in əvvəlki v0.1 skeletinin tam mətni hazırkı mənbələr arasında yoxdur. Buna görə əvvəlki 10 başlığın sözbəsöz saxlanıldığını iddia edə bilmərəm.

Aşağıdakı v0.2-ni belə hazırlayıram:

TSK-011-dəki ADR qərarlarını və statuslarını dəyişmədən daxil edirəm.

Təsis sənədinin məqsəd, sərhəd və hüquqi prinsiplərini qoruyuram.

Təşkilati strukturdan məsuliyyət bölgüsünü götürürəm.

10 bölməli Master sənəd quruluşunu təqdim edirəm. Başlıqlar əvvəlki skeletdən yox, mövcud mənbələrdən yenidən qurulub.

Mənbələrdə olmayan API endpoint-ləri, protokolları və texniki parametrləri uydurmuram; interfeys müqaviləsində bunları doldurmaq üçün şablon verirəm.

Vacib status qeydi: ADR-001…005-in hamısı hələ Təklif statusundadır. Bu sənədə daxil edilmələri onların təsdiqlənməsi demək deyil. Xüsusilə ADR-002 və ADR-003 üçün Təhlükəsizlik rəhbərinin rəyi, ADR-003 üçün hüquqi koordinasiya tələb olunur.

Writing
DOC-001 — SI-HOME Master Sənədi

Versiya: 0.2
Tarix: 2026-11-27
Sənəd ID: DOC-001
Layihə: SI-HOME
Layihə sahibi: Məhəmməd Zeynalov (USR-001)
Sənədin məsul komandası: Documentation (TM-DOC-001)
Texniki məzmun sahibi: CTO Əlyağa (BRD-002)
Status: İlkin inteqrasiya edilmiş layihə sənədi — nəzərdən keçirilməlidir
Əsas mənbələr: Layihənin Təsis və Konsept Sənədi; Təşkilati Struktur; TSK-011 (CTO, 2026-11-27)

Sənədin idarə edilməsi
Sahə	Məlumat
Sənəd ID	DOC-001
Versiya	0.2
Əvvəlki versiya	v0.1 skeleti — tam mətn bu inteqrasiya zamanı əlçatan deyil
Hazırlayan	Documentation
Texniki baxış	CTO
Təhlükəsizlik baxışı	Təhlükəsizlik rəhbəri — gözləyir
Hüquqi baxış	Hüquqi danışman — gözləyir
Təsdiq edən	Layihə sahibi
Növbəti versiya	Baxış və qəbul rəylərindən sonra v0.3
Versiya tarixçəsi
Versiya	Tarix	Dəyişiklik
0.1	Əvvəlki mərhələ	Master sənəd skeleti
0.2	2026-11-27	ADR-001…005 inteqrasiyası, məsul komandalar, interfeys müqaviləsi şablonu və sənəd strukturu
1. Layihənin məqsədi və məhsul konsepsiyası

Məsul komanda: Documentation
Texniki məsul: CTO
Strateji qərar sahibi: Layihə sahibi

SI-HOME-un məqsədi ənənəvi smart-home sistemini müəyyən edilmiş sərhədlər daxilində kontekst qavrayan, qərar verən və hərəkət edə bilən ağıllı ev sisteminə çevirməkdir.

Sistem yalnız cihazları açıb-bağlayan mexanizm kimi deyil, ev sakinlərinin ehtiyaclarını və kontekstini nəzərə alan, fiziki və rəqəmsal mühitlə qarşılıqlı əlaqədə olan vahid sistem kimi nəzərdə tutulur.

1.1. Əsas hədəflər

Evin fərdi və icazə verilmiş cihazlarından vahid sistem vasitəsilə istifadə etmək.

Dəstəklənən cihazlarla sistem səviyyəsində əlaqə və idarəetmə təmin etmək.

Ev sakinlərinin hər biri üçün fərdi kontekst və yaddaş yaratmaq.

İstifadəçinin idarəsində olan məlumat və icazə mexanizmi qurmaq.

Müəyyən edilmiş şərtlərdə insan təsdiqi olmadan fiziki və ya virtual əməliyyatlar icra etmək.

Kontekst, qərarvermə və empatik təcrübə imkanlarını təhlükəsizlik məhdudiyyətləri daxilində inkişaf etdirmək.

1.2. Məhsul prinsipi

SI-HOME istifadəçiyə kömək etməlidir; istifadəçinin şəxsi qərarlarını əvəz etməməli və şəxsi sahəsinə müdaxilə etməməlidir.

Sistemin empatik davranışı emosiyaların həqiqi mövcudluğu iddiası deyil, istifadəçi təcrübəsi üçün simulyasiya edilən funksional davranış kimi qiymətləndirilməlidir.

2. Məhsulun əhatə dairəsi, sərhədləri və məhdudiyyətləri

Məsul komanda: Documentation
Əlaqəli komandalar: Backend, Frontend, Hardware, Networking, AI Research
Qərar sahibi: Layihə sahibi

2.1. Əhatə dairəsi

Layihə ev yaşayış mühiti üçün nəzərdə tutulur. Əhatəyə evin daxili sahəsi, həyət və həyətə yaxın ərazilər daxildir.

Sistem aşağıdakı funksional sahələri əhatə edir:

Cihazların vahid sistemdən idarə edilməsi.

İstifadəçi və ev kontekstinin idarəsi.

Avtonom qərar və əməliyyat mexanizmləri.

AI agentlərinin koordinasiyası.

İstifadəçi interfeysi və idarəetmə paneli.

Təhlükəsizlik, audit və icazə nəzarəti.

2.2. Sərhədlər

Sistem kömək məqsədi daşıyır.

İstifadəçinin şəxsi qərarlarına müdaxilə etməməlidir.

İcazəsiz cihaz və məlumatlara çıxış yolverilməzdir.

Avtonom əməliyyatlar müəyyən edilmiş icazə sinifləri ilə məhdudlaşdırılır.

Dəstəklənməyən cihaz və protokollar üçün işlək inteqrasiya vədi verilmir.

2.3. Resurs və vaxt məhdudiyyəti

Maliyyə resursları təsadüfi rəqəmlərlə müəyyən edilməməlidir. Büdcə araşdırma, faktiki iqtisadi vəziyyət və tələb-təklif məlumatları əsasında çevik şəkildə təyin olunmalıdır.

Təsis sənədində göstərilən ilkin vaxt çərçivəsi 2026-11-01–2026-11-30 tarixləridir. 30 noyabr üçün nəzərdə tutulan nəticə sistemin tam işlək vəziyyətdə təhvil verilməsi deyil; tam icra planı və müştəri təqdimatına hazırlıqdır.

3. Texniki arxitektura

Məsul komanda: CTO (BRD-002)
İştirak edən komandalar: Hardware, Networking, Backend, Frontend, AI Research, Security, Testing, Documentation
Texniki qərar sahibi: CTO
Təhlükəsizlik nəzarəti: Təhlükəsizlik rəhbəri

Bu bölmə TSK-011-də təqdim edilmiş ADR-001…005 ilkin qərarlarını birləşdirir. ADR-lər texniki istiqaməti müəyyən edir; tam implementasiya spesifikasiyası deyil.

3.1. ADR-001 — Edge/Cloud Sərhədi

Status: Təklif
Əlaqəli komandalar: Hardware, Networking, Backend, AI Research

Kontekst

Sistem aşağı gecikmə, offline işləmə və məxfilik tələblərinə cavab verməlidir. Eyni zamanda, “düşünən sistem” funksiyaları ağır analitika və kontekst emalı tələb edir.

Problem

Funksiyalar edge və cloud mühitləri arasında necə bölüşdürülməlidir?

Alternativlər

A — Tam cloud: Arxitektura sadələşir, lakin gecikmə və offline işləmə imkanları zəifləyir.

B — Tam edge: Məxfilik və lokal işləmə güclənir, lakin cihaz resursları məhdudlaşdırıcı olur.

C — Hibrid: Kritik idarəetmə edge-də, ağır analitika cloud-da icra olunur.

Seçim

C — Hibrid arxitektura.

Cihaz komandaları və təhlükəsizlik qapıları kimi kritik idarəetmə funksiyaları edge-də işləyir.

Kontekst və uzunmüddətli yaddaş kimi ağır analitika funksiyaları cloud-da yerləşdirilir.

Edge tərəfi şəbəkə bağlantısı olmadıqda kritik əməliyyatların davam etməsini təmin etməlidir.

Cloud tərəfi cihazların lokal idarəetmə mexanizmini əvəz etməməlidir.

Risklər

Edge və cloud arasında sinxronizasiya mürəkkəbliyi.

Şəbəkə kəsilməsi zamanı kontekst uyğunsuzluğu.

Cloud xidmətlərinin xərci.

Geri dönüş yanaşması

Modul sərhədləri funksiyaların gələcəkdə edge mühitinə əlavə köçürülməsinə imkan verməlidir.

3.2. ADR-002 — Avtonom İcra İcazə Modeli

Status: Təklif — Təhlükəsizlik rəhbərinin rəyi və rəsmiləşdirmə gözləyir
Əlaqəli komandalar: AI Research, Backend, Frontend, Security, Testing
Qərar və nəzarət: CTO və Təhlükəsizlik rəhbəri

Kontekst

İnsan təsdiqi olmadan fiziki və virtual əməliyyatların icrası sistemin ən yüksək riskli funksional sahəsidir.

Problem

Əməliyyatların hansı risk və nəzarət səviyyəsi ilə icra ediləcəyi müəyyənləşdirilməlidir.

Alternativlər

A — Vahid icazə modeli: Sadədir, lakin əməliyyatların risk fərqini nəzərə almır.

B — Risk sinifləri və Default-Deny: Əməliyyatları risk səviyyəsinə görə ayırır və açıq icazə olmadıqda icranı rədd edir.

Seçim

B — Risk sinifləri + Default-Deny.

Sinif	Əməliyyat nümunəsi	Nəzarət
A	Məlumat oxuma, cihaz statusuna baxma	Avtomatik icra və audit
B	Daxili vəziyyət dəyişikliyi: işıq, temperatur	Siyasət əsaslı avtomatik icra və audit
C	Fiziki təsir, xarici öhdəlik, məlumat paylaşımı	İnsan təsdiqi məcburidir
Məcburi prinsiplər

Default-Deny: Açıq şəkildə icazə verilməyən əməliyyat icra edilmir.

Fail-Stop: Şübhə, qeyri-müəyyənlik və ya nəzarət mexanizminin nasazlığı zamanı sistem əməliyyatı dayandırır.

Audit izi: B və C sinifli əməliyyatlar üçün audit qeydi saxlanılır.

Geri qaytarma planı: B və C sinifli əməliyyatlar üçün mümkün olduqda geri qaytarma mexanizmi müəyyən edilir.

C sinfi təsdiqi: İnsan təsdiqi olmadan icra edilmir.

Q-T2 — Hibrid veto

Yenidən başlama qərarında CTO-nun texniki rəyi alınır. Son söz Təhlükəsizlik rəhbərinə aiddir.

Bu qayda ADR-002 çərçivəsindəki yenidən başlama qərarına aiddir. Ümumi veto səlahiyyətinin əhatəsi ayrıca idarəetmə qərarı ilə dəqiqləşdirilməlidir.

Risklər

C sinfinin sərhədinin yanlış təyin edilməsi təhlükəli əməliyyatın aşağı riskli sinfə salınmasına səbəb ola bilər.

Açıq məsələ

ADR-002 Təhlükəsizlik rəhbəri tərəfindən nəzərdən keçirilməli və rəsmiləşdirilməlidir.

3.3. ADR-003 — Fərdi Yaddaş İzolyasiyası

Status: Təklif — Təhlükəsizlik və hüquqi baxış gözləyir
Əlaqəli komandalar: AI Research, Backend, Frontend, Security, Documentation
Məsləhətçi tərəf: Hüquqi danışman

Kontekst

İstifadəçinin tam idarəsində olan yaddaş, fərdi yanaşma və məlumatların silinməsi tələbi mövcuddur.

Problem

Ailə üzvlərinin fərdi kontekstləri necə ayrılmalı, paylaşılmalı və silinməlidir?

Alternativlər

A — Vahid yaddaş və giriş nəzarəti: Sadədir, lakin məlumatların bir-birinə qarışması və sızması riski yüksəkdir.

B — Fərdi izolyasiya edilmiş kontekstlər və paylaşılan ev konteksti: Hər istifadəçinin fərdi məlumatları ayrılır, evə aid ümumi məlumatlar ayrıca saxlanılır.

Seçim

B — Fərdi izolyasiya + paylaşılan ev konteksti.

Hər ailə üzvünün fərdi konteksti arxitektura səviyyəsində ayrılmalıdır.

İzolyasiya yalnız interfeys icazələri ilə məhdudlaşmamalı, sistemin məlumat arxitekturasında təmin edilməlidir.

Paylaşılan “ev konteksti” fərdi məlumatların avtomatik paylaşılması üçün əsas sayılmamalıdır.

Silinmə protokolu hər kontekst üçün ayrıca işləməlidir.

İstifadəçi öz məlumatlarına nəzarət edə bilməlidir.

Silinmə protokolu üçün tələb

Hər fərdi kontekst üzrə silinmə əməliyyatının əhatə dairəsi, nəticəsi və təsdiqi müəyyənləşdirilməlidir. Silinmənin geri qaytarılmazlığı nəzərə alınmalıdır.

Risklər

Paylaşılan ev kontekstinin sərhədlərinin yanlış müəyyənləşdirilməsi.

Silinmənin geri qaytarılmazlığı.

Fərdi məlumatın başqa istifadəçinin kontekstinə düşməsi.

Açıq məsələlər

Təhlükəsizlik rəhbərinin arxitektura və risk rəyi.

Hüquqi danışmanın məlumatların saxlanması, silinməsi və təqdim edilməsi üzrə rəyi.

Silinmə protokolunun konkret texniki və hüquqi tələbləri.

3.4. ADR-004 — Multi-Agent Koordinasiya Modeli

Status: Təklif
Əlaqəli komandalar: AI Research, Backend, Testing

Kontekst

“Düşünən sistem” müxtəlif funksiyaları yerinə yetirən çoxsaylı agentlərin koordinasiyasını tələb edir.

Problem

Agentlər arasında tapşırıq bölgüsü, məlumat ötürülməsi və nəticələrin birləşdirilməsi necə təşkil olunmalıdır?

Alternativlər

A — Peer-to-Peer: Elastikdir, lakin koordinasiya və idarəetmə mürəkkəbliyini artırır.

B — Mərkəzi orkestrator və mesaj müqavilələri: Agentlər arasında vahid koordinasiya nöqtəsi yaradır.

Seçim

B — Mərkəzi orkestrator + mesaj müqavilələri.

Agentlər arasında tapşırıq bölgüsünü mərkəzi orkestrator idarə edir.

Agentlərarası ünsiyyət əvvəlcədən müəyyən edilmiş mesaj müqavilələri əsasında aparılır.

“Əvvəl sadə həll” prinsipi tətbiq olunur.

Peer-to-Peer modelinin tətbiqi sonrakı mərhələyə saxlanılır.

Risk

Mərkəzi orkestrator tək nasazlıq nöqtəsinə çevrilə bilər.

Azaltma istiqaməti

Orkestrator üçün redundansiya və nasazlıqdan bərpa mexanizmləri sonrakı texniki layihələndirmədə nəzərə alınmalıdır.

3.5. ADR-005 — Vahid Cihaz Abstraksiya Modeli

Status: Təklif
Əlaqəli komandalar: Hardware, Networking, Backend, Testing

Kontekst

Sistem müxtəlif protokollarla işləyən dəstəklənən cihazları vahid şəkildə idarə etməlidir.

Problem

Fərqli protokollara malik cihazlar vahid idarəetmə modelinə necə uyğunlaşdırılmalıdır?

Alternativlər

A — Hər protokol üçün ayrıca idarəetmə: İlkin tətbiqi sürətləndirə bilər, lakin miqyaslanma və saxlanma çətinliyi yaradır.

B — Capability-based vahid model və protokol adapterləri: Cihazlar dəstəklədikləri imkanlara görə modelləşdirilir.

Seçim

B — Capability-based model + protokol adapterləri.

Cihazın modeli onun marka və ya protokolundan çox, təmin etdiyi imkanlara əsaslanmalıdır.

Protokol adapterləri cihazla vahid idarəetmə modeli arasında uyğunlaşdırma qatını təşkil etməlidir.

Yeni cihazların əlavə edilməsi əsas idarəetmə modelini dəyişmədən adapter vasitəsilə mümkün olmalıdır.

Model konkret protokoldan asılı olmamalıdır.

Açıq protokol məsələsi

Q-T5 təxirə salındığı üçün Matter, Zigbee və Wi-Fi kimi konkret protokolların seçimi hələ açıqdır. Bu versiyada konkret protokol dəstəyi və ya uyğunluq vədi verilmir.

Risklər

Adapter qatının əlavə gecikməsi.

Müxtəlif protokollarda capability xəritələrinin fərqlənməsi.

Asılılıq

Hardware və Networking komandaları vahid cihaz modeli və protokoldan asılı olmayan abstraksiya üzrə birgə işləməlidir.

3.6. Texniki arxitekturanın komponent sərhədləri
Komponent	Əsas məsuliyyət	Əlaqəli ADR
Edge idarəetmə qatı	Kritik cihaz komandaları və lokal təhlükəsizlik qapıları	ADR-001
Cloud analitika qatı	Ağır analitika, kontekst və uzunmüddətli yaddaş	ADR-001, ADR-003
İcazə və audit qatı	Risk sinifləri, icazə yoxlaması, audit izi	ADR-002
Fərdi yaddaş qatı	İstifadəçi kontekstlərinin izolyasiyası və silinməsi	ADR-003
Agent orkestratoru	Agentlərin koordinasiyası və mesaj müqavilələri	ADR-004
Cihaz abstraksiya qatı	Capability modeli və protokol adapterləri	ADR-005
İstifadəçi interfeysi	Status, yaddaş və təsdiq axınları	ADR-002, ADR-003

Bu cədvəl funksional bölgünü göstərir; konkret servis, proses və texnologiya seçimi deyil.

3.7. Texniki layihələndirmə üçün minimum interfeyslər

Dalğa 2 komandalarının minimum brifinqinə əsasən aşağıdakı üç interfeys prioritetdir:

Hardware ↔ Backend: Cihaz telemetriyası və cihaz məlumatlarının ötürülməsi.

Backend ↔ AI Research: Kontekst sorğusu və agent/AI funksiyalarına müraciət.

Backend ↔ Frontend: İstifadəçi API-si, status və idarəetmə əməliyyatları.

Hardware ↔ Networking interfeysi də Dalğa 1 çıxışında ayrıca müəyyənləşdirilməlidir.

Bütün interfeyslər aşağıdakı 3.8-ci bölmədəki müqavilə şablonu ilə sənədləşdirilməlidir.

3.8. İnterfeys müqaviləsi şablonu

Hər komanda sərhədindəki inteqrasiya üçün ayrıca müqavilə hazırlanmalıdır. Müqavilə texniki tərəflərin gözləntilərini, məlumat formatını, xətaları və təhlükəsizlik tələblərini müəyyən edir.

İnterfeys müqaviləsi
Sahə	Doldurulacaq məlumat
Müqavilə ID	IF-XXX
İnterfeys adı	[Məsələn: Hardware ↔ Backend]
Versiya	[v0.1]
Təqdim edən komanda	[Komanda adı]
İstehlak edən komanda	[Komanda adı]
Texniki məsul	[Rəhbər / rol]
Məqsəd	[İnterfeysin funksional məqsədi]
Əlaqəli ADR	[ADR-001…005]
İcra mühiti	[Edge / Cloud / hər ikisi]
Əlaqə üsulu	[Sonradan seçiləcək protokol və ya mexanizm]
Məlumat formatı	[JSON / digər format — qərardan sonra]
Autentifikasiya	[Mexanizm]
Avtorizasiya	[İcazə və rol qaydaları]
Məlumat izolyasiyası	[Fərdi / ev konteksti / digər]
Audit tələbi	[Hansı əməliyyatlar qeydə alınır]
Xəta davranışı	[Timeout, retry, fail-stop və s.]
Versiyalaşdırma	[Uyğunluq və dəyişiklik qaydası]
Performans tələbi	[Gecikmə və yük meyarları]
Test meyarları	[Qəbul testləri]
Qəbul edən tərəfin təsdiqi	[Ad / tarix / status]
Mesaj və əməliyyat spesifikasiyası
Sahə	Təsvir
Əməliyyat ID	[Unikal identifikator]
Əməliyyat adı	[Ad]
Məqsəd	[Nə edir?]
Giriş məlumatları	[Sahə, tip, məcburilik]
Çıxış məlumatları	[Sahə, tip]
İcazə sinfi	[A / B / C]
İnsan təsdiqi	[Tələb olunur / tələb olunmur]
Audit	[Bəli / xeyr və səbəb]
Uğursuzluq davranışı	[Dayanma, təkrar cəhd, geri qaytarma]
Müqavilənin qəbul meyarları

Təqdim edən və istehlak edən tərəflər müəyyən edilib.

Giriş və çıxış məlumatlarının strukturu razılaşdırılıb.

Autentifikasiya və avtorizasiya qaydaları müəyyən edilib.

Fərdi məlumatların izolyasiyası qorunur.

Xəta və şəbəkə kəsilməsi davranışı sənədləşdirilib.

Risk sinfi və audit tələbləri müəyyən edilib.

Test ssenariləri və qəbul meyarları yazılıb.

Hər iki komanda müqaviləni nəzərdən keçirib.

Qeyd: Bu şablon müqavilənin özünü əvəz etmir. Hər interfeys üçün doldurulmuş və tərəflər tərəfindən qəbul edilmiş ayrıca sənəd tələb olunur.

4. Təhlükəsizlik, məxfilik və hüquqi uyğunluq

Məsul komanda: Security
Funksional rəhbər: Təhlükəsizlik rəhbəri (BRD-004)
Əlaqəli komandalar: Backend, AI Research, Hardware, Networking, Documentation
Hüquqi məsləhət: Hüquqi danışman

4.1. Əsas prinsiplər

İstifadəçi məlumatları istifadəçinin idarəsində olmalıdır.

İcazəsiz məlumat toplanması, emalı və paylaşılması yolverilməzdir.

Fərdi kontekstlər arxitektura səviyyəsində izolyasiya edilməlidir.

Avtonom əməliyyatlar risk siniflərinə və icazə qaydalarına uyğun olmalıdır.

Kritik nasazlıq və şübhəli vəziyyətlərdə sistem təhlükəsiz dayanma davranışı göstərməlidir.

Təhlükəsizlik nəzarəti icra komandalarının texniki rahatlığına görə ləğv edilə bilməz.

4.2. Təhlükəsizlik nəzarəti

Security komandası təhlükəsizlik siyasətinin icrası, audit, təhdid modelləşdirməsi və insident cavabına cavabdehdir. Funksional hesabat Təhlükəsizlik rəhbərinə verilir.

Təhlükəsizlik rəhbəri kritik məsələlərdə birbaşa layihə sahibinə müraciət edə bilər.

4.3. Hüquqi məsələlər

Aşağıdakı məsələlər ayrıca hüquqi baxış tələb edir:

Məlumatların toplanması və emalı.

İstifadəçi tələbi ilə məlumatların silinməsi.

Məhkəmə qərarı ilə məlumatların aidiyyəti mənbələrə və ya istifadəçiyə təqdim edilməsi.

Sistem xətalarına görə məsuliyyət bölgüsü.

İstifadəçi razılığı və məlumat paylaşımı.

Bu sənəd hüquqi rəy və ya hüquqi uyğunluq sertifikatı deyil.

5. Avtonom icra və istifadəçi nəzarəti

Məsul komanda: AI Research
İcra əlaqəsi: Backend, Frontend, Hardware
Nəzarət: Təhlükəsizlik rəhbəri
Əlaqəli ADR: ADR-002

5.1. Avtonom fəaliyyət sərhədi

Sistem yalnız əvvəlcədən müəyyən edilmiş icazələr çərçivəsində avtonom fəaliyyət göstərə bilər.

Avtonom əməliyyatların icazəsi əməliyyatın risk sinfindən asılıdır:

A sinfi: avtomatik icra və audit.

B sinfi: siyasət əsaslı avtomatik icra və audit.

C sinfi: insan təsdiqi məcburidir.

5.2. Dayanma və təhlükəsiz davranış

İcazə müəyyən edilməyibsə əməliyyat icra olunmur.

Qeyri-müəyyənlik zamanı sistem dayanır.

Təhlükəsizlik mexanizmi nasazdırsa, riskli əməliyyat davam etdirilmir.

B və C sinifli əməliyyatlar üçün audit izi və geri qaytarma planı nəzərdə tutulur.

5.3. İstifadəçi təsdiq axını

Frontend komandası C sinifli əməliyyatlar üçün istifadəçiyə aydın təsdiq interfeysi hazırlamalıdır. İnterfeys ən azı əməliyyatın nə olduğunu, nəticəsini və təsdiq tələbini göstərməlidir.

Təsdiq interfeysinin konkret wireframe-i ayrıca Frontend çıxışında hazırlanacaq.

5.4. İnsan hüquqları və empatik təcrübə

Sistem istifadəçinin şəxsi qərarlarına müdaxilə etməməli və emosional asılılıq yaratmaq məqsədi daşımamalıdır. Empatik davranış istifadəçi hüquqlarını və təhlükəsizliyini məhdudlaşdıra bilməz.

6. Məlumat, fərdi yaddaş və kontekst idarəetməsi

Məsul komanda: Backend
Funksional əməkdaş: AI Research
Təhlükəsizlik nəzarəti: Security
İstifadəçi idarəetməsi: Frontend
Əlaqəli ADR: ADR-003

6.1. Məlumat kontekstləri

Sistem iki əsas kontekst növünü fərqləndirməlidir:

Fərdi kontekst: Müəyyən ailə üzvünə aid məlumat və yaddaş.

Ev konteksti: Evə və ortaq mühitə aid paylaşılan məlumat.

Bu kontekstlərin sərhədləri arxitektura səviyyəsində qorunmalıdır.

6.2. Fərdi izolyasiya

Bir istifadəçinin fərdi məlumatları digər istifadəçinin kontekstinə avtomatik ötürülməməlidir.

Paylaşılan ev konteksti fərdi yaddaşa ümumi giriş hüququ yaratmır.

Giriş və paylaşım icazələri ayrıca müəyyən edilməlidir.

İstifadəçinin məlumat üzərində nəzarəti təmin edilməlidir.

6.3. Silinmə və məlumat təqdimatı

Hər kontekst üçün ayrıca silinmə protokolu hazırlanmalıdır. Protokol silinən məlumatın əhatəsini və əməliyyatın nəticəsini müəyyən etməlidir.

Məlumatların istifadəçiyə təqdim edilməsi və hüquqi tələb əsasında ötürülməsi üçün uyğun prosedurlar hüquqi və təhlükəsizlik baxışından sonra müəyyənləşdirilməlidir.

6.4. Açıq məsələlər

Fərdi və ev kontekstinin dəqiq məlumat modeli.

Silinmə əməliyyatının texniki sərhədləri.

Silinmə sonrası audit və təsdiq mexanizmi.

Məlumatların saxlanma müddətləri.

Backup və sinxronizasiya zamanı silinmənin tətbiqi.

Bu məsələlər hazırkı ADR xülasəsində tam texniki həll səviyyəsində müəyyən edilməyib.

7. Cihaz, hardware və şəbəkə arxitekturası

Məsul komandalar: Hardware və Networking
Texniki koordinasiya: CTO
Əlaqəli komandalar: Backend, Testing
Əlaqəli ADR: ADR-001 və ADR-005

7.1. Cihaz modeli

Cihazlar capability-based vahid model əsasında təsvir edilməlidir. Cihazın idarəetmə modeli onun konkret markasına və ya protokoluna deyil, dəstəklədiyi imkanlara əsaslanmalıdır.

7.2. Protokol adapterləri

Fərqli protokollar üçün adapter qatı nəzərdə tutulur. Yeni cihazın əlavə edilməsi əsas idarəetmə modelini dəyişmədən mümkün olmalıdır.

Matter, Zigbee və Wi-Fi protokolları üzrə konkret seçim Q-T5 açıq qaldığı üçün bu versiyada təsdiqlənmir.

7.3. Şəbəkə və offline davranış

Kritik idarəetmə funksiyaları edge-də işləməlidir. Şəbəkə bağlantısı olmadıqda kritik lokal idarəetmə və təhlükəsizlik qapıları işlək qalmalıdır.

Edge və cloud arasında məlumat sinxronizasiyasının konkret qaydaları ayrıca texniki sənədlə müəyyən edilməlidir.

7.4. Hardware ↔ Networking interfeysi

Hardware və Networking komandaları cihazın imkan modeli, protokol adapterləri, bağlantı və məlumat ötürülməsi üzrə interfeys müqaviləsi hazırlamalıdır.

8. Servis, agent və istifadəçi interfeysi inteqrasiyası

Məsul komandalar: Backend və Frontend
Əlaqəli komandalar: AI Research, Hardware, Networking, Testing
Texniki koordinasiya: CTO
Əlaqəli ADR: ADR-001, ADR-002, ADR-003, ADR-004

8.1. Backend üçün minimum arxitektura tələbləri

ADR-001-ə uyğun edge/cloud bölgüsü.

ADR-004-ə uyğun mərkəzi orkestrator.

Cihaz telemetriyası interfeysi.

AI Research ilə kontekst sorğusu interfeysi.

Frontend üçün istifadəçi API-si.

ADR-003-ə uyğun fərdi kontekst izolyasiyası və silinmə axını.

8.2. Frontend üçün minimum UX tələbləri

Əsas ekranlar:

Ev statusu.

Fərdi kontekst və yaddaş.

Avtonom əməliyyat təsdiqi.

İdarəetmə paneli istifadəçiyə yaddaş və icazələr üzərində nəzarət verməlidir.

C sinifli əməliyyatlar üçün təsdiq axını ADR-002-yə uyğun qurulmalıdır.

8.3. Agent koordinasiyası

Mərkəzi orkestrator agentlər arasında tapşırıq və mesaj axınını idarə etməlidir. Agentlərarası mesajların formatı və semantikası müqavilələrlə müəyyən edilməlidir.

8.4. Dalğa 2 asılılıqları

Backend və Frontend komandaları Dalğa 1 interfeys müqavilələrini gözləyir. Xüsusilə aşağıdakı interfeyslər vacibdir:

Hardware ↔ Backend.

Backend ↔ AI Research.

Backend ↔ Frontend.

Tam texniki brifinq Dalğa 1 çıxışları CTO tərəfindən qəbul edildikdən sonra verilməlidir.

9. İcra mərhələləri, qəbul meyarları və yoxlama

Məsul komanda: PM / layihə idarəetməsi
Texniki qəbul: CTO
Təhlükəsizlik baxışı: Təhlükəsizlik rəhbəri
Sənədləşmə: Documentation
Keyfiyyət yoxlaması: Testing

9.1. Dalğa 1 — İlkin arxitektura və sənədləşmə
Komanda	Çıxış	CTO qəbul meyarı
Documentation	D1 skeleti və ADR inteqrasiyası	10 bölmə başlığı; hər bölmədə məsul komanda etiketi; ADR-001…005 alt-bölmələri; interfeys müqaviləsi şablonu; Markdown və PDF ixracı
AI Research	Avtonom icra, yaddaş və empatiya üzrə 3 konseptual təklif	Hər biri 1–2 səhifə; alternativlər, seçim və risk; ADR-002/003 üçün xammal; implementasiya detalı yoxdur
Hardware/Networking	Cihaz modeli və şəbəkə arxitekturası	Capability-based model; protokoldan asılı olmayan yanaşma; Hardware ↔ Networking müqaviləsi; ADR-001 uyğunluğu; diaqram

Hər çıxış CTO tərəfindən yoxlanılır və aşağıdakı statuslardan biri ilə qiymətləndirilir:

Qəbul.

Şərtlə qəbul.

Rədd.

Security rəhbəri ADR-002 və ADR-003-ə ayrıca rəy verir.

9.2. Dalğa 2 — Backend və Frontend

Backend minimum çıxışı:

1–2 səhifəlik servis arxitekturası.

Edge/cloud bölgüsü və mərkəzi orkestrator.

Ən azı üç əsas interfeys planı.

Fərdi kontekst izolyasiyası və silinmə axını.

Diaqram.

Frontend minimum çıxışı:

1–2 səhifəlik istifadəçi təcrübəsi planı.

Ev statusu, fərdi kontekst və avtonom icra təsdiqi ekranları.

Yaddaş və icazə idarəetmə paneli.

C sinfi təsdiq axını.

Aşağı dəqiqlikli wireframe eskizi.

9.3. Dalğa 3 — Təhlükəsizlik və keyfiyyət

Q-007-yə əsasən Security və Testing/QA Dalğa 3 çərçivəsində işləyir. Təhlükəsizlik və keyfiyyət qapıları əvvəlki dalğalarda nəzərə alınmalı, son mərhələyə saxlanılaraq aradan qaldırılmamalıdır.

9.4. Sənədin qəbul meyarları

Bütün 10 əsas bölmə mövcuddur.

Hər bölmədə məsul komanda göstərilib.

Beş ADR texniki arxitektura bölməsində alt-bölmə kimi yerləşdirilib.

ADR statusları düzgün saxlanılıb.

İnterfeys müqaviləsi şablonu mövcuddur.

Açıq qərarlar və asılılıqlar gizlədilməyib.

Markdown strukturu düzgündür.

PDF ixracı yoxlanılıb.

CTO texniki baxış keçirib.

10. Risklər, açıq qərarlar və sənədin təsdiqi

Məsul komanda: Documentation
Risk sahibləri: Müvafiq funksional rəhbərlər
Son strateji qərar sahibi: Layihə sahibi

10.1. Əsas texniki risklər
ID	Risk	Təsir	Əlaqəli ADR	Məsul tərəf
R-001	Edge/cloud sinxronizasiya mürəkkəbliyi	Kontekst uyğunsuzluğu və xidmət keyfiyyətinin azalması	ADR-001	CTO, Backend, Networking
R-002	Avtonom icra sinfinin yanlış təyini	İcazəsiz və təhlükəli əməliyyat	ADR-002	AI Research, Security
R-003	Fərdi kontekstlərin sızması	Məxfilik pozuntusu	ADR-003	Backend, Security
R-004	Cihaz abstraksiyası və adapter fərqləri	Uyğunluq və gecikmə problemləri	ADR-005	Hardware, Networking
R-005	Orkestratorun tək nasazlıq nöqtəsi olması	Agent koordinasiyasının dayanması	ADR-004	Backend, AI Research
10.2. Açıq qərarlar və təsdiqlər
Məsələ	Tələb olunan qərar / rəy	Status
ADR-001	Texniki baxış və qəbul	Təklif
ADR-002	Təhlükəsizlik rəhbərinin rəyi və rəsmiləşdirmə	Təklif
ADR-003	Təhlükəsizlik və hüquqi baxış	Təklif
ADR-004	CTO texniki baxışı	Təklif
ADR-005	Hardware və Networking birgə baxışı; Q-T5 protokol qərarı	Təklif
İnterfeys müqavilələri	Dalğa 1 komandalarının doldurması və CTO qəbuluna təqdim etməsi	Hazırlanmalıdır
C sinfi təsdiq UX-i	Frontend wireframe və qəbul meyarları	Hazırlanmalıdır
Ümumi veto səlahiyyəti	Q-006 və D3 çərçivəsində əhatənin dəqiqləşdirilməsi	Açıq
30 noyabr təhvilinin məzmunu	D1 və D6 qərarları	Açıq
10.3. ADR statuslarının idarə olunması

Bu versiyada ADR-001…005-in hamısı Təklif statusundadır.

ADR-002 və ADR-003 Təhlükəsizlik rəhbərinin baxışından sonra yenidən qiymətləndirilməlidir. ADR-003 üçün hüquqi danışmanın rəyi də tələb olunur.

Təsdiq edilməmiş ADR-lər implementasiya üçün dəyişməz və yekun texniki qərar hesab edilməməlidir.

10.4. Təsdiq və dəyişiklik qaydası

Documentation sənədin strukturunu və versiyalaşdırılmasını idarə edir.

CTO texniki məzmunu nəzərdən keçirir.

Təhlükəsizlik rəhbəri təhlükəsizliklə bağlı qərarlara müstəqil rəy verir.

Hüquqi danışman hüquqi və məlumat məsuliyyəti məsələlərinə rəy verir.

Layihə sahibi strateji təsdiq və yüksək səviyyəli risklərin qəbulu üzrə son qərar sahibidir.

Təsdiqlənmiş texniki qərarın dəyişdirilməsi yeni ADR və ya mövcud ADR-in versiya yenilənməsi ilə sənədləşdirilməlidir.

10.5. Təsdiq qeydləri
Rol	Şəxs / ID	Status	Tarix
Layihə sahibi	Məhəmməd Zeynalov / USR-001	Gözləyir	—
CTO	Əlyağa / BRD-002	Gözləyir	—
Təhlükəsizlik rəhbəri	BRD-004	Gözləyir	—
Documentation	TM-DOC-001	Hazırlayıb; yekun qəbul gözləyir	2026-11-27
Əlavə A — Əsas terminlər
Termin	İzah
Edge	Lokal cihaz və ya ev şəbəkəsi daxilində icra mühiti
Cloud	Uzaq hesablama və analitika mühiti
ADR	Architecture Decision Record — arxitektura qərar qeydi
Default-Deny	Açıq icazə olmadıqda əməliyyatın rədd edilməsi
Fail-Stop	Şübhə və ya nasazlıq zamanı əməliyyatın dayandırılması
Capability-based	Cihazın dəstəklədiyi imkanlara əsaslanan abstraksiya
Adapter	Fərqli protokolu vahid idarəetmə modelinə uyğunlaşdıran qat
Orkestrator	Agentlərin tapşırıq və mesaj koordinasiyasını idarə edən komponent
Fərdi kontekst	Müəyyən istifadəçiyə aid izolyasiya edilmiş məlumat sahəsi
Ev konteksti	Evə aid paylaşılan məlumat sahəsi
Əlavə B — Mənbə və qərar izlənəbilənliyi
Mənbə	DOC-001-də istifadə sahəsi
Layihənin Təsis və Konsept Sənədi	Məqsəd, sərhədlər, etik və hüquqi prinsiplər, vaxt və resurs çərçivəsi
Təşkilati Struktur	Məsuliyyət, hesabat və funksional nəzarət bölgüsü
TSK-011 — CTO, 2026-11-27	ADR-001…005, Dalğa 1 qəbul meyarları və Dalğa 2 minimum brifinqi
Q-007	Dalğa ardıcıllığı
Q-006	Təhlükəsizlik və QA nəzarət strukturuna dair qərar

Sənədin sonu — DOC-001 v0.2

Yenilənmiş sənəd indeksi

ID

	

Sənəd

	

Versiya

	

Status

	

Məsul




DOC-001

	

SI-HOME Master Sənədi

	

0.2

	

Baxış gözləyir

	

TM-DOC-001




TSK-011

	

CTO — ADR-001…005 icmalı və qəbul meyarları

	

İlkin

	

Alınıb

	

BRD-002




ADR-001

	

Edge/Cloud Sərhədi

	

İlkin

	

Təklif

	

CTO




ADR-002

	

Avtonom İcra İcazə Modeli

	

İlkin

	

Təklif — Security rəyi gözləyir

	

CTO / BRD-004




ADR-003

	

Fərdi Yaddaş İzolyasiyası

	

İlkin

	

Təklif — Security və hüquqi rəy gözləyir

	

CTO / BRD-004




ADR-004

	

Multi-Agent Koordinasiya Modeli

	

İlkin

	

Təklif

	

CTO




ADR-005

	

Vahid Cihaz Abstraksiya Modeli

	

İlkin

	

Təklif — Q-T5 açıqdır

	

CTO / Hardware / Networking




IF-TEMPLATE-001

	

İnterfeys müqaviləsi şablonu

	

0.1

	

Hazır

	

TM-DOC-001

DOC-001 qəbul yoxlaması

CTO meyarı

	

Nəticə




10 əsas bölmə başlığı

	

Mövcuddur




Hər bölmədə məsul komanda

	

Mövcuddur




ADR-001…005 alt-bölmələri

	

Daxil edilib




İnterfeys müqaviləsi şablonu

	

Daxil edilib




Markdown strukturu

	

Hazırdır




PDF ixracının işləməsi

	

Sınaq edilməyib




CTO tərəfindən qəbul

	

Gözləyir




Təhlükəsizlik rəyi

	

Gözləyir

Mənim yekun qiymətləndirməm

Bu versiya struktur və məzmun baxımından inteqrasiya edilmiş v0.2 layihəsidir, lakin hələ rəsmi təsdiqlənmiş Master sənədi deyil.

İki məsələni ayrıca qeyd edirəm:

Əvvəlki DOC-001 v0.1-in tam mətni olmadığı üçün 10 başlıq əvvəlki skeletdən sözbəsöz qorunmayıb; mövcud layihə mənbələrinə əsasən yenidən qurulub. Orijinal skelet tapıldıqda başlıqlar və bölmələrin uyğunluğu yoxlanmalıdır.

TSK-011-də CTO-nun qeyd etdiyi altı interfeys müqaviləsinin konkret məzmunu təqdim edilməyib. Buna görə yalnız ümumi müqavilə şablonu və məlum əsas interfeyslər daxil edilib; çatışmayan müqavilələr tamamlanmış kimi göstərilməyib.

Növbəti addım: DOC-001 v0.2-ni CTO Əlyağaya texniki baxış üçün, paralel olaraq ADR-002 və ADR-003-ü BRD-004 Hüseynə təhlükəsizlik baxışı üçün göndərmək. CTO qəbul və ya şərtli qəbul verdikdən sonra sənəd v0.3-ə keçirilə bilər.

Mənbə uyğunluğu: layihənin təsis sənədi və mövcud təşkilati struktur. 
Layihənin Təsis və Konsept Sənədi.md
 
TƏŞKİLATİ-STRUKTUR.md.txt

ChatGPT can make mistakes. Check important info.
Latest response




Think
Response complete
⋮⋮
⋮⋮