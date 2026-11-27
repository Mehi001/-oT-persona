**Layihə:** SI-HOME | **Status:** İlkin idarəetmə qaydaları  
**Əsas mənbələr:** `Layihənin Təsis və Konsept Sənədi.md`, `TƏŞKİLATİ STRUKTUR.md`  
**Prinsip:** `TƏŞKİLATİ STRUKTUR.md`-dəki vəzifə və hesabat əlaqələrini dəyişmir; konkret AI modeli təyin etmir.

---

## 1. Qərarvermə və Təsdiq Mexanizmi

| Qərar kateqoriyası | Qərar verən | Təsdiq / Məlumatlandırma |
|---|---|---|
| Strateji məqsəd, prioritet, yüksək risk qəbulu | Layihə sahibi | İdarə heyəti məsləhət verir; PM və CTO məlumatlandırılır |
| Texniki istiqamət, arxitektura, standartlar | CTO | PM məlumatlandırılır; strateji təsir varsa Sahibə eskalasiya |
| Gündəlik icra, ardıcıllıq, vaxt | PM | Texniki təsir varsa CTO məlumatlandırılır; komandalar icra edir |
| Təhlükəsizlik siyasəti və kritik risk | Təhlükəsizlik rəhbəri | Sahibə hesabat; kritik halda birbaşa Sahibə müraciət |
| Keyfiyyət meyarları və müstəqil qiymətləndirmə | Keyfiyyət rəhbəri | Sahibə hesabat; Testing ilə müstəqil əlaqə |
| Büdcə / Hüquqi risk / Resurs bölgüsü | Müvafiq rəhbərlər | Sahibə təqdim/məsləhət; öhdəlik yaradan qərar Sahibin təsdiqi ilə |
| Kommersiya hazırlığı / Empatik UX | Müvafiq funksiyalar | PM-ə hesabat (Empatik UX: AI Research & Frontend ilə əlaqə) |

- **Qərar Qeydi:** İcraya başlamazdan əvvəl yazılı qeyd (ID, tarix, mövzu, qərar verən, əsaslandırma, alternativlər, risklər, təsir, icra məsulu, son tarix) yaradılır. İdarə heyətinin səs çoxluğu Sahibi əvəz etmir.
- **Təsdiq statusları:** `gözləyir`, `təsdiqlənib`, `şərtlə təsdiqlənib` (şərtlər yazılı), `rədd edilib`, `geri göndərilib`. Təsdiq üçün minimum: məqsəd, nəticə, risklər, resurs, Sec/QA təsiri, geri qaytarma planı. Təsdiqsiz xarici öhdəlik, xərc, data əməliyyatı və avtonom icazə yaradılmaz.

---

## 2. Tapşırıq İdarəetməsi

**Tapşırıq Kartı sahələri:** Tapşırıq ID | Məqsəd | Əhatə dairəsi | Məsul icraçı | Hesabat xətti | Asılılıqlar | Gözlənilən nəticə | Qəbul meyarları | Son tarix | Risklər | Status (`Planlaşdırılıb`, `İcrada`, `Bloklanıb`, `Yoxlamada`, `Tamamlanıb`, `Ləğv edilib`).

- **Yaradılma və Təyin:** PM gündəlik, CTO texniki tapşırıq yaradır və komanda rəhbərinə təyin edir (Security/Testing tapşırıqları müvafiq rəhbərlərlə koordinasiya olunur). Ziddiyyət olduqda icradan əvvəl eskalasiya edilir. Tapşırıqda model adı yox, yalnız rol göstərilir.
- **İcra:** İcraçı sessiyada qısa status verir; blok olduqda eyni sessiyada PM/CTO-ya (Sec/QA bloku varsa aidiyyəti rəhbərə) bildirir. Sübut və yoxlama olmadan tapşırıq `Tamamlanıb` sayılmaz.

---

## 3. PM, CTO, İdarə Heyəti və Eskalasiya

- **PM–CTO:** PM = vaxt/ardıcıllıq; CTO = texniki/arxitektura. Həftəlik koordinasiya iclası keçirirlər; fikir ayrılığı yazılı qeydə alınır və Sahibə eskalasiya olunur.
- **İdarə heyəti:** Məsləhət/nəzarət funksiyası daşıyır; təqdimatda vəziyyət, qərarlar, risklər, sapmalar, Sec/QA nəticələri və növbəti addımlar göstərilir.
- **Kommunikasiya:** Yazılı qeyd (Tapşırıq/Qərar/Eskalasiya/Sessiya hesabatı) əsasdır. Heç bir rol səlahiyyətindən kənar digər rola əmr verə bilməz.

| Səviyyə | Məsələ | Eskalasiya edilir |
|---|---|---|
| 1 | Gündəlik icra bloku | PM |
| 2 | Texniki blok / arxitektura ziddiyyəti | CTO (zərurətdə PM) |
| 3 | Təhlükəsizlik riski | Təhlükəsizlik rəhbəri (kritikdə Sahib) |
| 4 | Keyfiyyət riski / release bloku | Keyfiyyət rəhbəri |
| 5 | PM–CTO fikir ayrılığı | Layihə sahibi |
| 6 | Büdcə, hüquqi və ya xarici öhdəlik | Layihə sahibi |

**Eskalasiya Qeydi:** ID, tarix, məsələ, təsir, təcili səviyyə, görülənlər, tələb olunan qərar, cavabdeh, son tarix.

---

## 4. Təhlükəsizlik və Keyfiyyət Dayandırma Səlahiyyəti

- **Təhlükəsizlik / Keyfiyyət rəhbəri** risk və ya uyğunsuzluq halında işi/release-i **yazılı qərarla** (səbəb/uyğunsuzluq, təsir/sübut, tələb olunan düzəliş, bərpa şərti) dayandıra bilər.
- Dayandırma PM, CTO və (təhlükəsizlikdə) Sahibə eyni sessiyada bildirilir. İş yalnız şərtlər ödənib yazılı razılıq verildikdən sonra bərpa olunur. Riskin qəbulu barədə son qərar Layihə sahibinə aiddir.

---

## 5. İnsan Təsdiqi Tələb Edən Əməliyyatlar

Layihə sahibinin yazılı təsdiqi olmadan icra edilə bilməz:
1. Strateji məqsəd, hədəf və prioritet dəyişikliyi.
2. Büdcədən kənar xərc; xarici müştəriyə satış/qiymət/öhdəlik; real hüquqi razılaşma.
3. İstifadəçi datasının silinməsi/ötürülməsi/məhkəmə təqdimatı protokolları.
4. Təsdiqlənmiş icazələrdən kənar avtonom hərəkət; şəxsi qərarlara müdaxilə və ya emosional asılılıq riski.
5. Təhlükəsizlik və ya keyfiyyət riskinin qəbulu, release qapısının açılması.
6. Daimi Satış/Marketinq şöbəsinin yaradılması; konkret AI modelinin/agentin vəzifəyə təyini.

---

## 6. Hesabat, Yoxlama, Səhv İdarəsi və Sessiya Bağlanışı

- **Hesabat və Yoxlama:** Fakt/fərziyyə/tövsiyə ayrılır, sübut əlavə olunur. Yoxlama nəticəsi: `qəbul edilib`, `şərtlə qəbul edilib` (düzəliş + son tarix), `rədd edilib`. Sec/QA yoxlaması müstəqildir.
- **Səhv Qeydi:** ID, tarix, təsvir, təsir, səbəb, düzəliş, cavabdeh, son tarix, status. Kritik (Sec/data/hüquq) səhv dərhal Sahibə eskalasiya olunur; təkrarlanmada kök səbəb təhlili aparılır.
- **Sessiya Sonu Hesabatı (`arxiv/sessiyalar/`):** Sessiya ID/tarix, rollar, tamamlanan/icrada/bloklanmış tapşırıqlar, qərarlar, eskalasiyalar, Sec/QA dayandırmaları, risklər, təsdiq gözləyən qərarlar, vəziyyət faylı linki.
- **Layihə vəziyyəti (`LAYİHƏNİN-CARİ-VƏZİYYƏTİ.md`):** Hər sessiya sonunda yenilənir; növbəti sessiya bu fayldan başlayır.

---

## 7. Qərar Tələb Edən Açıq Məsələlər

1. PM və CTO-nun idarə heyətindəki statusu; Empatik UX mütəxəssisinin PM hesabat xətti.
2. Müvəqqəti kommersiya funksiyasının daimi şöbəyə keçid meyarları; daimi Satış/Marketinq qərarı.
3. Hüquqi danışmanın simulyasiya sərhədi; data idarəsi və xəta məsuliyyəti bölgüsü protokolları.
4. Dəqiq büdcə rəqəmləri; konkret AI modellərinin vəzifələrə təyini.
