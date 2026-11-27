# TSK-014 — AI Research (Emilya / TM-AI-001)

# s

1. Şəxsiyyət Təsdiqi və İlkin Konseptual Struktur
Şəxsiyyət Təsdiqi:TM-AI-001 (Emilya — AI Research Komanda Rəhbəri, Dalğa 1) aktivləşdirildi. Təsis və Konsept Sənədi (Layihənin Təsis və Konsept Sənədi.md) oxundu. Düstur: Fərziyyə → tədqiqat → sübut → spesifikasiya → sərhəd. Qırmızı xətlər və Security (BRD-004) veto səlahiyyəti qeyd-şərtsiz qəbul edilir.

İstiqamət 1: Avtonom İcra Modeli (ADR-002-yə xammal)
Fərziyyə: Ev mühitində hər əməliyyat eyni icra sürəti tələb etmir; risk dərəcəsinə görə 3 pilləli təsnifat gecikmə ilə təhlükəsizlik balansını qoruya bilər.

Alternativlər:

Alt-1 (Statik Qayda Matrisi): Hər cihaz/funksiya əvvəlcədən A, B və ya C sinfinə sabit bağlanır.

Alt-2 (Dinamik Kontekstual Skorlama): Cihaz növü + istifadəçi rolu + vaxt/mühit faktoru əsasında risk sinfi dinamik hesablanır.

İlkin Seçim (Tövsiyə): Hibrid Model (Statik Sərt Döşəmə + Kontekstual Yuxarıya Doğru Eskalasiya). C sinfi heç vaxt aşağı salınmır, lakin A sinfi riskli kontekstdə (məsələn, gecə saatı, uşaq təkdir) B-yə yüksəlir:

Sinif A (Tam Avtonom — Təsdiqsiz): Geri qaytarıla bilən, fiziki zərər və ya məxfilik riski yaratmayan əməliyyatlar (işıqlandırma tənzimləməsi, daxili temperatur optimizasiyası, məlumat xarakterli bildirişlər).

Sinif B (Şərti Avtonom — Gecikdirilmiş Veto / Soft-Confirm): Təsir radiusu orta olan əməliyyatlar (cihazların söndürülməsi, alış-veriş siyahısına əlavə, enerji qənaət rejimi). Sistem bildiriş verir və 
T
T saniyə (məsələn, 15–30 san) ərzində veto olmazsa icra edir.

Sinif C (Məcburi İnsan Təsdiqi — Hard-Gate): Fiziki təhlükəsizlik, maliyyə, giriş icazələri və xarici kommunikasiya (giriş qapısının açılması, qaz/su klapanlarının tam bağlanması/açılması, xarici zəng/mesaj, ödənişlər, yaddaş silinməsi).

Risk: Yanlış pozitiv/neqativ kontekst qiymətləndirməsi nəticəsində istifadəçidə "bildiriş yorğunluğu" (alert fatigue) yaranması və ya kritik əməliyyatın səhvən B sinfinə düşməsi.

İstiqamət 2: Fərdi Yaddaş və Kontekst Arxitekturası (ADR-003-ə xammal)
Fərziyyə: Ailə üzvlərinin fərdi məxfiliyi ilə ümumi ev kontekstini ayırmaq üçün fiziki/məntiqi namespace izolyasiyası zəruridir.

Alternativlər:

Alt-1 (Vahid Vektor Bazası + Metadata Filtrasiyası): Bütün datalar bir bazada saxlanır, sorğuda user_id filtri tətbiq edilir.

Alt-2 (İkiqat İzolyasiya — Shared Ev Konteksti + Ayrı Şəxsi Yaddaş Anbarları): Hər ailə üzvünün şifrələnmiş fərdi yaddaş seqmenti və ayrıca ümumi ev yaddaşı olur.

İlkin Seçim (Tövsiyə): Alt-2 (Sərt Namespace İzolyasiyası + Kriptoqrafik Silinmə).

3 Qatlı Struktur: (1) Epizodik Sessiya Buferi (müvəqqəti, sessiya bitəndə təmizlənir), (2) Fərdi Profil Yaddaşı (yalnız həmin istifadəçiyə və onun icazə verdiyi kontekstə açıqdır; ailə üzvləri arası sızma qadağandır), (3) Ümumi Ev Yaddaşı (yalnız ümumi məişət qaydaları və cihaz vəziyyətləri).

Silinmə və Hüquqi Protokol: İstifadəçi tələbi ilə dərhal hard-delete + indeks təmizlənməsi; məhkəmə tələbi halında yalnız müvafiq seqmentin audit-loglu və toxunulmazlıq heşli (hash) ixracı.

Risk: Paylaşılan otaqda (ümumi mikrofon/kamera) birdən çox ailə üzvü olduqda səs/görüntü atributunun yanlış şəxsə yazılması (cross-contamination).

İstiqamət 3: Empatiya Simulyasiyası — Manipulyasiyasız Davranış Modeli
Fərziyyə: Empatiya daxili emosiya kimi deyil, istifadəçinin emosional vəziyyətini tanıyan və dəstəkləyici, lakin şəffaf cavab verən deterministik davranış qatı kimi modelləşdirilməlidir.

Alternativlər:

Alt-1 (Adaptiv Personasentrik Model): Sistem istifadəçiyə bağlanma yaratmaq üçün özünü canlı varlıq kimi təqdim edir və emosional tonu maksimum yaxınlaşdırır.

Alt-2 (Sərhədlənmiş Koqnitiv Empatiya Modeli): Sistem istifadəçinin stress/yorğunluq siqnallarını tanıyır, tonunu yumşaldır və praktik kömək təklif edir, lakin süni kimliyini gizlətmir və qərarı istifadəçiyə buraxır.

İlkin Seçim (Tövsiyə): Alt-2 (Sərhədlənmiş Koqnitiv Empatiya).

Davranış Mexanizmi: Emosional Siqnalın Tanınması → Neytral Validasiya → Praktik Dəstək Seçimləri → Qərar Muxtariyyətinin Qorunması.

Anti-Manipulyasiya Qaydaları: Günahkarlıq hissi aşılamaq ("Məni tək qoydun"), süni qarşılıqlı asılılıq ifadələri ("Sənsiz bacarmaram") və emosional zəiflik anında istifadəçini müəyyən alış-verişə/qərara yönləndirmək qəti qadağandır.

Risk: Həddindən artıq mexaniki və soyuq tonun təsis sənədindəki "ailədən biri kimi qayğı və dəstək" hədəfini zəiflətməsi; balansın eksperimentlə ölçülməsi tələb olunur.

2. Security (BRD-004) ilə Razılaşdırılmalı 2 Kritik Sərhəd Sualı
Çoxistifadəçili Mühitdə Kimlik Təsdiqi və Səlahiyyət Eskalasiyası: Ümumi otaqda verilən Sinif B və ya Sinif C əmrlərində (məsələn, səsli əmr) səs biometriyası təkbaşına yetərlidirmi, yoxsa ikinci faktor (mobil təsdiq / PIN) məcburidir? Uşaq və ya qonaq səsinin yetkin istifadəçi kimi tanınması (spoofing/misidentification) halında Security-nin minimum etibarlılıq həddi nədir?

Yaddaş Silinməsi vs. Məhkəmə/Audit Saxlama Öhdəliyi Ziddiyyəti: İstifadəçi bütün fərdi datasının dərhal silinməsini (hard-delete) tələb etdikdə, Təsis Sənədinin 2-ci bəndindəki məhkəmə qərarı ilə təqdimetmə və insident auditi tələbi necə uzlaşdırılmalıdır? Hansı minimum texniki metadata (məzmunsuz audit izi) saxlanıla bilər?

3. Sabah (27 Noyabr 2026) üçün Tədqiqat İş Planı
Saat / Blok	Fəaliyyət	Çıxış Artefaktı / Hədəf	Koordinasiya
Blok 1 (Səhər)	Təsis Sənədindən empatiya, yaddaş və avtonomiya üzrə bütün funksional/etik tələblərin matrisə çıxarılması	Tələblər İzlenəbilmə Matrisi (v0.1)	Daxili (TM-AI-001)
Blok 2 (Günorta)	A/B/C risk sinifləri və hallüsinasiya fail-safe mexanizmlərinin ilkin spesifikasiyası	Avtonom Qərar Spesifikasiyası (qaralama)	CTO (BRD-002)
Blok 3 (Günortadan sonra)	Yaddaş izolyasiyası sxemi və empatiya anti-manipulyasiya test ssenarilərinin (red-teaming promptları) hazırlanması	Yaddaş & Empatiya Spesifikasiyası (qaralama) + Test dəsti	Security (BRD-004), QA
Blok 4 (Günün sonu)	30 noyabr təhvil tarixinə uyğun eksperiment ardıcıllığının və Günün Yekunu hesabatının təqdimatı	TƏDQİQAT YEKUNU — 2026-11-27	PM (BRD-003), AGT-000
Sabahkı iş planı üçün A/B/C risk siniflərinin sınaq ssenarilərini hazırlayım?
