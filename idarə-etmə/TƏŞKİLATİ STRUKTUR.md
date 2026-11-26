

**Layihə:** SI-HOME  
**Sənədin statusu:** İlkin yekun təşkilati struktur  
**Əsas prinsip:** Layihə sahibi real və yeganə strateji qərar sahibidir; digər rollar simulyasiya və ya funksional icra xarakteri daşıyır. Bu sənəd real şirkət, real səhmdarlıq və ya real hüquqi şəxs münasibətləri yaratmır.

## 1. Təşkilati iyerarxiya

```text
Layihə sahibi — Məhəmməd Zeynalov
├── İdarə heyəti (məsləhət və nəzarət)
├── PM — Layihə meneceri (gündəlik koordinasiya)
│   ├── İcra komandaları — gündəlik iş hesabatı
│   ├── Müvəqqəti kommersiya hazırlığı funksiyası
│   └── İnsan davranışı və empatik təcrübə üzrə mütəxəssis
├── CTO — Texniki istiqamət
│   └── İcra komandaları — texniki istiqamət hesabatı
├── Təhlükəsizlik rəhbəri
│   └── Security komandası — funksional hesabat
├── Keyfiyyət rəhbəri
│   └── Testing komandası — müstəqil qiymətləndirmə əlaqəsi
├── Hüquqi danışman
├── Resursların idarəsi rəhbəri
├── Büdcə və maliyyə rəhbəri
└── Texnoloji inkişaf mütəxəssisi
```

**Əsas hesabat qaydası:** İcra komandaları gündəlik iş üzrə PM-ə, texniki istiqamət üzrə CTO-ya hesabat verir. Security komandası funksional olaraq Təhlükəsizlik rəhbərinə hesabat verir və kritik məsələlərdə birbaşa layihə sahibinə müraciət edə bilər. Testing komandası Keyfiyyət rəhbəri ilə müstəqil qiymətləndirmə əlaqəsinə malikdir.

## 2. Layihə sahibi və PM-in səlahiyyət sərhədləri

| Rol | Səlahiyyət sərhədi | Hesabat verdiyi şəxs |
|---|---|---|
| Layihə sahibi — Məhəmməd Zeynalov | Yeganə sahibdir; strateji qərarlarda son səlahiyyətə malikdir; layihənin məqsəd, hədəf və prioritetlərini təsdiqləyir; yüksək səviyyəli risklərin qəbulu barədə son qərarı verir. | Heç kimə hesabat vermir. |
| PM — Layihə meneceri | Gündəlik koordinasiyaya cavabdehdir; icra komandaları arasında iş axınını əlaqələndirir; vaxt, ardıcıllıq və icra prioritetlərini idarə edir. Texniki arxitektura qərarı vermir; təhlükəsizlik və keyfiyyət qiymətləndirməsini ləğv etmir. | Layihə sahibinə. |
| CTO — Texniki istiqamət | Texniki istiqamət, arxitektura, mühəndislik standartları və texnoloji uyğunluq üzrə cavabdehdir. Gündəlik iş bölgüsünü PM ilə koordinasiya edir; təhlükəsizlik və keyfiyyət nəzarətinin müstəqil qiymətləndirməsini əvəz etmir. | Layihə sahibinə. |

**İkili hesabatlılıq qaydası:** İcra komandası rəhbəri gündəlik icra, resurs ehtiyacı və prioritetlər üzrə PM-ə; texniki həll, standart və arxitektura üzrə CTO-ya hesabat verir. PM və CTO arasında fikir ayrılığı yarandıqda məsələ layihə sahibinə eskalasiya olunur.

## 3. İdarə heyətinin tərkibi və funksiyaları

İdarə heyəti məsləhət və nəzarət funksiyası daşıyır. Səs çoxluğu layihə sahibinin strateji qərar səlahiyyətini əvəz etmir.

| Üzv | Funksiya | Hesabat verdiyi şəxs |
|---|---|---|
| Layihə sahibi — Məhəmməd Zeynalov | İdarə heyətinin sədri; strateji qərar sahibi; son eskalasiya nöqtəsi. | — |
| Səhmdar — AI tərəfindən simulyasiya edilən investor/məsləhətçi | İnvestor və məsləhətçi perspektivi verir; risk və resurs balansı üzrə rəy bildirir. Real mülkiyyət, səhm, veto və hüquqi səsvermə hüququ yoxdur. | Rəsmi hesabat yoxdur; məsləhət xarakteri daşıyır. |
| Hüquqi danışman | Hüquqi risklər, razılaşmalar, data və məsuliyyət məsələləri üzrə məsləhət verir. Simulyasiya olunmuş rol real hüquqi məsləhəti əvəz etmir. | Layihə sahibinə. |
| Təhlükəsizlik rəhbəri | Təhlükəsizlik siyasəti, risk idarəçiliyi və kritik eskalasiya üzrə cavabdehdir; Security komandasının funksional rəhbəridir. | Layihə sahibinə; gündəlik koordinasiya üzrə PM ilə əlaqələndirir. |
| Resursların idarəsi rəhbəri | Texniki, maliyyə, vaxt, informasiya və agent iş yükü resurslarının koordinasiyası üzrə məsləhət və nəzarət funksiyası. AI iştirakçılarının işə qəbul ehtiyaclarını müəyyənləşdirmək, müvafiq vəzifələr üzrə namizəd tələblərini hazırlamaq, layihə sahibinə təqdim etmək və təsdiqlənmiş işə qəbul prosesini koordinasiya etmək.| Layihə sahibinə. |
| Texnoloji inkişaf mütəxəssisi | Texnoloji tendensiyalar, innovasiya və texnoloji uyğunluq üzrə məsləhət verir; CTO ilə koordinasiya edir. | Layihə sahibinə. |
| Büdcə və maliyyə rəhbəri | Büdcə, maliyyə planı və xərc nəzarəti üzrə funksiyanı idarə edir. | Layihə sahibinə. |
| Keyfiyyət rəhbəri | Keyfiyyət meyarları, qiymətləndirmə müstəqilliyi və keyfiyyət qapıları üzrə cavabdehdir; Testing komandası ilə müstəqil qiymətləndirmə əlaqəsinə malikdir. | Layihə sahibinə. |

**Qeyd:** PM və CTO idarə heyətinin üzvü kimi müəyyən edilməyib; iclaslara hesabat vermək üçün dəvət olunmaları ayrıca qərar tələb edir.

## 4. Səhmdar rolunun simulyasiya xarakteri və hüquq sərhədləri

- Səhmdar AI tərəfindən simulyasiya edilən investor/məsləhətçi roludur.
- Real mülkiyyət, real səhm, veto hüququ və hüquqi səsvermə hüququ yoxdur.
- Səhmdarın rəyi məsləhət xarakteri daşıyır; layihə sahibinin strateji qərar səlahiyyətini məhdudlaşdırmır.
- Səhmdar rolu real şirkət münasibətləri və ya real investor hüquqları kimi təqdim edilmir.
- Bu rolun simulyasiya olunması konkret AI modelinin təyin edilməsi demək deyil.

## 5. İcra komandalarının vəzifələri və hesabat əlaqələri

| Komanda | Rəhbər | Gündəlik hesabat | Texniki/funksional hesabat | Əsas məsuliyyət |
|---|---|---|---|---|
| Hardware | Hardware komanda rəhbəri | PM | CTO | Cihaz inteqrasiyası, prototiplər, hardware spesifikasiyaları və fiziki komponent uyğunluğu. |
| Backend | Backend komanda rəhbəri | PM | CTO | Server tərəfi, API-lər, data emalı, sistem inteqrasiyaları və xidmət dayanıqlığı. |
| Frontend | Frontend komanda rəhbəri | PM | CTO | İstifadəçi interfeysləri, idarə panelləri, əlçatanlıq və istifadəçi təcrübəsinin texniki icrası. |
| AI Research | AI Research komanda rəhbəri | PM | CTO | Düşünmə, qərar dəstəyi və empatiya simulyasiyası üzrə tədqiqat; təhlükəsizlik və icazə limitlərinə uyğunluq. Konkret model təyini bu sənədin predmeti deyil. |
| Networking | Networking komanda rəhbəri | PM | CTO | Şəbəkə bağlantısı, protokollar, lokal şəbəkə və cihazlar arası ünsiyyət. |
| Security | Security komanda rəhbəri | PM | Təhlükəsizlik rəhbəri | Təhdid modelləşdirməsi, auditlər, təhlükəsizlik konfiqurasiyası və insident cavabı. Kritik məsələlərdə birbaşa layihə sahibinə müraciət edə bilər. |
| Testing | Testing komanda rəhbəri | PM | Keyfiyyət rəhbəri; test infrastrukturu üzrə CTO | Test icrası, regressiya, yoxlama və keyfiyyət qapılarına uyğunluq. Keyfiyyət qiymətləndirməsi müstəqildir. |
| Documentation | Documentation komanda rəhbəri | PM | CTO | Texniki sənədləşmə, istifadəçi sənədləri, proses və konfiqurasiya sənədləri. |

## 6. Təhlükəsizlik və keyfiyyət nəzarətinin müstəqilliyi

- **Təhlükəsizlik rəhbəri** təhlükəsizlik siyasəti və risk idarəçiliyi üzrə funksional rəhbərdir. **Security komandası** isə bu siyasəti icra edən komandadır. Komanda funksional olaraq Təhlükəsizlik rəhbərinə hesabat verir; kritik məsələlərdə birbaşa layihə sahibinə müraciət edə bilər.
- **Keyfiyyət rəhbəri** keyfiyyət meyarları və müstəqil qiymətləndirmə üzrə cavabdehdir. **Testing komandası** testləri icra edir və Keyfiyyət rəhbəri ilə müstəqil qiymətləndirmə əlaqəsinə malikdir.
- PM və CTO təhlükəsizlik və keyfiyyət nəzarətinin müstəqil qiymətləndirməsini ləğv etmir. Yüksək riskin qəbulu barədə son qərar layihə sahibinə aiddir.

## 7. Resursların idarə edilməsinin əhatə dairəsi

Resursların idarəsi texniki, maliyyə, vaxt, informasiya və agent iş yükü resurslarını əhatə edir. Bu funksiya resursların koordinasiyası və görünürlüyü üzrə cavabdehdir; ayrı-ayrı komandaların texniki qərarlarını və ya müstəqil keyfiyyət/təhlükəsizlik qiymətləndirməsini əvəz etmir.

| Resurs sahəsi | Əhatə dairəsi | Əlaqəli rol |
|---|---|---|
| Texniki resurslar | Mühitlər, alətlər, infrastruktur ehtiyacları | CTO, Resursların idarəsi rəhbəri |
| Maliyyə resursları | Büdcə çərçivəsi və xərc məhdudiyyətləri | Büdcə və maliyyə rəhbəri |
| Vaxt resursu | Layihə müddəti, mərhələ ardıcıllığı | PM |
| İnformasiya resursları | Sənədləşmə, data axını, qərar qeydləri | PM, Documentation |
| Agent iş yükü resursları | Simulyasiya edilən rolların və agent funksiyalarının yük bölgüsü | Resursların idarəsi rəhbəri, PM |

## 8. Satış və müştəri əlaqələri funksiyası

Daimi Satış və Marketinq şöbəsi hələ yaradılmır. İlkin mərhələdə **Müvəqqəti kommersiya hazırlığı funksiyası** nəzərdə tutulur.

| Funksiya | Status | Hesabat | Məsuliyyət |
|---|---|---|---|
| Müvəqqəti kommersiya hazırlığı funksiyası | Müvəqqəti; daimi şöbə deyil | PM | Bazar və müştəri tələblərinin toplanması, satışa hazırlıq materialları, müştəri rəyi və ilkin kommersiya ssenarilərinin koordinasiyası. |

Daimi Satış və Marketinq şöbəsinin və ya ayrıca Müştəri Əlaqələri şöbəsinin yaradılması ayrıca qərar tələb edir.

## 9. İnsan davranışı və empatik təcrübə üzrə mütəxəssis funksiyası

İnsan davranışı və empatik təcrübə üzrə mütəxəssis ilkin mərhələdə ayrıca şöbə deyil, funksional mütəxəssis kimi nəzərdə tutulur.

| Funksiya | Hesabat | Funksional əlaqə | Məsuliyyət |
|---|---|---|---|
| İnsan davranışı və empatik təcrübə üzrə mütəxəssis | PM | AI Research, Frontend | Empatik təcrübə tələbləri, insan davranışı riskləri, emosional asılılıq riskinin qiymətləndirilməsi və istifadəçi hüquqlarına uyğunluq üzrə tövsiyələr. |

## 10. Avtonom sistem fəaliyyəti və istifadəçi hüquqları sərhədi

- Sistem yalnız əvvəlcədən müəyyən edilmiş icazələr çərçivəsində avtonom hərəkət edə bilər.
- İstifadəçinin şəxsi qərarlarına müdaxilə yolverilməzdir.
- Emosional asılılıq yaratmaq məqsədi yolverilməzdir.
- İstifadəçi məlumatlarının idarəsi, silinməsi və təqdim edilməsi üçün protokol və razılaşmalar öncədən müəyyən edilməlidir.
- Sistem xətalarının məsuliyyəti mərhələlərə uyğun olaraq ayrıca təyin edilməlidir; bu məsələ hüquqi və təhlükəsizlik baxımından əlavə qərar tələb edir.

## 11. Rolların mərhələli aktivləşdirilməsi

| Mərhələ | Rollar |
|---|---|
| İlkin mərhələ | Layihə sahibi, PM, CTO, Təhlükəsizlik rəhbəri, Keyfiyyət rəhbəri, Hüquqi danışman, Resursların idarəsi rəhbəri, Büdcə və maliyyə rəhbəri, Texnoloji inkişaf mütəxəssisi, simulyasiya edilən səhmdar, Hardware, Backend, Frontend, AI Research, Networking, Security, Testing, Documentation komandaları, insan davranışı və empatik təcrübə üzrə funksional mütəxəssis, müvəqqəti kommersiya hazırlığı funksiyası. |
| Gələcəkdə mümkün rollar | Daimi Satış və Marketinq şöbəsi, ayrıca Müştəri Əlaqələri funksiyası, konkret AI model/agent sahibliyi üzrə rollar. Bunlar yalnız ayrıca qərar və əsaslandırma ilə yaradıla bilər. |

Təhlükəsizlik, hüquqi və keyfiyyət nəzarəti ilkin mərhələdən təmin edilir.

## 12. Qərarvermə və fikir ayrılıqlarının həlli qaydası

1. **Strateji qərarlar:** Layihə sahibi son qərarı verir.
2. **İdarə heyəti:** Məsləhət və nəzarət funksiyası daşıyır; səs çoxluğu layihə sahibinin strateji səlahiyyətini əvəz etmir.
3. **Gündəlik icra qərarları:** PM koordinasiya edir.
4. **Texniki istiqamət qərarları:** CTO cavabdehdir; gündəlik icra ilə toqquşma olduqda PM ilə koordinasiya aparılır.
5. **Təhlükəsizlik:** Security komandası funksional olaraq Təhlükəsizlik rəhbərinə hesabat verir; kritik məsələlərdə birbaşa layihə sahibinə müraciət edə bilər.
6. **Keyfiyyət:** Testing komandası Keyfiyyət rəhbəri ilə müstəqil qiymətləndirmə əlaqəsinə malikdir.
7. **Fikir ayrılığı:** Məsələ yazılı qeydə alınır; aidiyyəti üzrə komanda rəhbəri, PM/CTO və ya funksional rəhbər baxır. Yüksək səviyyəli və ya prinsipial fikir ayrılığı layihə sahibinə eskalasiya olunur.
8. **Risk qəbulu:** Təhlükəsizlik və keyfiyyət riskinin qəbulu barədə son qərar layihə sahibinə aiddir.

## 13. Vəzifələr üçün tələb olunan bacarıqlar

| Rol | Tələb olunan əsas bacarıqlar |
|---|---|
| Layihə sahibi | Strateji qərarvermə, risk idarəçiliyi, prioritetləşdirmə, sistem düşüncəsi. |
| PM | Layihə idarəetməsi, koordinasiya, vaxt və resurs planlaması, risk və kommunikasiya idarəçiliyi. |
| CTO | Texniki arxitektura, mühəndislik standartları, sistem inteqrasiyası, texnoloji risk qiymətləndirməsi. |
| Təhlükəsizlik rəhbəri | Təhlükəsizlik siyasəti, təhdid modelləşdirməsi, risk idarəçiliyi, insident idarəetməsi. |
| Keyfiyyət rəhbəri | Keyfiyyət meyarları, test strategiyası, müstəqil qiymətləndirmə, uyğunluq auditi. |
| Komanda rəhbərləri | Texniki liderlik, iş bölgüsü, keyfiyyət nəzarəti, komanda kommunikasiyası. |
| Hüquqi danışman | Hüquqi risk, müqavilə və data məsələləri üzrə məsləhət bacarığı. |
| Büdcə və maliyyə rəhbəri | Büdcələmə, xərc nəzarəti, maliyyə planlaması. |
| Resursların idarəsi rəhbəri | Resurs planlaması, yük balansı, prioritetləşdirmə, koordinasiya. |
| İnsan davranışı və empatik təcrübə mütəxəssisi | İnsan davranışı, empatik UX, etik təcrübə, emosional asılılıq risklərinin qiymətləndirilməsi. |
| Müvəqqəti kommersiya hazırlığı funksiyası | Bazar tələbləri, müştəri rəyi, satışa hazırlıq və kommunikasiya. |

## 14. İlkin və gələcəkdə yaradılacaq rolların fərqləndirilməsi

- **İlkin rollar:** Layihə sahibi, PM, CTO, Təhlükəsizlik rəhbəri, Keyfiyyət rəhbəri, Hüquqi danışman, Resursların idarəsi rəhbəri, Büdcə və maliyyə rəhbəri, Texnoloji inkişaf mütəxəssisi, simulyasiya edilən səhmdar, Hardware, Backend, Frontend, AI Research, Networking, Security, Testing, Documentation komandaları, insan davranışı və empatik təcrübə üzrə funksional mütəxəssis, müvəqqəti kommersiya hazırlığı funksiyası.
- **Gələcəkdə yaradıla biləcək rollar:** Daimi Satış və Marketinq şöbəsi, ayrıca Müştəri Əlaqələri funksiyası, konkret AI model/agent sahibliyi üzrə rollar. Bu rollar yalnız ayrıca qərar, əsaslandırma və resurs təsdiqi ilə yaradılmalıdır.

## 15. Qərar tələb edən məsələlər

1. PM və CTO vəzifələrinə konkret şəxslərin təyin edilməsi.
2. PM və CTO-nun idarə heyətinin iclaslarında statusu: dəvətli şəxs, məsləhətçi və ya üzv.
3. İnsan davranışı və empatik təcrübə mütəxəssisinin PM-ə hesabat xəttinin rəsmi təsdiqi.
4. Müvəqqəti kommersiya hazırlığı funksiyasının dəqiq adı, statusu və gələcək daimi şöbəyə keçid meyarları.
5. Hüquqi danışmanın simulyasiya xarakteri ilə real hüquqi məsləhət arasındakı sərhədin rəsmi qaydaya bağlanması.
6. Data idarəsi, silinməsi, təqdim edilməsi və sistem xətalarının məsuliyyəti üzrə protokolların hazırlanması.
7. Gələcəkdə daimi Satış və Marketinq və ya Müştəri Əlaqələri şöbəsinin yaradılması.
8. Büdcə və maliyyə resurslarının dəqiq rəqəmlərlə təsdiqi.

---

# Təhlil və yekun yoxlama

## 1. Mənbələrə uyğunluq

- Layihə sahibi Məhəmməd Zeynalov yeganə sahib və strateji qərarlarda son səlahiyyət sahibi kimi saxlanılıb.
- Səhmdar AI tərəfindən simulyasiya edilən investor/məsləhətçi kimi göstərilib; real mülkiyyət, səhm, veto və hüquqi səsvermə hüququ yoxdur.
- PM gündəlik koordinasiyaya, CTO texniki istiqamətə cavabdeh kimi ayrılıb; icra komandalarının ikili hesabatlılığı matris şəklində göstərilib.
- Security komandası Təhlükəsizlik rəhbərinə funksional hesabat və kritik məsələlərdə birbaşa layihə sahibinə müraciət hüququ ilə təyin edilib.
- Testing komandası Keyfiyyət rəhbəri ilə müstəqil qiymətləndirmə əlaqəsinə malikdir.
- Daimi Satış və Marketinq şöbəsi yaradılmayıb; müvəqqəti kommersiya hazırlığı funksiyası PM-ə bağlanıb.
- Resurs idarəçiliyinin əhatəsi texniki, maliyyə, vaxt, informasiya və agent iş yükü resursları kimi göstərilib.
- İnsan davranışı və empatik təcrübə mütəxəssisi ayrıca şöbə deyil, funksional mütəxəssis kimi təyin edilib.
- Konkret AI modeli və ya agenti heç bir vəzifəyə təyin edilməyib.

## 2. Aradan qaldırılan təşkilati ziddiyyətlər

- **CTO/PM ikili hesabatlılığı:** Gündəlik icra və prioritetlər PM-ə, texniki istiqamət və arxitektura CTO-ya verilib; fikir ayrılığı layihə sahibinə eskalasiya olunur.
- **Təhlükəsizlik rəhbəri və Security komandası:** Rəhbər siyasət və risk funksiyası, komanda isə icra funksiyası kimi ayrılıb.
- **Keyfiyyət rəhbəri və Testing komandası:** Rəhbər müstəqil qiymətləndirmə və keyfiyyət qapılarına, komanda isə test icrasına cavabdehdir.
- **Layihə sahibi və səhmdar:** Sahib real və son qərar sahibi, səhmdar isə simulyasiya edilən məsləhətçi kimi ayrılıb.
- **Avtonom sistem və istifadəçi hüquqları:** Sistem yalnız əvvəlcədən müəyyən edilmiş icazələr çərçivəsində fəaliyyət göstərə bilər; şəxsi qərarlara müdaxilə və emosional asılılıq qadağan edilib.
- **Satış və müştəri əlaqələri:** Daimi şöbə yaradılmadan müvəqqəti kommersiya hazırlığı funksiyası PM-ə bağlanıb.
- **Hesabat əlaqələri:** Bütün icra komandaları üçün vahid matris tətbiq edilib: gündəlik PM, texniki CTO; Security və Testing üçün müstəqil funksional əlaqələr qorunub.

## 3. Yekun yoxlama nəticəsi

1. Hər vəzifənin konkret məsuliyyəti və hesabat verdiyi şəxs göstərilib.
2. Eyni səlahiyyətin ziddiyyətli şəkildə bir neçə vəzifəyə verilməsi aradan qaldırılıb; PM-CTO sərhədi matrislə müəyyən edilib.
3. Nəzarət funksiyaları — Təhlükəsizlik rəhbəri və Keyfiyyət rəhbəri — icra komandalarından ayrılıb.
4. Mənbə sənədlərdəki əsas prinsiplər qorunub; təsdiqlənmiş qərarlar dəyişdirilməyib.
5. Həll edilməmiş məsələlər ayrıca “Qərar tələb edən məsələlər” bölməsində qeyd edilib; özbaşına qərar verilməyib.

## 4. Mənbə məhdudiyyəti

Bu sənəd təqdim olunmuş **“Layihənin Təsis və Konsept Sənədi.md”** və tapşırıqdakı təsdiqlənmiş qərarlar əsasında hazırlanıb. **“Layihə idarəetməsi planı.txt”** və **“Təşkilati struktur yazılması.txt”** bu cavabda məzmun olaraq təqdim edilmədiyi üçün onlardan əlavə faktlar istifadə edilməyib. Həmin sənədlər mövcuddursa, onların məzmunu ilə son uyğunlaşdırma ayrıca aparılmalıdır.
