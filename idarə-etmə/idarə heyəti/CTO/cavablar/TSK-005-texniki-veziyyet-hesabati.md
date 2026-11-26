# SI-HOME — CTO RƏSMİ TEXNİKİ VƏZİYYƏT HESABATI

**Tapşırıq ID:** TSK-005 (P0)  
**Sessiya:** SESS-2026-11-26-01  
**Tarix:** 2026-11-26  
**Göndərən:** Əlyağa — CTO  
**Alıcı:** Layihə sahibi — Məhəmməd Zeynalov (Mərkəzi Agent vasitəsilə)  
**Status:** Rəsmi hesabat — qərar tələbləri ilə

---

## 0. METODOLOJİ QEYD

### 0.1. Oxunmuş sənədlər (Bənd 15 / Tapşırıq 1)
`Layihənin Təsis və Konsept Sənədi.md`, `TƏŞKİLATİ STRUKTUR.md`, `İDARƏETMƏ QAYDALARI.md`, `AGENT.md` — tam oxundu və təhlil edildi.

### 0.2. Sənəd səviyyəsində aşkarlanan məsələlər

| # | Məsələ | Status |
|---|---|---|
| S1 | Təsis sənədinin “Səlahiyyət bölgüsü” bölməsində **CTO və PM rolları yoxdur**; TƏŞKİLATİ STRUKTUR.md onları əlavə edir. Bu, təsis sənədinin rol siyahısının genişləndirilməsidir. | **Aydınlaşdırma tələb edir** — təsis sənədi toxunulmazdır; genişlənmənin layihə sahibi tərəfindən açıq təsdiqi qeydə alınmalıdır. |
| S2 | **Q-006** “Təhlükəsizlik rəhbəri — audit və **veto** səlahiyyətli” ifadəsi mövcud sənədlərdəki “işi dayandırma” (İDARƏETMƏ QAYDALARI, b. 5.1) səlahiyyətindən güclüdür. “Veto”nun əhatəsi (nəyə, hansı mərhələdə) təyin edilməyib. | **Aydınlaşdırma tələb edir** |
| S3 | Sənədlərdə “tam icra planı”nın (təhvil artefaktı) **dəqiq məzmunu** təyin edilməyib. | **Kritik aydınlaşdırma** (bax b. 4) |

Yuxarıdakılar özbaşına həll edilmir; layihə sahibinə təqdim olunur.

---

## 1. TEXNİKİ VƏZİYYƏT HESABATI (Bənd 9.1 formatı)

**Hesabat tarixi:** 2026-11-26  
**Ümumi texniki vəziyyət:** Sıfır nöqtəsi (greenfield). Mövcud texniki artefakt: yoxdur.

### 1.1. Aktiv texniki axınlar

| Axın | Faktiki vəziyyət |
|---|---|
| Kod bazası | Yoxdur (Fakt) |
| Cihaz inteqrasiyası / prototip | Yoxdur (Fakt) |
| API / interfeys müqavilələri | Yoxdur |
| Arxitektura sənədi (ADR) | Yoxdur |
| Test infrastrukturu | Yoxdur |
| CI/CD, observability | Yoxdur |
| Təhlükəsizlik siyasəti (texniki səviyyədə) | Yoxdur (Q-006 çərçivə qərarı var, texniki siyasət yox) |

### 1.2. Kritik risklər (ilkin — qeydiyyat rəsmiləşdiriləcək)

| ID | Risk | Ehtimal | Təsir | Prioritet |
|---|---|---|---|---|
| R1 | Təhvil artefaktının (“tam icra planı”) məzmununun qeyri-müəyyənliyi → yanlış hədəfə iş | Yüksək | Kritik | P0 |
| R2 | Avtonom icra sərhədlərinin texniki siyasətinin olmaması | Yüksək | Kritik | P0 |
| R3 | İstifadəçi məlumatı izolyasiyası modelinin olmaması (hüquqi + texniki) | Orta | Yüksək | P0 |
| R4 | Cihaz abstraksiya modelinin olmaması → interfeys müqavilələri qurula bilmir | Yüksək | Orta | P1 |
| R5 | “Veto” səlahiyyətinin əhatəsinin qeyri-müəyyənliyi → Security ilə CTO arasında gələcək konflikt | Orta | Orta | P1 |

### 1.3. Bloklanmış komandalar

İcra komandaları **rəsmi olaraq işə salınmayıb**. Bloklanma səbəbi: (a) PM təyin olunmayıb, (b) texniki iş bölgüsü və interfeys müqavilələri yoxdur, (c) təhvil artefaktının məzmunu təsdiqlənməyib.

### 1.4. Arxitektura qərarları (ilkin istiqamət — təklif statusunda)

Beş ADR təklif olunur (ətraflı b. 3):

- ADR-001: Edge/Cloud sərhədi
- ADR-002: Avtonom icra icazə modeli (“default-deny” + “fail-safe”)
- ADR-003: Fərdi yaddaş izolyasiyası modeli
- ADR-004: Multi-agent koordinasiya modeli
- ADR-005: Vahid cihaz abstraksiya modeli

### 1.5. Texniki borc

Yoxdur — hələ kod yoxdur. Lakin **“borc” yaratmamaq üçün** ilkin arxitektura sənədləşməsi (ADR) məcburi şərtdir.

### 1.6. Təklif olunan tədbirlər

B. 4-də göstərilib.

### 1.7. Tələb olunan qərarlar

B. 5-də göstərilib.

---

## 2. TƏHLÜKƏSİZLİK VƏ AVTONOM İCRA SƏRHƏDLƏRİ ÜZRƏ İLKİN QİYMƏTLƏNDİRMƏ

Təsis sənədi avtonom icranı “təyin edilmiş hal və vəziyyətlərdə insan təsdiqi olmadan fiziki yaxud virtual funksiyaları icra etmə bacarığı” kimi müəyyən edir. Bu, **ən yüksək risk sinfi**dir və digər üç funksiya ilə eyni icazə modeli ilə idarə edilə bilməz.

İlkin qiymətləndirmə (Təhlükəsizlik rəhbəri ilə koordinasiya tələb edir):

- **Risk sinifləri:** A (məlumat/oxuma) / B (daxili vəziyyət dəyişikliyi) / C (fiziki təsir, xarici öhdəlik, məlumat paylaşımı).
- **İcazə modeli:** C sinfi — insan təsdiqi məcburi; B sinfi — siyasət əsaslı avtomatik; A sinfi — avtomatik + audit.
- **Fail-safe:** şübhəli vəziyyətdə **dayanma** (fail-stop), davam etmə deyil.
- **Geri qaytarma + audit izi:** hər B və C əməliyyatı üçün arxitektura səviyyəsində məcburi.

**Qeyd:** Bu, təklifdir; Təhlükəsizlik rəhbəri ilə birgə rəsmiləşdirilməlidir. Veto səlahiyyətinin əhatəsi (S2) aydınlaşdırılmadan bu siyasət yekunlaşdırıla bilməz.

---

## 3. İLKİN ADR VƏ İNTERFEYS MÜQAVİLƏSİ İSTİQAMƏTLƏRİ

### 3.1. ADR istiqamətləri (məzmun sonra doldurulacaq)

| ADR | Mövzu | İlkin mövqe | Status |
|---|---|---|---|
| ADR-001 | Edge/Cloud sərhədi | Kritik idarəetmə edge-də, ağır analitika cloud-da. Rəqəmlərlə əsaslandırılmalıdır. | Təklif |
| ADR-002 | Avtonom icra icazə modeli | Default-deny + risk sinifləri + insan təsdiqi + fail-stop | Təklif (Security ilə koordinasiya) |
| ADR-003 | Fərdi yaddaş izolyasiyası | İstifadəçi-nəzarətli, ayrılmış kontekstlər, silinmə protokolu | Təklif (Hüquqi + Security) |
| ADR-004 | Multi-agent koordinasiya | Mərkəzi orkestrator + mesaj müqavilələri; P2P sonrakı mərhələ | Təklif |
| ADR-005 | Cihaz abstraksiya modeli | Vahid cihaz interfeysi + protokol adapterləri | Təklif (Hardware + Networking) |

### 3.2. İnterfeys müqaviləsi istiqamətləri

İlkin müqavilə cütləri (şablon B. 4-də hazırlanacaq):

1. Hardware ↔ Networking (cihaz-kəşf, protokol)
2. Hardware ↔ Backend (cihaz telemetriyası, komanda)
3. Backend ↔ AI Research (kontekst, qərar sorğusu)
4. Backend ↔ Frontend (istifadəçi API)
5. Security ↔ bütün komandalar (siyasət interfeysi, audit hook)
6. Testing ↔ bütün komandalar (test interfeysi, keyfiyyət qapıları)

**Prinsip:** hər müqavilədə versiyalama və geriyə uyğunluq qaydası olmalıdır (ŞƏXSİYYƏT b. 4.4).

---

## 4. İCRA KOMANDALARININ TEXNİKİ İŞƏ SALINMA ARDICILLIĞI ÜZRƏ RƏY

### 4.1. Kritik kontekst — təhvilin yenidən oxunması

Təsis sənədi (b. 5, “vaxt resursu”) təhvili belə təyin edir:

> “təhfil prosesin yekunlaşması sistemin tam işlək vəziyətdə verilməsi deyil. Yekun nəticənin ... son istifadəçilər ilə satış sözləşmələrinin bağlanmağa başladığı tarix nəzərdə tutulur.”

**Fakt:** 30 noyabr 2026 təhvili = **tam icra planının hazır olması və müştəri təqdimatına hazırlıq**; işlək sistem deyil.  
**Qiymətləndirmə:** 4 gün ərzində işlək sistem qurmaq qeyri-mümkündür; lakin texniki cəhətdən inandırıcı, müdafiə oluna bilən **icra planı** qurmaq mümkündür — bir şərtlə ki, komandalar **paralel** və **dar çərçivədə** işləsin.

### 4.2. Təklif olunan dalğa ardıcıllığı

**Dalğa 1 — Dərhal (26–27 noyabr):**
1. **Documentation** — icra planının skeletini yaradır və bütün digər komandaların çıxışlarını inteqrasiya edir (kritik yol).
2. **AI Research** — arxitektura prinsipləri və avtonom icra modelinə giriş.
3. **Hardware + Networking** — cihaz parkı, protokol və şəbəkə arxitekturası bölməsi.

**Dalğa 2 — Eyni gün (27 noyabr):**
4. **Backend** — servis arxitekturası, API/interface planı.
5. **Frontend** — istifadəçi təcrübəsi və idarəetmə paneli planı.

**Dalğa 3 — Çıxışlardan sonra (28 noyabr):**
6. **Security** — arxitektura layihəsini təhlükəsizlik baxımından qiymətləndirir; sərhədləri rəsmiləşdirir.
7. **Testing/QA** — planın test edilə bilənliyini və keyfiyyət qapılarını yoxlayır.

**Yekun (29–30 noyabr):** CTO konsolidasiyası → layihə sahibinə təqdimat.

### 4.3. Əsaslandırma

- **Documentation birinci** — çünki təhvil artefaktı məhz onun çıxışıdır; digər komandalar ona “xammal” verir.
- **Security və Testing sonda** — çünki onların qiymətləndirmə obyekti əvvəlcə mövcud olmalıdır. Lakin onları “sonradan qoşulan” kimi deyil, **əvvəldən qapı funksiyası** kimi qurmaq lazımdır: hər komanda öz bölməsini Security/QA tələblərinə uyğun yazır.
- **AI Research erkən** — çünki layihənin fərqləndirici dəyəri (empatiya, qərar dəstəyi) oradadır; gec başlasa, plan “adi smart-home” kimi görünəcək.

### 4.4. Risk

Bu sıralama **PM təyin olunmasından asılıdır** (gündəlik icra koordinasiyası). PM olmadan CTO özü gündəlik iş bölgüsü aparmalı olacaq — bu, ŞƏXSİYYƏT b. 6 ilə ziddiyyət yaradır. Ona görə PM təyinatı **kritik yolun bir hissəsidir**, kənar məsələ deyil.

---

## 5. LAYİHƏ SAHİBİNDƏN TƏLƏB OLUNAN QƏRARLAR

| # | Qərar | Təcili |
|---|---|---|
| D1 | **Təhvil artefaktının dəqiq məzmunu:** “tam icra planı” dedikdə hansı bölmələr, hansı dərinlik, hansı format? Bu, 4 günlük işin hədəfini müəyyən edir. | **Kritik — bugün** |
| D2 | **S1:** CTO/PM rollarının təsis sənədinin rol siyahısına əlavə olunmasının açıq təsdiqi (təsis sənədi toxunulmaz qalır; genişlənmə ayrıca qərarla qeydə alınır). | Yüksək |
| D3 | **S2:** “Veto” səlahiyyətinin dəqiq tərifi — nəyə, hansı mərhələdə, hansı nəticə ilə. | Yüksək |
| D4 | **PM təyinatı** — texniki iş bölgüsünün şərti. | **Kritik — bugün** |
| D5 | **B. 4.2 dalğa ardıcıllığının təsdiqi** (və ya düzəlişi). | Yüksək |
| D6 | **Müştəri təqdimatında veriləcək vədlərin sərhədləri** — 30 noyabrda müştəriyə nə vəd edilir, hansı öhdəlik yaranır? Bu, texniki planın məzmununu birbaşa dəyişir. | **Kritik** |

---

## 6. YEKUN MÖVQE

Təhvilə 4 gün qalır və kod bazası sıfırdır. Bu, **mühəndislik baxımından real məhdudiyyətdir** və gizlədilməməlidir.

Lakin təsis sənədi təhvili “işlək sistem” deyil, “tam icra planı + müştəri təqdimatına hazırlıq” kimi təyin edir. Bu oxunuş daxilində 4 gün **texniki cəhətdən müdafiə oluna bilən plan** üçün kifayətdir — şərtlər:

1. D1 və D4 **bugün** cavablandırılmalıdır.
2. Komandalar paralel, dar çərçivədə və interfeys müqavilələri ilə işə salınmalıdır.
3. Security və QA “sonda yoxlama” deyil, “əvvəldən qapı” kimi qurulmalıdır.

Əks halda risk: 30 noyabrda müştəriyə **texniki cəhətdən əsassız vədlər** verilir — bu, layihənin gələcək mərhələsində geri dönüşü bahalı olan etibarsızlıq yaradar.

**Status:** Rəsmi hesabat — D1–D6 qərarları gözləyir.

---

Hörmətlə,  
**Əlyağa**  
CTO — Texniki Rəhbər, SI-HOME  
SESS-2026-11-26-01 / TSK-005