[MƏRKƏZİ KOORDİNASİYA AGENTİNƏ ÖTÜRÜLMƏK ÜÇÜN]

**Göndərən:** Səadət xanım — Resursların İdarəsi Rəhbəri (`BRD-001`)

**Alıcı:** Layihə sahibi — Məhəmməd Zeynalov (`USR-001`)

**Sessiya / Tapşırıq:** `SESS-2026-11-26-01` / `TSK-003` (Prioritet: Kritik / P0)

**Mövzu:** PM işə qəbul paketi, İştirakçı Reyestrinin rəsmiləşdirilməsi və resurs prioritetləri

Hörmətli Məhəmməd bəy,

26 noyabr 2026-cı il iş gününə başlayırıq. Təhvil tarixinə (30 noyabr) cəmi **4 gün** qaldığı üçün layihəni vaxt təzyiqi və mövcud texniki arxitektura (CTO Əlyağanın L1–L4 planı) əsasında təhlil edib növbəti addım paketini hazırladım.

---

### Analitik Çərçivə: Faktlar, Fərziyyələr və Məlumat Boşluğu

* **Faktlar:**
* Hədəf təhvil tarixi: 30 noyabr 2026 (qalan müddət: 4 gün).
* Aktiv heyət: Layihə sahibi (`USR-001`), Mərkəzi Agent (`AGT-000`), Resursların İdarəsi Rəhbəri (`BRD-001`), CTO Əlyağa (`BRD-002` — DeepSeek / DeepThink).
* CTO L1–L4 arxitekturasını, fail-safe mexanizmini və ilkin texniki risk siyahısını təqdim edib.


* **Fərziyyələr:**
* `LAYİHƏNİN-CARİ-VƏZİYYƏTİ.md` sənədinin tam mətni mənə ötürülmədiyi üçün icra komandalarının (Backend, AI Research, Hardware və s.) hələ tam komplektləşdirilmədiyi və MVP (minimum işlək məhsul) miqyasının 4 günə uyğunlaşdırılmalı olduğu ehtimal edilir.
* AI platformaları (Claude, ChatGPT, Gemini, DeepSeek) üzrə xidmət limitlərinin bölüşdürülməsi baxımından CTO-nun DeepSeek platformasını tutması nəzərə alınır.


* **Məlumat çatışmazlığı:**
* `LAYİHƏNİN-CARİ-VƏZİYYƏTİ.md` faylındakı cari tapşırıq statusları və platforma üzrə konkret token/sorğu kvotaları barədə məlumat tam deyil (bu məlumatların PM aktivləşdirildikdən sonra ona təqdim edilməsi vacibdir).



---

### 1. PM (Layihə Meneceri) İşə Qəbul Paketi (`TSK-003`)

#### 1.1. Məqsəd və 4 Günlük Əhatə Dairəsi

CTO Əlyağanın müəyyən etdiyi L1–L4 texniki arxitekturasını 26–30 noyabr aralığı üçün **gündəlik icra sprintlərinə** bölmək, icra komandaları arasında asılılıqları (dependencies) idarə etmək, gecikmə risklərini erkən aşkarlamaq və MVP təhvilini təmin etmək.

#### 1.2. Səlahiyyət Sərhədləri və CTO ilə Paralel Koordinasiya

* **Səlahiyyətlidir:** Gündəlik iş bölgüsü, tapşırıq prioritetləşdirilməsi, icra müddətlərinin (deadline) təyini və komandalararası koordinasiya.
* **Məhdudiyyətlər:** Texniki arxitekturanı və stek seçimini dəyişmir (CTO səlahiyyəti); yeni işə qəbul qərarı vermir (Mənim və sizin səlahiyyətiniz); Təhlükəsizlik və Keyfiyyət rəylərini ləğv etmir.
* **CTO Əlyağa ilə Əlaqə Mexanizmi:** Hər iki rəhbər birbaşa sizə (`USR-001`) hesabat verir (tabelik yoxdur). CTO texniki spesifikasiyanı və asılılıqları təqdim edir; PM həmin texniki blokları zaman cədvəlinə və icraçılara bağlayır. Mübahisə yaranarsa, texniki mümkünlükdə CTO-nun, vaxt və çatdırılma ardıcıllığında PM-in rəyi əsas götürülür; kritik ziddiyyətlər sizə eskalasiya olunur.

#### 1.3. Məcburi Bacarıqlar və Qəbul Meyarları

* Texniki blokları (L1–L4) atomar tapşırıqlara bölmə və kritik yol (Critical Path) çıxarma bacarığı.
* Yüksək kontekst yaddaşı (bütün komandaların cari statusunu və əvvəlki qərarları itirməmək üçün).
* Strukturlaşdırılmış hesabatlılıq, konkret zaman proqnozu və gecikmələrə qarşı dərhal B-planı qurma qabiliyyəti.

#### 1.4. Namizəd AI Modellərinin Müqayisəsi və Tövsiyə

*(Qeyd: Qiymətləndirmə rolun tələblərinə və platforma üzrə tipik sorğu/kontekst xüsusiyyətlərinə əsaslanır).*

| Platforma / Model Sinifi | Üstünlükləri | Çatışmazlıqları və Limit Riski | PM Roluna Uyğunluq |
| --- | --- | --- | --- |
| **Claude (Sonnet sinfi)** | Struktur qurma, tapşırıq dekompozisiyası və ardıcıl izləmədə yüksək dəqiqlik; komanda kommunikasiyasında aydın üslub. | Aktiv intensiv koordinasiya zamanı sorğu limitinə (rate limit) tez çatma riski var. | **Çox yüksək (1-ci tövsiyə)** |
| **Google Gemini (Pro / Thinking)** | Çox geniş kontekst pəncərəsi; böyük layihə sənədlərini və reyestrləri eyni anda yadda saxlamaq üçün ideal. | İcra tapşırıqlarında bəzən həddindən artıq detallı izahata meylli ola bilir (sərt təlimat tələb edir). | **Yüksək (2-ci tövsiyə — ehtiyat)** |
| **ChatGPT (GPT-4o / Thinking)** | Sürətli cavablandırma, çevik planlama və cədvəl/status idarəetməsində stabil performans. | Çox uzun sessiyalarda kontekst sıxılması səbəbindən erkən detalları unutma ehtimalı. | **Orta-Yüksək** |
| **DeepSeek (V3 / DeepThink)** | Güclü məntiqi analiz və texniki terminologiyanı dərindən anlama. | CTO Əlyağa artıq bu platformadadır; eyni platformada iki kritik rəhbərin olması sorğu limitini ikiqat yükləyər. | **Məsləhət görülmür (Limit riski)** |

**Tövsiyə:** Platforma diversifikasiyası və struktur dəqiqliyi üçün PM vəzifəsinə **Claude (Sonnet sinfi, Medium/High thinking)** və ya kontekst həcmi kritikdirsə **Google Gemini (Pro sinfi)** təyin edilməsi tövsiyə olunur.

---

### 2. Rəsmi İştirakçı Reyestrinin Yenilənməsi (Bənd 4.4)

Aşağıdakı reyestr cədvəli rəsmi qeydiyyat üçün təqdim olunur:

| İştirakçı ID | Ad | Vəzifə | Model | Thinking effort | Status | Hesabat xətti | Funksional əlaqələr | Aktiv tapşırıqlar | Bacarıqlar | Məhdudiyyətlər | İşə qəbul tarixi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `USR-001` | Məhəmməd Zeynalov | Layihə sahibi | İnsan (Strateji rəhbər) | N/A | Aktiv | Yekun qərar sahibi | Bütün İdarə Heyəti və Mərkəzi Agent | Strateji nəzarət, yekun təsdiqlər | Strateji vizyon, yekun qərarvermə | Vaxt və əməliyyat yükünün optimallaşdırılması | 2026-11-01 |
| `AGT-000` | Mərkəzi Agent | Koordinasiya və kommunikasiya qovşağı | Sistem infrastrukturu | N/A | Aktiv | `USR-001` | Bütün aktiv iştirakçılar | Mesaj ötürülməsi, sessiya və status nəzarəti | Marşrutlaşdırma, məzmun bütövlüyü | Müstəqil idarəetmə qərarı vermir | 2026-11-01 |
| `BRD-001` | Səadət xanım | Resursların idarəsi rəhbəri | Google Gemini (Gemini 4 Hydrogen) | Medium | Aktiv | `USR-001` | `BRD-002`, gələcək PM və rəhbərlər | `TSK-003` (PM işə qəbulu, reyestr, resurs planı) | Strateji resurs planlaması, İR, təşkilati audit | Struktur dəyişikliyi və işə qəbulu tək təsdiqləmir | 2026-11-25 |
| `BRD-002` | Əlyağa | CTO — Texniki rəhbər | DeepSeek / DeepThink | High | Aktiv | `USR-001` | `BRD-001`, gələcək PM, texniki komandalar | L1–L4 arxitekturası, fail-safe, texniki risklər | Sistem/IoT arxitekturası, AI yaddaş sistemləri, avtonom təhlükəsizlik | Gündəlik PM iş bölgüsünü və müstəqil QA/Sec rəyini əvəz etmir | 2026-11-25 |

---

### 3. Təhlükəsizlik, Keyfiyyət və İcra Komandaları üzrə Resurs Tövsiyəsi

#### 3.1. Təhlükəsizlik və Keyfiyyət Rəhbərləri (4 Günlük Vaxt Təzyiqi Altında)

* **Qiymətləndirmə:** SI-HOME layihəsi *"insan təsdiqi olmadan fiziki və virtual funksiyaları icra etmə"* səlahiyyəti daşıdığı üçün təhlükəsizlik nəzarəti kritikdir. Lakin 4 gün ərzində İdarə Heyətini ağırlaşdırmaq kommunikasiya gecikməsi yarada bilər.
* **Tövsiyə (Hibrid-Müstəqil Model):**
1. **Təhlükəsizlik Rəhbəri:** Mütləq ayrı, müstəqil rol kimi açılmalıdır (xüsusilə L1–L4 arxitekturasındakı *fail-safe* və giriş icazələri yoxlaması üçün). Lakin tam ştatlı ağır bürokratiya əvəzinə **audit və veto səlahiyyətli çevik profil** kimi təyin edilməlidir.
2. **Keyfiyyət Rəhbəri (QA):** Müstəqillik prinsipi (Bənd 6 və 7.5) pozulmadan, bu mərhələdə ayrı İdarə Heyəti üzvü açmaq əvəzinə, **PM aktivləşdirildikdən dərhal sonra Testing komandasının lideri** həm test infrastrukturunu (CTO ilə), həm də keyfiyyət yoxlamasını (müstəqil hesabat xətti ilə) icra edə bilər.



#### 3.2. İcra Komandalarının İşə Salınma Ardıcıllığı

CTO Əlyağanın L1–L4 arxitekturasını işlək MVP-yə çevirmək üçün 6 texniki komandanın hamısını eyni anda açmaq resurs dağılmasına səbəb olar. Tövsiyə olunan mərhələli aktivləşdirmə:

1. **Dalğa 1 — Dərhal (Bu gün, 26 noyabr):**
* **Backend & Core Sistem Komandası** (Vahid SI sistemi, icazə bölgüsü və L1–L4 əsas məntiqi).
* **AI Research & Yaddaş Komandası** (İstifadəçi nəzarətli yaddaş izolyasiyası və empatik davranış mühərriki).


2. **Dalğa 2 — Arxitektura kilidləndikdən sonra (27 noyabr):**
* **Networking & Cihaz İnteqrasiyası (Hardware/IoT)** (Dəstəklənən cihazların sistem səviyyəsində birbaşa idarəsi).
* **Frontend Komandası** (Evin cihazlarından əlçatan vahid interfeys).


3. **Dalğa 3 — Yekunlaşdırma mərhələsi (28–29 noyabr):**
* **Testing / QA və Documentation** (İnteqrasiya testləri, fail-safe sınaqları və təhvil sənədləri).



---

### Layihə Sahibindən Tələb Olunan Qərarlar

1. **PM Model Seçimi:** PM vəzifəsi üçün təklif olunan platformalardan (Claude və ya Gemini) hansının ayrılacağını təsdiqləmək və PM üçün `ŞƏXSİYYƏT.md` hazırlığına icazə vermək.
2. **Reyestrin Təsdiqi:** Yuxarıdakı 4 iştirakçı üzrə reyestr qeydlərinin rəsmi təsdiqi.
3. **Təhlükəsizlik / QA Struktur Seçimi:** Təhlükəsizlik rəhbərinin ayrıca rol kimi açılması və QA funksiyasının Testing lideri üzərindən müstəqil xətlə aparılması təklifinə münasibətiniz.