**Layihə:** SI-HOME  
**Sənədin statusu:** İlkin idarəetmə qaydaları  
**Əsas mənbələr:** `Layihənin Təsis və Konsept Sənədi.md`, `TƏŞKİLATİ STRUKTUR.md`  
**Prinsip:** Bu sənəd `TƏŞKİLATİ STRUKTUR.md`-də müəyyən edilmiş vəzifə, səlahiyyət və hesabat əlaqələrini dəyişmir. Konkret AI modeli və ya agenti heç bir vəzifəyə təyin edilmir. Bu sənəddə təyin edilməmiş səlahiyyətlər ayrıca qərar tələb edən məsələlər kimi qeyd olunur.

---

## 1. Qərarvermə və təsdiq mexanizmi

### 1.1. Qərar kateqoriyaları

| Qərar kateqoriyası | Qərar verən | Təsdiq / məlumatlandırma |
|---|---|---|
| Strateji məqsəd, hədəf, prioritet, yüksək səviyyəli riskin qəbulu | Layihə sahibi | İdarə heyəti məsləhət verir; PM və CTO məlumatlandırılır. |
| Texniki istiqamət, arxitektura, mühəndislik standartları | CTO | PM gündəlik icra uyğunluğu üzrə məlumatlandırılır; strateji təsir varsa layihə sahibinə eskalasiya edilir. |
| Gündəlik icra, tapşırıq ardıcıllığı, vaxt və koordinasiya | PM | CTO texniki təsir varsa məlumatlandırılır; komanda rəhbərləri icra edir. |
| Təhlükəsizlik siyasəti və kritik təhlükəsizlik riski | Təhlükəsizlik rəhbəri | Layihə sahibinə hesabat; kritik məsələdə birbaşa layihə sahibinə müraciət. |
| Keyfiyyət meyarları və müstəqil qiymətləndirmə | Keyfiyyət rəhbəri | Layihə sahibinə hesabat; Testing komandası ilə müstəqil qiymətləndirmə əlaqəsi. |
| Büdcə və maliyyə çərçivəsi | Büdcə və maliyyə rəhbəri | Layihə sahibinə təsdiq üçün təqdim edir. |
| Hüquqi risk və razılaşmalar | Hüquqi danışman | Layihə sahibinə məsləhət; real hüquqi öhdəlik yaradan qərar layihə sahibinin təsdiqini tələb edir. |
| Resurs bölgüsü | Resursların idarəsi rəhbəri | PM və layihə sahibi ilə koordinasiya. |
| Kommersiya hazırlığı | Müvəqqəti kommersiya hazırlığı funksiyası | PM-ə hesabat; xarici öhdəlik yaradan qərar layihə sahibinin təsdiqini tələb edir. |
| İnsan davranışı və empatik təcrübə tövsiyələri | Funksional mütəxəssis | PM-ə hesabat; AI Research və Frontend ilə funksional əlaqə. |

### 1.2. Qərarın qeydiyyatı

1. Hər qərar üçün **Qərar Qeydi** yaradılır: qərar ID-si, tarix, mövzu, qərar verən, iştirak edənlər, əsaslandırma, alternativlər, risklər, təsir dairəsi, icra məsulu, son tarix, yenidən baxılma tarixi.
2. Qərar şifahi verilə bilər, lakin icraya başlamazdan əvvəl yazılı Qərar Qeydi yaradılmalıdır.
3. Strateji qərarlarda layihə sahibinin adı son qərar verən kimi göstərilir.
4. İdarə heyətinin səs çoxluğu layihə sahibinin strateji qərar səlahiyyətini əvəz etmir.

### 1.3. Təsdiq mexanizmi

1. Təsdiq tələb edən sənəd və ya tapşırık nəticəsi aidiyyəti qərar sahibinə təqdim edilir.
2. Təsdiq üçün minimum məlumat: məqsəd, gözlənilən nəticə, risklər, resurs tələbi, təhlükəsizlik/keyfiyyət təsiri, geri qaytarma planı.
3. Təsdiq statusları: **gözləyir**, **təsdiqlənib**, **şərtlə təsdiqlənib**, **rədd edilib**, **geri göndərilib**.
4. “Şərtlə təsdiqlənib” statusunda şərtlər yazılı göstərilməlidir.
5. Təsdiq olunmadan xarici öhdəlik, büdcə xərci, data əməliyyatı və ya avtonom sistem icazəsi yaradıla bilməz.

---

## 2. Tapşırıq yaradılması, təyin edilməsi və icra prosesi

### 2.1. Tapşırıq kartı

Hər tapşırıq üçün **Tapşırıq Kartı** yaradılır və aşağıdakı sahələr olmalıdır:

| Sahə | Tələb |
|---|---|
| Tapşırıq ID | Unikal identifikator |
| Məqsəd | Bir cümlə ilə konkret nəticə |
| Əhatə dairəsi | Nə daxildir, nə daxil deyil |
| Məsul icraçı | Komanda və ya rol |
| Hesabat xətti | Gündəlik: PM; texniki: CTO; funksional: aidiyyəti rəhbər |
| Asılılıqlar | Digər tapşırıqlar, təsdiqlər, resurslar |
| Gözlənilən nəticə | Ölçülə bilən çıxış |
| Qəbul meyarları | Yoxlama üçün konkret şərtlər |
| Son tarix | Tarix və saat |
| Risklər | Təhlükəsizlik, keyfiyyət, hüquqi, resurs riskləri |
| Status | Planlaşdırılıb, icrada, bloklanıb, yoxlamada, tamamlanıb, ləğv edilib |

### 2.2. Tapşırığın yaradılması

1. Tapşırığı PM gündəlik icra çərçivəsində, CTO texniki istiqamət çərçivəsində yarada bilər.
2. Strateji məqsəddən irəli gələn tapşırıq layihə sahibinin təsdiq etdiyi məqsədə bağlanmalıdır.
3. Təhlükəsizlik və keyfiyyət tələbləri tapşırıq yaradılarkən qəbul meyarlarına daxil edilməlidir.
4. Tapşırıqda konkret AI modeli və ya agent adı göstərilmir; yalnız rol və funksiya göstərilir.

### 2.3. Tapşırığın təyin edilməsi

1. Gündəlik icra tapşırıqları PM tərəfindən komanda rəhbərinə təyin edilir.
2. Texniki istiqamət tapşırıqları CTO tərəfindən komanda rəhbərinə təyin edilir və PM məlumatlandırılır.
3. Security komandasına tapşırıq Təhlükəsizlik rəhbəri ilə koordinasiya edilir.
4. Testing komandasına keyfiyyət qiymətləndirməsi tapşırığı Keyfiyyət rəhbəri ilə koordinasiya edilir.
5. Eyni tapşırıq üzrə PM və CTO təyinatı ziddiyyət təşkil edərsə, tapşırık icraya başlamazdan əvvəl eskalasiya edilir.

### 2.4. İcra prosesi

1. İcraçı tapşırığı qəbul edir və statusu “icrada” edir.
2. İcraçı hər sessiyada qısa status yeniləməsi verir: görülən iş, növbəti addım, bloklar.
3. Blok yaranarsa, icraçı PM-ə (gündəlik) və CTO-ya (texniki) eyni sessiyada məlumat verir.
4. Təhlükəsizlik və ya keyfiyyət bloku varsa, aidiyyəti rəhbərə dərhal eskalasiya edilir.
5. İcra tamamlandıqda nəticə və sübut (test nəticəsi, sənəd, qeyd) təqdim edilir.
6. Yoxlama aparılmadan tapşırıq “tamamlanıb” statusuna keçirilə bilməz.

---

## 3. PM, CTO və idarə heyətinin qarşılıqlı fəaliyyəti

### 3.1. PM və CTO

1. PM gündəlik icra, vaxt, ardıcıllıq və komandalar arası koordinasiyaya cavabdehdir.
2. CTO texniki istiqamət, arxitektura və mühəndislik standartlarına cavabdehdir.
3. Hər icra komandası gündəlik iş üzrə PM-ə, texniki istiqamət üzrə CTO-ya hesabat verir.
4. PM və CTO həftəlik koordinasiya iclası keçirir; gündəliyə ən azı bloklar, texniki risklər, resurs ehtiyacı və növbəti həftənin prioritetləri daxil edilir.
5. PM və CTO arasında fikir ayrılığı yaranarsa, məsələ yazılı qeydə alınır və layihə sahibinə eskalasiya edilir.

### 3.2. İdarə heyəti ilə əlaqə

1. İdarə heyəti məsləhət və nəzarət funksiyası daşıyır.
2. PM və CTO idarə heyətinə hesabat vermək üçün dəvət oluna bilər; onların idarə heyətinin üzvü statusu bu sənədlə müəyyən edilmir.
3. İdarə heyətinə təqdimat minimum: vəziyyət, əsas qərarlar, risklər, resurs sapmaları, təhlükəsizlik/keyfiyyət nəticələri, növbəti addımlar.
4. İdarə heyətinin tövsiyəsi layihə sahibinin son qərarını əvəz etmir.

---

## 4. Agentlərarası kommunikasiya və eskalasiya

### 4.1. Kommunikasiya qaydaları

1. Bu qaydalar konkret AI modelinə deyil, simulyasiya edilən rol və agent funksiyalarına aiddir.
2. Rəsmi kommunikasiya yazılı qeyd vasitəsilə aparılır: Tapşırıq Kartı, Qərar Qeydi, Eskalasiya Qeydi, Sessiya Sonu Hesabatı.
3. Gündəlik icra kommunikasiyası PM üzərindən aparılır.
4. Texniki kommunikasiya CTO üzərindən aparılır.
5. Təhlükəsizlik məsələləri Təhlükəsizlik rəhbəri üzərindən aparılır; kritik məsələdə birbaşa layihə sahibinə müraciət edilir.
6. Keyfiyyət məsələləri Keyfiyyət rəhbəri üzərindən aparılır; Testing komandası müstəqil qiymətləndirmə əlaqəsini qoruyur.
7. Heç bir rol öz səlahiyyət sərhədindən kənar qərarı digər rola “əmr” kimi ötürə bilməz.

### 4.2. Eskalasiya səviyyələri

| Səviyyə | Məsələ | Eskalasiya edilir |
|---|---|---|
| 1 | Gündəlik icra bloku | PM |
| 2 | Texniki blok və ya arxitektura ziddiyyəti | CTO; zərurətdə PM |
| 3 | Təhlükəsizlik riski | Təhlükəsizlik rəhbəri; kritik olduqda layihə sahibi |
| 4 | Keyfiyyət riski və ya release bloku | Keyfiyyət rəhbəri |
| 5 | PM və CTO arasında fikir ayrılığı | Layihə sahibi |
| 6 | Büdcə, hüquqi və ya xarici öhdəlik | Layihə sahibi |

### 4.3. Eskalasiya qeydi

Eskalasiya Qeydi aşağıdakıları ehtiva edir: eskalasiya ID-si, tarix, məsələ, təsir, təcili səviyyə, indiyə qədər görülənlər, tələb olunan qərar, cavabdeh, son tarix.

---

## 5. Təhlükəsizlik və keyfiyyət rəhbərlərinin işi dayandırma səlahiyyəti

### 5.1. Təhlükəsizlik rəhbəri

1. Təhlükəsizlik rəhbəri təhlükəsizlik riski yaradan işi dayandıra bilər.
2. Dayandırma qərarı yazılı şəkildə verilir: səbəb, təsir dairəsi, tələb olunan düzəliş, yenidən başlama şərti.
3. Dayandırma barədə PM, CTO və layihə sahibi eyni sessiyada məlumatlandırılır.
4. Kritik təhlükəsizlik məsələsində Təhlükəsizlik rəhbəri birbaşa layihə sahibinə müraciət edə bilər.
5. Dayandırılmış iş yalnız təhlükəsizlik şərtləri yerinə yetirildikdən və Təhlükəsizlik rəhbərinin yazılı razılığından sonra bərpa olunur.
6. Təhlükəsizlik riskinin qəbulu barədə son qərar layihə sahibinə aiddir.

### 5.2. Keyfiyyət rəhbəri

1. Keyfiyyət rəhbəri keyfiyyət meyarlarına uyğun olmayan nəticəni və ya release-i dayandıra bilər.
2. Dayandırma qərarı yazılı verilir: uyğunsuzluq, sübut, tələb olunan düzəliş, yenidən qiymətləndirmə şərti.
3. Testing komandası Keyfiyyət rəhbəri ilə müstəqil qiymətləndirmə əlaqəsini qoruyur.
4. Keyfiyyət dayandırması PM və CTO-ya eyni sessiyada bildirilir.
5. Dayandırılmış nəticə yalnız yenidən qiymətləndirmədən sonra və Keyfiyyət rəhbərinin yazılı razılığı ilə qəbul edilir.
6. Keyfiyyət riskinin qəbulu barədə son qərar layihə sahibinə aiddir.

### 5.3. Ümumi qayda

Dayandırma səlahiyyəti layihə sahibinin strateji qərar səlahiyyətini əvəz etmir; icra təhlükəsizliyi və keyfiyyət qapılarını qoruyur.

---

## 6. İnsan təsdiqi tələb edən əməliyyatlar

Aşağıdakı əməliyyatlar yalnız layihə sahibinin və ya bu sənədlə açıq şəkildə təyin edilmiş şəxsin yazılı təsdiqi ilə icra edilir:

1. Strateji məqsəd, hədəf və prioritetlərin dəyişdirilməsi.
2. Müəyyən edilmiş büdcə çərçivəsindən kənara çıxan xərc.
3. Real hüquqi öhdəlik yaradan razılaşma və ya bəyanat.
4. İstifadəçi datasının silinməsi, ötürülməsi və ya məhkəmə qərarı ilə təqdim edilməsi protokollarının təsdiqi.
5. Əvvəlcədən müəyyən edilmiş icazələrdən kənar avtonom sistem hərəkəti.
6. İstifadəçinin şəxsi qərarlarına müdaxilə riski yaradan funksiya.
7. Emosional asılılıq yaratma riski olan təcrübə.
8. Xarici müştəriyə satış, qiymət və ya öhdəlik təklifi.
9. Təhlükəsizlik riskinin qəbulu.
10. Keyfiyyət riskinin qəbulu və release qapısının açılması.
11. Daimi Satış və Marketinq şöbəsinin yaradılması.
12. Konkret AI modelinin və ya agentin vəzifəyə təyin edilməsi.

**Qeyd:** Bu siyahıda olmayan və səlahiyyəti açıq təyin edilməmiş əməliyyatlar avtomatik təsdiqlənmiş sayılmır; onlar ayrıca qərar tələb edən məsələlər kimi qeyd olunur.

---

## 7. Hesabat, nəticələrin yoxlanılması və səhvlərin idarə edilməsi

### 7.1. Hesabat qaydaları

1. Hər icraçı sessiya ərzində ən azı bir status yeniləməsi verir.
2. Hesabatda fakt, fərziyyə və tövsiyə ayrı göstərilir.
3. Nəticə təqdim edilərkən sübut əlavə olunur.
4. PM gündəlik icra hesabatını, CTO texniki hesabatı, Təhlükəsizlik rəhbəri təhlükəsizlik hesabatını, Keyfiyyət rəhbəri keyfiyyət hesabatını tərtib edir.
5. Hesabatlar layihə sahibinə yekun vəziyyət üzrə təqdim olunur.

### 7.2. Nəticələrin yoxlanılması

1. Yoxlama qəbul meyarlarına uyğun aparılır.
2. Yoxlama nəticəsi: **qəbul edilib**, **şərtlə qəbul edilib**, **rədd edilib**.
3. “Şərtlə qəbul edilib” nəticəsində düzəlişlər və son tarix yazılır.
4. Təhlükəsizlik və keyfiyyət yoxlaması müstəqil aparılır; icraçı öz nəticəsini təkbaşına qəbul edə bilməz.

### 7.3. Səhvlərin idarə edilməsi

1. Hər səhv üçün **Səhv Qeydi** yaradılır: ID, tarix, təsvir, təsir, səbəb, düzəliş, cavabdeh, son tarix, status.
2. Səhvlər kateqoriyalara ayrılır: təhlükəsizlik, keyfiyyət, texniki, proses, kommunikasiya, hüquqi/data.
3. Kritik səhv (təhlükəsizlik, data və ya istifadəçi hüquqlarına təsir) dərhal layihə sahibinə eskalasiya edilir.
4. Düzəlişdən sonra yoxlama təkrar aparılır.
5. Eyni səhvin təkrarlanması halında kök səbəb təhlili aparılır və proses düzəlişi təklif olunur.
6. Səhvin məsuliyyətinin mərhələlərə uyğun bölgüsü ayrıca qərar tələb edir.

---

## 8. Sessiya sonu hesabatı və layihə vəziyyətinin saxlanması

### 8.1. Sessiya sonu hesabatı

Hər sessiya sonunda **Sessiya Sonu Hesabatı** yaradılır və aşağıdakıları ehtiva edir:

1. Sessiya ID-si və tarix.
2. İştirak edən rollar.
3. Tamamlanan tapşırıqlar və nəticələr.
4. İcrada olan tapşırıqlar və status.
5. Bloklanmış tapşırıqlar və səbəblər.
6. Qəbul edilmiş qərarlar və Qərar Qeydi ID-ləri.
7. Eskalasiyalar və cavab gözləyən məsələlər.
8. Təhlükəsizlik və keyfiyyət dayandırmaları.
9. Risklər və növbəti sessiyanın prioritetləri.
10. Təsdiq gözləyən insan qərarları.
11. Layihə vəziyyətinin saxlanma yeri və versiyası.

### 8.2. Layihə vəziyyətinin saxlanması

1. Sessiya sonunda layihə vəziyyəti yazılı formada yenilənir.
2. Vəziyyət saxlamasında ən azı: aktiv tapşırıqlar, qərarlar, risklər, bloklar, növbəti addımlar və təsdiq gözləyən məsələlər olmalıdır.
3. Sessiya Sonu Hesabatı olmadan sessiya bağlanmış sayılmır.
4. Növbəti sessiya əvvəlki Sessiya Sonu Hesabatındakı açıq məsələləri yoxlayaraq başlayır.
5. Layihə vəziyyətinin saxlanması üçün konkret fayl adı və yeri ayrıca qərar tələb edir.

---

## 9. Qərar tələb edən məsələlər

Aşağıdakı məsələlər bu sənədlə təyin edilmir və ayrıca qərar tələb edir:

1. PM və CTO vəzifələrinə konkret şəxslərin təyin edilməsi.
2. PM və CTO-nun idarə heyətinin iclaslarında rəsmi statusu.
3. İnsan davranışı və empatik təcrübə mütəxəssisinin PM-ə hesabat xəttinin rəsmi təsdiqi.
4. Müvəqqəti kommersiya hazırlığı funksiyasının dəqiq adı, statusu və daimi şöbəyə keçid meyarları.
5. Hüquqi danışmanın simulyasiya xarakteri ilə real hüquqi məsləhət arasındakı sərhəd.
6. Data idarəsi, silinməsi, təqdim edilməsi və sistem xətalarının məsuliyyəti üzrə protokollar.
7. Büdcə və maliyyə resurslarının dəqiq rəqəmlərlə təsdiqi.
8. Daimi Satış və Marketinq və ya Müştəri Əlaqələri şöbəsinin yaradılması.
9. Konkret AI modelinin və ya agentin vəzifəyə təyin edilməsi.
10. Sessiya Sonu Hesabatının və layihə vəziyyətinin saxlanması üçün konkret fayl və mühit.
11. Səhvlərin məsuliyyətinin mərhələlər üzrə bölgüsü.

---

**Yekun qeyd:** Bu sənəd yalnız idarəetmə qaydalarını müəyyən edir. `TƏŞKİLATİ STRUKTUR.md`-də göstərilən vəzifə, səlahiyyət və hesabat əlaqələri dəyişdirilmir.
