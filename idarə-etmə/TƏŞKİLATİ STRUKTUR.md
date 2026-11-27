**Layihə:** SI-HOME | **Status:** İlkin yekun təşkilati struktur  
**Əsas prinsip:** Layihə sahibi (`USR-001` — Məhəmməd Zeynalov) yeganə real strateji qərar sahibidir; digər rollar daxili simulyasiya və funksional icra xarakteri daşıyır (real şirkət/səhm/hüquqi şəxs yaratmır). Konkret AI modeli bu sənədlə təyin edilmir.

---

## 1. Təşkilati İyerarxiya və Hesabat Xətti

```text
Layihə sahibi — Məhəmməd Zeynalov
├── İdarə heyəti (məsləhət və nəzarət; səs çoxluğu sahibi əvəz etmir)
├── PM (gündəlik koordinasiya) ──► İcra komandaları (gündəlik iş), Müvəqqəti kommersiya funksiyası, Empatik təcrübə mütəxəssisi
├── CTO (texniki istiqamət) ─────► İcra komandaları (texniki iş)
├── Təhlükəsizlik rəhbəri ───────► Security komandası (funksional hesabat; kritik halda birbaşa Layihə sahibinə)
├── Keyfiyyət rəhbəri ───────────► Testing komandası (müstəqil qiymətləndirmə əlaqəsi)
└── Hüquqi danışman | Resursların idarəsi rəhbəri | Büdcə və maliyyə rəhbəri | Texnoloji inkişaf mütəxəssisi
```

---

## 2. Layihə Sahibi, PM və CTO Səlahiyyət Sərhədləri

| Rol | Səlahiyyət sərhədi | Hesabat |
|---|---|---|
| **Layihə sahibi** | Strateji qərarlar, məqsəd/hədəf/prioritet təsdiqi, yüksək risk qəbulu | — |
| **PM** | Gündəlik koordinasiya, iş axını, vaxt/ardıcıllıq/prioritetlər. Texniki arxitektura vermir; Sec/QA-nı ləğv etmir | Layihə sahibi |
| **CTO** | Texniki istiqamət, arxitektura, standartlar, texnoloji uyğunluq. Gündəlik bölgünü PM ilə koordinasiya edir; Sec/QA-nı əvəz etmir | Layihə sahibi |

**İkili hesabatlılıq:** İcra komandaları gündəlik icra üzrə PM-ə, texniki həll üzrə CTO-ya hesabat verir. PM–CTO ziddiyyəti Layihə sahibinə eskalasiya olunur.

---

## 3. İdarə Heyətinin Tərkibi (Məsləhət və Nəzarət)

| Üzv | Funksiya | Hesabat |
|---|---|---|
| **Layihə sahibi** | Sədr; strateji qərar və son eskalasiya nöqtəsi | — |
| **Səhmdar (simulyasiya)** | İnvestor/məsləhətçi perspektivi; real mülkiyyət/veto/səsvermə hüququ yoxdur | Məsləhət |
| **Hüquqi danışman** | Hüquqi risk, data və məsuliyyət məsləhəti (real hüquqi məsləhəti əvəz etmir) | Layihə sahibi |
| **Təhlükəsizlik rəhbəri** | Təhlükəsizlik siyasəti, risk nəzarəti, kritik eskalasiya; Security komandası rəhbəri | Layihə sahibi (gündəlik PM ilə) |
| **Resursların idarəsi rəhbəri** | Texniki, maliyyə, vaxt, informasiya, agent yükü koordinasiyası; işə qəbul tələblərinin hazırlanması | Layihə sahibi |
| **Texnoloji inkişaf mütəxəssisi** | Texnoloji tendensiyalar və innovasiya məsləhəti (CTO ilə koordinasiya) | Layihə sahibi |
| **Büdcə və maliyyə rəhbəri** | Büdcə, maliyyə planı və xərc nəzarəti | Layihə sahibi |
| **Keyfiyyət rəhbəri** | Keyfiyyət meyarları, qapılar, Testing ilə müstəqil qiymətləndirmə | Layihə sahibi |

*(Qeyd: PM və CTO idarə heyəti üzvü deyil; iclaslara dəvət ayrıca qərar tələb edir.)*

---

## 4. İcra Komandaları və Funksiyalar

| Komanda / Funksiya | Gündəlik | Texniki / Funksional | Əsas məsuliyyət |
|---|---|---|---|
| **Hardware** | PM | CTO | Cihaz inteqrasiyası, prototiplər, fiziki uyğunluq |
| **Backend** | PM | CTO | Server, API, data emalı, xidmət dayanıqlığı |
| **Frontend** | PM | CTO | UI, idarə panelləri, əlçatanlıq, UX icrası |
| **AI Research** | PM | CTO | Düşünmə, qərar dəstəyi, empatiya simulyasiyası, limitlərə uyğunluq |
| **Networking** | PM | CTO | Şəbəkə bağlantısı, lokal protokollar, cihazlararası ünsiyyət |
| **Security** | PM | Təhlükəsizlik rəhbəri | Təhdid modeli, audit, insident cavabı (kritikdə birbaşa Sahibə) |
| **Testing** | PM | Keyfiyyət rəhbəri (infrastruktur: CTO) | Test icrası, regressiya, müstəqil keyfiyyət qapıları |
| **Documentation** | PM | CTO | Texniki, istifadəçi və proses sənədləri |
| **Müvəqqəti kommersiya hazırlığı** | PM | PM | Bazar/müştəri tələbləri, satışa hazırlıq (daimi Satış/Marketinq deyil) |
| **İnsan davranışı və empatik təcrübə mütəxəssisi** | PM | AI Research, Frontend | Empatik UX, emosional asılılıq riski, istifadəçi hüquqları |

---

## 5. Resurs Sahələri, Avtonomluq və Rolların Mərhələlənməsi

- **Resurs sahələri:** Texniki (CTO, Resurs), Maliyyə (Büdcə), Vaxt (PM), İnformasiya (PM, Documentation), Agent iş yükü (Resurs, PM).
- **Avtonom sistem sərhədi:** Yalnız təsdiqlənmiş icazələr daxilində fəaliyyət; şəxsi qərarlara müdaxilə və emosional asılılıq yaratmaq qadağandır; data idarəsi/silinməsi və xəta məsuliyyəti protokolları öncədən müəyyən edilməlidir.
- **Mərhələlənmə:** Yuxarıdakı bütün rollar ilkin mərhələdə aktivdir. Daimi Satış/Marketinq, ayrıca Müştəri Əlaqələri və konkret model sahibliyi rolları yalnız ayrıca qərarla yaradıla bilər.

---

## 6. Tələb Olunan Əsas Bacarıqlar (Xülasə)

- **Layihə sahibi:** Strateji qərarvermə, risk/prioritet idarəçiliyi, sistem düşüncəsi.
- **PM:** Layihə idarəetməsi, koordinasiya, vaxt/resurs planlaması, kommunikasiya.
- **CTO:** Sistem arxitekturası, mühəndislik standartları, inteqrasiya, texnoloji risk.
- **Təhlükəsizlik / Keyfiyyət rəhbəri:** Təhdid modeli, insident cavabı / test strategiyası, müstəqil audit.
- **Digər rəhbərlər:** Hüquqi/data riski; büdcələmə; resurs/yük balansı; empatik UX etikası; kommersiya hazırlığı.

---

## 7. Açıq Qərar Tələb Edən Məsələlər

1. PM və CTO-nun idarə heyəti iclaslarındakı rəsmi statusu.
2. Empatik təcrübə mütəxəssisinin PM-ə hesabat xəttinin rəsmiləşdirilməsi.
3. Müvəqqəti kommersiya funksiyasının daimi şöbəyə keçid meyarları.
4. Hüquqi danışmanın simulyasiya sərhədləri; data idarəsi və xəta məsuliyyəti protokolları.
5. Gələcək daimi Satış/Marketinq şöbəsi və dəqiq büdcə rəqəmləri.

*(Mənbə qeydi: Bu sənəd `Layihənin Təsis və Konsept Sənədi.md` və təsdiqlənmiş qərarlar əsasında hazırlanıb; əlavə mətn faylları təqdim edilmədiyi üçün əhatəsi bununla məhduddur.)*
