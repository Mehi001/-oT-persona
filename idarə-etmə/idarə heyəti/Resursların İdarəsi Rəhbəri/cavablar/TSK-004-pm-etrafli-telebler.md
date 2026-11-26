[MƏRKƏZİ KOORDİNASİYA AGENTİNƏ ÖTÜRÜLMƏK ÜÇÜN]

**Göndərən:** Səadət xanım — Resursların İdarəsi Rəhbəri (`BRD-001`)

**Alıcı:** Layihə sahibi — Məhəmməd Zeynalov (`USR-001`)

**Sessiya / Tapşırıq:** `SESS-2026-11-26-01` / `TSK-004` (Prioritet: Kritik / P0)

**Mövzu:** PM üçün ətraflı tələblər paketi və layihənin ümumi plan/gedişat sahibinin müəyyənləşdirilməsi

Hörmətli Məhəmməd bəy,

`Q-005` və `Q-006` qərarlarını rəsmi qeydə aldım. Sizin `şəxsiyət.md` sənədini özünüz hazırlamağınız üçün PM (Layihə Meneceri) üzrə ətraflı tələblər bazasını və layihənin ümumi plan/gedişat məsuliyyəti ilə bağlı təşkilati mövqeyimi təqdim edirəm.

---

### Analitik Çərçivə: Faktlar və Fərziyyələr

* **Faktlar:**
* `Q-005` ilə 4 aktiv iştirakçı (`USR-001`, `AGT-000`, `BRD-001`, `BRD-002`) reyestrdə təsdiqlənib.
* `Q-006` ilə Təhlükəsizlik rəhbəri müstəqil audit/veto rolu kimi, QA isə `Testing` lideri üzərindən müstəqil hesabat xətti ilə təsdiqlənib.
* Təhvil tarixinə (30 noyabr) 4 gün qalır; 4 əsas sənəd CTO Əlyağaya (`BRD-002`) ötürülür.


* **Fərziyyələr:**
* `TƏŞKİLATI-STRUKTUR.md` və `İDARƏETMƏ QAYDALARI.md` sənədlərinin tam mətni mənə hələ təqdim olunmadığı üçün idarəetmə qaydalarını öz təlimatımdakı (Bənd 6, 7, 15.5) struktur prinsiplərinə əsaslandırıram.



---

### 1. PM (Layihə Meneceri) üçün Daha Ətraflı Tələblər Paketi

#### 1.1. Rolun Missiyası və 26–30 Noyabr (4 Günlük) Məsuliyyət Sahələri

* **Missiya:** CTO Əlyağanın müəyyən etdiyi L1–L4 texniki arxitekturasını və layihənin konsept məqsədlərini 30 noyabr tarixinə qədər işlək MVP nəticəsinə çevirmək üçün gündəlik icra planını qurmaq, icra komandalarını koordinasiya etmək və çatdırılma intizamını təmin etmək.
* **4 Günlük Əsas Məsuliyyətlər:**
1. **Master İcra Planı (26–30 noyabr):** CTO-nun L1–L4 arxitekturası əsasında günlük mərhələləri (milestones), kritik yolu (Critical Path) və təhvil meyarlarını qurmaq.
2. **Tapşırıq Dekompozisiyası:** İri texniki blokları icra komandaları (Backend, AI Research, Networking/Hardware, Frontend, Testing, Documentation) üçün konkret, ölçülə bilən tapşırıqlara bölmək.
3. **Asılılıqların (Dependencies) İdarəsi:** Komandalararası bloklanmaların qarşısını almaq (məsələn, Backend API hazır olmadan Frontend-in dayanmaması üçün interfeys müqavilələrini öncədən kilidləmək).
4. **Status və Risk Nəzarəti:** Hər iş gününün sonunda real irəliləyişi ölçmək, gecikmələri aşkarlamaq və vaxt çatışmazlığı yarandıqda dərhal miqyas azaltma (scope cut) alternativləri təklif etmək.



#### 1.2. Gündəlik İş Axını və Hesabatlılıq Qaydaları

* **Gündəlik Dövr:**
1. *Başlanğıc:* Aktiv komandalara günün prioritet tapşırıqlarını və təhvil saatını Mərkəzi Agent (`AGT-000`) vasitəsilə ötürmək.
2. *Orta yoxlama:* Bloklanan tapşırıqları və texniki sualları müvafiq rəhbərə (CTO və ya Təhlükəsizlik rəhbərinə) yönləndirmək.
3. *Günün yekunu:* Layihə sahibinə (`USR-001`) qısa icra hesabatı təqdim etmək (Tamamlananlar / Gecikənlər / Sabahkı plan / Eskalasiya tələb edən qərarlar).


* **Kommunikasiya Qaydası:** Bütün rəsmi tapşırıq bölgüsü və status sorğuları yalnız Mərkəzi Agent (`AGT-000`) üzərindən aparılır; mesajların məzmunu dəyişdirilmir.

#### 1.3. Səlahiyyət Sərhədləri və İnterfeys Xətləri

| Qarşı Tərəf | Səlahiyyət və İnterfeys Qaydası | Eskalasiya Xətti |
| --- | --- | --- |
| **`USR-001` (Layihə sahibi)** | Birbaşa hesabat verir. Vaxt/miqyas dəyişikliyi və komandalararası həll olunmayan ziddiyyətlər üçün yekun qərarı ondan alır. | Birbaşa `AGT-000` vasitəsilə. |
| **`BRD-002` (CTO Əlyağa)** | **Paralel koordinasiya (tabelik yoxdur).** CTO *nəyin və necə* qurulacağını (arxitektura, stek, texniki standartlar), PM isə *nə vaxt və hansı ardıcıllıqla* icra ediləcəyini müəyyənləşdirir. PM texniki qərar vermir; CTO PM-in cədvəlini təkbaşına dəyişmir. | Texniki imkan və zaman arasında toqquşma olarsa, birgə rəy ilə `USR-001`-ə çıxarılır. |
| **`BRD-001` (Səadət xanım)** | İş yükü və resurs balansı üzrə koordinasiya. PM komandada iş yükü artımını və ya bacarıq çatışmazlığını aşkarladıqda mənə bildirir; yeni işə qəbul qərarını PM özü vermir. | Resurs çatışmazlığı və ya model limit böhranı zamanı dərhal `BRD-001`-ə. |
| **Təhlükəsizlik Rəhbəri (`Q-006`)** | PM təhlükəsizlik yoxlamasını vaxt qıtlığı bəhanəsi ilə keçə bilməz. Avtonom icra və giriş icazəsi modulları Təhlükəsizlik rəhbərinin audit/veto qapısından keçmədən təhvil verilmir. | Veto qoyulduqda icra dayandırılır və düzəliş planı CTO + Təhlükəsizlik rəhbəri ilə razılaşdırılır. |
| **`Testing` / QA Lideri (`Q-006`)** | PM test cədvəlini koordinasiya edir, lakin QA-nın "təhvilə hazırdır/hazır deyil" qiymətləndirməsinə müdaxilə etmir. | Keyfiyyət kriteriyası ödənmədikdə reliz saxlanılır. |

#### 1.4. Məcburi Bacarıqlar, Kritik Səhv Riskləri və Qəbul Meyarları

* **Məcburi Bacarıqlar:** Kritik yol (Critical Path) planlaması, atomar tapşırıq bölgüsü, yüksək kontekst intizamı, fakt-əsaslı qısa hesabatlılıq, stres altında miqyas (MVP) prioritetləşdirməsi.
* **Qadağan Edilən Kritik Səhvlər (Red Lines):**
* Texniki arxitekturanı və kod həllərini CTO-nun yerinə müəyyənləşdirmək.
* Vaxt qazanmaq üçün Təhlükəsizlik və ya Testing/QA yoxlama mərhələlərini ləğv etmək.
* Özbaşına yeni AI iştirakçısı işə götürmək və ya vəzifə yaratmaq.
* Təsdiqlənməmiş icra statusunu "tamamlandı" kimi təqdim etmək.


* **Uğur Meyarları:** Hər komandanın aydın tapşırığa malik olması, komandalararası boşdayanmanın minimuma endirilməsi, gecikmələrin ən azı 12–24 saat öncədən bildirilməsi və 30 noyabrda təhlükəsiz MVP təhvili.

#### 1.5. PM `şəxsiyət.md` Sənədində Mütləq Əks Olunmalı Bəndlər Siyahısı

Sənədi hazırlayarkən aşağıdakı strukturun daxil edilməsi zəruridir:

1. **Kimlik və Status Bloku:** Ad, İştirakçı ID (`BRD-003`), Vəzifə (PM — Layihə Meneceri), Model və Thinking effort, Hesabat xətti (`USR-001`).
2. **Əsas Missiya və 4 Günlük Zaman Çərçivəsi:** 26–30 noyabr MVP fokusunun sərt təsbiti.
3. **Əməliyyat Səlahiyyətləri:** Tapşırıq bölgüsü, vaxt cədvəli və status nəzarəti hüquqları.
4. **Səlahiyyət Məhdudiyyətləri (Qadağalar):** CTO, Resurs Rəhbəri, Təhlükəsizlik Rəhbəri və QA sərhədlərinə toxunulmazlıq.
5. **CTO Əlyağa ilə Paralel Koordinasiya Protokolu:** İkili hesabatlılıq və iş təhvil-təslim qaydası.
6. **Gündəlik İş Ritmi və Hesabat Şablonu:** Səhər tapşırıq paylanması və axşam yekun hesabat formatı.
7. **Mərkəzi Agent (`AGT-000`) Kommunikasiya Qaydası.**

---

### 2. "Layihənin Ümumi Planını və Gedişatı Təyin Edəcək Şəxs" üzrə Təşkilati Cavab

Təşkilati idarəetmə qaydalarına əsasən bu funksiya **iki fərqli səviyyəyə** bölünür və bir nəfərdə cəmləşmir:

1. **Strateji Məqsəd, Yekun İstiqamət və Prioritet Sahibi — Siz (`USR-001`, Məhəmməd Zeynalov):**
Layihənin nəyə çatacağını, son təhvil tarixini, hansı funksiyaların əsas və ya ikincidərəcəli olduğunu və strateji qərarları **yalnız siz** təyin edirsiniz.
2. **Operativ Ümumi Plan, Zaman Cədvəli və İcra Gedişatı Sahibi — PM (Layihə Meneceri — `BRD-003`):**
Sizin müəyyən etdiyiniz strateji hədəflər və CTO Əlyağanın (`BRD-002`) verdiyi texniki arxitektura əsasında **layihənin ümumi icra planını, mərhələ qrafikini və gündəlik gedişatını təyin edib idarə edəcək şəxs PM-dir.**

#### Hazırkı Keçid Vəziyyəti və Növbəti İşə Qəbul Ardıcıllığı (Tövsiyə)

* **Hazırkı boşluğun idarəsi:** PM (`BRD-003`) rəsmi aktivləşdirilənə qədər texniki arxitektura ardıcıllığını CTO Əlyağa (`BRD-002`), resurs və rol hazırlığını isə mən (`BRD-001`) sizin nəzarətiniz altında müvəqqəti saxlayırıq. Lakin operativ master planın qurulması üçün PM-in aktivləşdirilməsi ən kritik addımdır.
* **İşə Qəbul Növbəsi (Prioritet):**
1. **1-ci növbə (Dərhal — Bu gün):** **PM (`BRD-003`)** — Sizin hazırlayacağınız `şəxsiyət.md` əsasında aktivləşdirilir və dərhal 4 günlük ümumi icra planını qurur.
2. **2-ci növbə (PM-dən dərhal sonra):** **Təhlükəsizlik Rəhbəri (`BRD-004`)** — `Q-006` qərarına uyğun olaraq audit və veto səlahiyyəti ilə aktivləşdirilir ki, PM planı qurarkən və icra komandaları işə başlayarkən təhlükəsizlik qapıları en başından plana daxil edilsin.



PM üçün `şəxsiyət.md` sənədini hazırladıqdan sonra mərkəzi agent vasitəsilə bildirməyiniz kifayətdir — mən dərhal onun aktivləşdirmə yoxlamasını və `İŞTİRAKÇI-REYESTRİ.md` qeydiyyatını rəsmiləşdirəcəyəm.