# SI-HOME | TM-DOC-001 — MULAN
Aktivləşmə qəbul edildi
Dalğa 1
Documentation
Şəxsiyyət təsdiqi

İştirakçı ID: TM-DOC-001

Ad: Mulan

Vəzifə: Documentation Komanda Rəhbəri

Hesabat xətti: Gündəlik — PM (BRD-003); texniki sənədləşmə — CTO (BRD-002).

Son strateji eskalasiya: Layihə sahibi (USR-001).

Aktivləşmə tarixi: 27.11.2026

Təhvil tarixi: 30.11.2026

İş prinsipi: Təsdiqlənməmiş texniki məlumat sənəddə fakt kimi göstərilməyəcək. CTO-nun qərarları onun adından qəbul edilməyəcək.

30 noyabr üçün əsas nəticə işlək məhsulun təhvili deyil, təsdiqlənmiş tələblərə əsaslanan Tam İcra Planı və Müştəri Təqdimatına hazırlıqdır. Bu fərq sənədlərin bütün bölmələrində qorunacaq.

1. D1 Master Skelet — v0.1
Struktur hazır
CTO təsdiqi gözləyir
Sənəd adı: D1-MASTER-PLAN.md
Sənəd ID: DOC-001
Versiya: 0.1
Status: İlkin struktur — təsdiqlənməyib
Son təhvil: 30.11.2026

1.1. On əsas bölmə
Aşağıdakı struktur həm texniki icra planını, həm də müştəri təqdimatını dəstəkləyəcək.

№

Bölmə

Məsul komanda

01

İcra xülasəsi və məhsul dəyəri

Documentation + PM

02

Məqsəd, problem və əhatə dairəsi

Documentation + AI Research

03

Funksional və qeyri-funksional tələblər

AI Research + Frontend + Backend

04

Texniki sistem arxitekturası

CTO

05

Sistem komponentləri və interfeyslər

Backend + Frontend + Hardware/Networking

06

AI, yaddaş və avtonom qərarvermə

AI Research + Backend

07

Təhlükəsizlik, məxfilik və etik məhdudiyyətlər

Security + Documentation

08

Tam icra planı, mərhələlər və resurslar

PM + bütün icra komandaları

09

Test, keyfiyyət və qəbul meyarları

Testing/QA + CTO

10

İstismara hazırlıq və müştəri təqdimatı

Documentation + PM + Bazar Araşdırması

1.2. Bölmələrin daxili strukturu
01. İcra xülasəsi

Məhsulun qısa təsviri

Hədəf istifadəçilər

Əsas problemlər və həll

Məhsulun fərqləndirici xüsusiyyətləri

Müştəriyə təqdim edilən dəyər

02. Məqsəd və əhatə dairəsi

Layihənin vizyonu

Ev və həyət mühiti

Daxil olan funksiyalar

Əhatə xaricində qalan funksiyalar

Məhdudiyyətlər və fərziyyələr

03. Tələblər

Funksional tələblər (FR)

Qeyri-funksional tələblər (NFR)

İstifadəçi ssenariləri

Cihaz uyğunluğu

Fərdi istifadəçi profilləri və səlahiyyətləri

Qəbul meyarları

04. Texniki sistem arxitekturası — CTO üçün

5 səhifəlik rezerv
Bu bölmənin texniki məzmunu CTO tərəfindən hazırlanacaq və təsdiqlənəcək. Documentation yalnız strukturlaşdırma və redaktə məsuliyyətini daşıyır.

Alt-bölmə

Mövzu

4.1

Ümumi sistem arxitekturası

4.2

ADR-001

4.3

ADR-002

4.4

ADR-003

4.5

ADR-004

4.6

ADR-005

4.7

Arxitektura riskləri və texniki məhdudiyyətlər

ADR-lərin konkret adları və qərar məzmunları CTO-nun orijinal hesabatından götürüləcək. Hazırda onları özbaşına adlandırmıram.

05. Komponentlər və interfeyslər

Hardware komponentləri

Backend xidmətləri

Frontend interfeysləri

Networking infrastrukturu

Komponentlərarası məlumat axını

Altı interfeys müqaviləsi

API və protokol asılılıqları

06. AI və yaddaş sistemi

Vahid AI sistemi

Fərdi istifadəçi yaddaşı

Kontekst və məlumat emalı

Qərarvermə mexanizmi

Avtonom icra səviyyələri

İnsan təsdiqi tələb edən əməliyyatlar

Xəta və qeyri-müəyyənlik idarəetməsi

07. Təhlükəsizlik və etik məhdudiyyətlər

İdentifikasiya və giriş nəzarəti

İcazələrin idarə edilməsi

Data izolyasiyası

Məlumatların saxlanması və silinməsi

Təhdid modeli

Təhlükəsizlik riskləri

İnsan nəzarəti və məsuliyyət

08. İcra planı

İş paketləri (WBS)

Mərhələlər və ardıcıllıq

Komanda məsuliyyətləri

Resurs ehtiyacları

Büdcə modeli

Vaxt qrafiki

Asılılıqlar və risklər

09. Test və keyfiyyət

Funksional testlər

İnteqrasiya testləri

Təhlükəsizlik testləri

AI davranış testləri

Hardware uyğunluq testləri

Performans və dayanıqlılıq

Release qəbul meyarları

10. İstismara hazırlıq və müştəri təqdimatı

Quraşdırılma və konfiqurasiya

İstifadəçi təlimatı

Texniki dəstək modeli

Məhsul paketləri

Müştəriyə təqdimat ssenarisi

Təsdiqlənmiş imkanlar və məhdudiyyətlər

Satışa hazırlıq və kommersiya şərtləri

Qeyd: Bölmə 10-da qiymət, satış və performans vədləri araşdırma və layihə sahibinin təsdiqi olmadan doldurulmayacaq.

1.3. Mermaid arxitektura skeleti
Bu diaqram konseptual sənədləşmə xəritəsidir, CTO tərəfindən təsdiqlənmiş texniki arxitektura deyil.

Ailə üzvləri
İstifadəçi interfeysləri
Vahid AI sistemi
Fərdi yaddaş
İcazə və qərar nəzarəti
Backend və inteqrasiya
Hardware və IoT cihazları
Şəbəkə infrastrukturu
Security
Testing / QA
1.4. Əlavə A — İnterfeys müqaviləsi şablonu
CTO-nun qeyd etdiyi altı müqavilənin hər biri üçün ayrıca nüsxə yaradılacaq.

Sahə

Tələb olunan məlumat

ID

IC-001 – IC-006

Ad

İnterfeysin adı

Tərəflər

Mənbə və qəbul edən komponent

Məqsəd

İnterfeysin funksiyası

Giriş

Input formatı və parametrlər

Çıxış

Output formatı

Protokol

API, MQTT və s. — təsdiqləndikdə

Autentifikasiya

İdentifikasiya və icazə

Xəta halları

Error codes və davranış

Təhlükəsizlik

Məlumat və giriş məhdudiyyətləri

Versiya

Müqavilənin versiyası

Təsdiq

CTO və aidiyyəti komanda

Vacib: Altı müqavilənin mövcud olması CTO hesabatında qeyd edilib. Lakin onların dəqiq adları və məzmunu əldə edilmədən IC-001–006 üçün texniki tərəflər təyin edilməyəcək.

2. İlkin sənəd indeksi və versiyalama standartı
2.1. Sənəd indeksi
ID

Sənəd

Versiya

Status

SRC-001

Layihənin Təsis və Konsept Sənədi

1.0*

Əsas mənbə

GOV-001

Təşkilati Struktur

1.0*

İdarəetmə mənbəyi

GOV-002

İdarəetmə Qaydaları

1.0*

İdarəetmə mənbəyi

DOC-001

D1 Master Plan

0.1

Hazırlanır

DOC-002

Sənədləşmə Standartı

0.1

Hazırlanır

DOC-003

Sənəd İndeksi

0.1

Hazırlanır

DOC-004

Qərar və Dəyişiklik Jurnalı

0.1

Hazırlanır

DOC-005

İnterfeys Müqavilələri

0.1

Şablon

DOC-006

Müştəri Təqdimatı

0.1

Planlaşdırılır

* 1.0 burada təsdiqlənmiş versiya nömrəsi deyil; mənbə sənədlərin real versiya metadata-sı yoxlanılmalıdır. Bu səbəbdən indeksdə ilkin işçi göstərici kimi saxlanılır.

2.2. Versiyalama qaydası
Versiya

İstifadə

0.1

İlkin layihə

0.2–0.9

Təsdiqdən əvvəlki düzəlişlər

1.0

İlk rəsmi təsdiq

1.1

Kiçik dəyişiklik

1.2

Əlavə və genişləndirmə

2.0

Struktur və ya məzmun baxımından əsaslı dəyişiklik

Hər sənədin başlığında:

Sənəd ID-si

Versiya

Status

Müəllif/məsul

Yaradılma və yenilənmə tarixi

Təsdiq edən

Mənbə sənədlər

Dəyişiklik jurnalının formatı:

Tarix | Versiya | Dəyişiklik | Səbəb | Müəllif | Təsdiq edən

Təsdiqlənməmiş sənəd DRAFT, təsdiqlənmiş sənəd APPROVED, köhnəlmiş sənəd SUPERSEDED statusu alacaq.

3. Sabah — 27 noyabr iş planı
Günün məqsədi: D1 sənədinin boş strukturdan məzmunla doldurula bilən, texniki komandalarla əlaqələndirilmiş layihə sənədinə çevrilməsi.

Vaxt

İş

Nəticə

09:00–09:30

Mənbə sənədlərinin yoxlanması

Mənbə reyestri

09:30–10:30

CTO ilə texniki məlumatların uzlaşdırılması

ADR və interfeys xəritəsi

10:30–12:00

D1 Master Skeletin hazırlanması

DOC-001 v0.2

12:00–13:00

Altı interfeys müqaviləsinin şablonlaşdırılması

DOC-005 v0.1

14:00–15:00

AI Research və Hardware/Networking komandaları ilə koordinasiya

Bölmə 05–06 üçün məlumat

15:00–16:00

Tələblər, risklər və izləniləbilənlik

İlkin Requirements Matrix

16:00–17:00

CTO və PM koordinasiyası, sənəd yoxlaması

Düzəliş siyahısı və təsdiq sorğuları

17:00

Günün yekun hesabatı

Sessiya Sonu Hesabatı

Saatlar təklif olunan iş bölgüsüdür, PM tərəfindən təsdiqlənmiş qrafik deyil.

3.1. Sabahkı əsas asılılıqlar
Asılılıq

Məsul

Status

ADR-001–005-in konkret məzmunu

CTO Əlyağa

Gözləyir

6 interfeys müqaviləsinin orijinal məlumatları

CTO Əlyağa

Gözləyir

D1 təhvil formatının təsdiqi

Layihə sahibi

Gözləyir

Müştəriyə veriləcək vədlərin sərhədi

Layihə sahibi

Gözləyir

PM-in aktivləşdirilməsi

Layihə sahibi / AGT-000

Gözləyir

PM-in aktivləşdirilməsi ilə bağlı mövcud vəziyyət sənədində hələ tamamlanmamış şəxsiyyət sənədi göstərilir. Buna görə PM aktivləşənədək gündəlik koordinasiya AGT-000 vasitəsilə aparılmalıdır. 
LAYİHƏNİN-CARİ-VƏZİYYƏTİ.md

4. Aşkarladığım kritik sənəd riski
P0 — Mənbə çatışmazlığı
CTO-nun TSK-005 hesabatının mövcudluğu layihənin cari vəziyyətində təsdiqlənir. Lakin həmin hesabatın tam mətni mənə təqdim edilmiş sənədlər arasında görünmür.

Mənə məlum olanlar:

5 ADR istiqaməti mövcuddur.

6 interfeys müqaviləsi müəyyənləşdirilib.

S1–S3 sənəd uyğunsuzluqları aşkarlanıb.

D1–D6 qərar sorğuları hazırlanıb.

Texniki risklər R1–R5 kimi qeydə alınıb. 
LAYİHƏNİN-CARİ-VƏZİYYƏTİ.md
 
LAYİHƏNİN-CARİ-VƏZİYYƏTİ.md

Təklifim: AGT-000 vasitəsilə TSK-005-texniki-veziyyet-hesabati.md sənədinin tam mətnini mənə ötürmək.

Bu sənəd olmadan ADR-lərin və interfeyslərin məzmununu doldurmaq düzgün olmaz.

5. Mərkəzi Agentə ilk rəsmi hesabat
SI-HOME | TM-DOC-001 | TSK-013

Şəxsiyyət təsdiqləndi və Documentation Komanda Rəhbəri vəzifəsi qəbul edildi.

Hazır nəticələr:

D1 Master Plan üçün 10 bölməli struktur hazırlandı.

CTO üçün 5 səhifəlik texniki arxitektura sahəsi ayrıldı.

ADR-001–005 üçün alt-bölmələr yaradıldı.

Altı interfeys müqaviləsi üçün şablon müəyyən edildi.

İlkin sənəd indeksi və versiyalama standartı hazırlandı.

27 noyabr üçün iş planı quruldu.

Gözləyənlər:

CTO-nun TSK-005 hesabatının tam mətni.

D1 və D6 qərarlarının layihə sahibi tərəfindən təsdiqi.

PM-in aktivləşdirilməsi.

Kritik risk: Texniki arxitektura və interfeys məlumatları ilkin mənbə olmadan doldurularsa, sənədlərdə təsdiqlənməmiş texniki qərarlar yaranacaq.

Növbəti addım: CTO hesabatının alınması və D1 Master Plan v0.2-nin hazırlanması.

Status: İlkin struktur tamamlandı; texniki məzmunun hazırlanması gözləyir.

Mulanın mövqeyi: Mənim işim çoxlu sənəd yaratmaq deyil. SI-HOME-da hansı məlumatın kim tərəfindən, hansı əsasla təsdiqləndiyini və həmin qərarın hansı texniki və icra sənədinə təsir etdiyini izlənilə bilən etməkdir.
