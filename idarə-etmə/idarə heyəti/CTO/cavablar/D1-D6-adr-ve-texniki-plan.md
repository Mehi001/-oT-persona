# TSK-005 / D1–D6 — CTO TƏSDİQ VƏ TEXNİKİ SƏNƏDLƏŞMƏ

**Göndərən:** Əlyağa — CTO  
**Alıcı:** Layihə sahibi — Məhəmməd Zeynalov  
**Tarix:** 2026-11-26 / SESS-2026-11-26-01  
**Status:** D1–D6 qəbul edildi; ADR-lər təklif statusunda təqdim olunur

---

## 0. QƏRARLARIN TƏSDİQİ VƏ TEXNİKİ ŞƏRHİ

| Qərar | CTO təsdiqi | Texniki şərh |
|---|---|---|
| **D1** | Qəbul | Paketin 10 bölməsindən **4-ü birbaşa CTO məsuliyyətidir**: texniki arxitektura, məlumat/təhlükəsizlik arxitekturası, test strategiyası (Keyfiyyət ilə), risk reyestri. Bu 4 bölmə üçün məzmun planı b. 4-də verilir. |
| **D2** | Qəbul | Təsis sənədi toxunulmaz qalır; genişlənmə ayrıca Qərar Qeydi ilə rəsmiləşdirilir (İDARƏETMƏ QAYDALARI b. 1.2-yə uyğun). |
| **D3** | Qəbul | Veto əhatəsi aydınlaşdı. **Bir əməliyyat detall** qalır: “təsirlənən iş”in sərhədi və yenidən başlama təsdiqinin kim tərəfindən verilməsi (b. 3, Q-T2). |
| **D4** | Qəbul | PM (Faiq, BRD-003) aktivləşdirilə bilər. **Bir uyğunsuzluq** (b. 3, Q-T4) — texniki maneə deyil, sənəd uzlaşdırması tələb edir. |
| **D5** | Qəbul | Ardıcıllıq təsdiqləndi. **Bir dəqiqləşdirmə**: “Təhlükəsizlik rəhbəri ilk dalğadan” = **rəhbər** (siyasət/audit), **Security komandası** isə Dalğa 3-də (icra). Bu ikisi fərqli şeylərdir (b. 3, Q-T3). |
| **D6** | Qəbul | Bağlayıcı öhdəlik yoxdur — bu, texniki planın “konsepsiya + yanaşma + icra planı” səviyyəsində qalmasını təsdiqləyir. Texniki arxitektura bölməsi “prototip səviyyəsində sübut” deyil, “arxitektura qərarı” səviyyəsində yazılacaq. |

---

## 1. ADR ŞABLONU (ADR-000)

```
ADR-XXX: [Qərarın adı]
Status: Təklif | Təsdiqlənib | Rədd edilib | Əvəz edilib (ADR-YYY)
Tarix:
Kontekst: [problemin niyə indi ortaya çıxdığı]
Problem: [bir cümlə]
Alternativlər: [A / B / C — hər biri 1-2 sətir]
Seçilmiş variant: [X]
Səbəb: [texniki əsaslandırma, 3-5 bənd]
Risklər: [texniki + təşkilati]
Geri dönüş planı: [nə vaxt, necə]
Təsirlənən komandalar:
Asılılıqlar: [digər ADR-lər, qərarlar]
```

---

## 2. İLKİN ADR-LƏR (Təklif statusunda)

### ADR-001 — Edge/Cloud Sərhədi

**Kontekst:** Təsis sənədi aşağı gecikmə, offline davranış və məxfilik tələb edir; eyni zamanda “düşünən sistem” ağır analitika tələb edir.  
**Problem:** Hansı funksiya harada icra olunur?  
**Alternativlər:**
- A. Tam cloud — sadə, lakin gecikmə və offline zəifliyi.
- B. Tam edge — məxfilik güclü, lakin cihaz gücü məhduddur.
- C. Hibrid — idarəetmə edge-də, analitika cloud-da.

**Seçilmiş variant (təklif): C**  
**Səbəb:** Kritik idarəetmə (cihaz komandaları, təhlükəsizlik qapıları) edge-də qalır → offline işləyir, gecikmə aşağıdır. Ağır analitika (kontekst modelləşdirmə, uzunmüddətli yaddaş) cloud-da → cihaz yükü azalır.  
**Risklər:** Sinxronizasiya mürəkkəbliyi; şəbəkə kəsildikdə kontekst uyğunsuzluğu; cloud xərci.  
**Geri dönüş planı:** Edge-ə əlavə funksiya köçürmə imkanı saxlanılır (modul sərhədləri bunu mümkün edir).  
**Təsirlənən:** Hardware, Networking, Backend, AI Research.  
**Status:** Təklif — rəqəmsal əsaslandırma (cihaz sayı, gecikmə hədəfi) tələb edir.

---

### ADR-002 — Avtonom İcra İcazə Modeli

**Kontekst:** Təsis sənədi insan təsdiqi olmadan fiziki/virtual icranı tələb edir; bu, ən yüksək risk sinfidir.  
**Problem:** Hansı əməliyyat hansı nəzarət altında icra olunur?  
**Alternativlər:**
- A. Vahid icazə modeli — sadə, lakin risk fərqini nəzərə almır.
- B. Risk sinifləri (A/B/C) + default-deny.

**Seçilmiş variant (təklif): B**

| Sinif | Nümunə | Nəzarət |
|---|---|---|
| A | Məlumat oxuma, status | Avtomatik + audit |
| B | Daxili vəziyyət dəyişikliyi (işıq, temperatur) | Siyasət əsaslı avtomatik + audit |
| C | Fiziki təsir, xarici öhdəlik, məlumat paylaşımı | **İnsan təsdiqi məcburi** |

**Prinsiplər:** default-deny; fail-stop (şübhədə dayan); hər B/C üçün audit izi + geri qaytarma planı.  
**Risklər:** C sinfinin həddinin yanlış təyini → həddindən artıq məhdudiyyət və ya risk.  
**Status:** Təklif — **Təhlükəsizlik rəhbəri ilə birgə rəsmiləşdirmə tələb edir** (D3 çərçivəsində).

---

### ADR-003 — Fərdi Yaddaş İzolyasiyası

**Kontekst:** Təsis sənədi “istifadəçinin tam idarəsində yaddaş” və silinmə protokolu tələb edir; D1 paketi məlumat arxitekturasını tələb edir.  
**Problem:** Fərqli ailə üzvlərinin kontekstləri necə ayrılır və silinir?  
**Alternativlər:**
- A. Vahid yaddaş + giriş nəzarəti — sadə, lakin sızma riski yüksək.
- B. Fərdi izolyasiya edilmiş kontekstlər + paylaşılan “ev kontekst”i.

**Seçilmiş variant (təklif): B**  
**Səbəb:** İzolyasiya arxitektura səviyyəsində olmalıdır, giriş nəzarəti səviyyəsində deyil (defense in depth). Silinmə protokolu hər kontekst üçün ayrıca işləyir.  
**Risklər:** Paylaşılan kontekstin sərhədi (nə “ev”, nə “fərdi”); silinmənin geri qaytarılmazlığı.  
**Status:** Təklif — **Hüquqi danışman + Təhlükəsizlik rəhbəri ilə koordinasiya tələb edir**.

---

### ADR-004 — Multi-Agent Koordinasiya Modeli

**Kontekst:** Layihə “düşünən sistem” tələb edir; çoxlu agent funksiyası olacaq.  
**Problem:** Agentlər necə koordinasiya edir?  
**Alternativlər:**
- A. Peer-to-peer — elastik, lakin idarəolunmaz mürəkkəblik.
- B. Mərkəzi orkestrator + mesaj müqavilələri.

**Seçilmiş variant (təklif): B**  
**Səbəb:** ŞƏXSİYYƏT b. 10 prinsipi — “əvvəl sadə həll”. P2P sonrakı mərhələyə saxlanılır.  
**Risklər:** Orkestrator tək nasazlıq nöqtəsi olur → redundansiya tələb edir.  
**Status:** Təklif.

---

### ADR-005 — Vahid Cihaz Abstraksiya Modeli

**Kontekst:** Təsis sənədi “bütün dəstəklənən cihazların idarəsi” tələb edir; protokollar fərqlidir.  
**Problem:** Fərqli protokollu cihazlar vahid şəkildə necə idarə olunur?  
**Alternativlər:**
- A. Hər protokol üçün ayrı idarəetmə — sürətli, lakin miqyaslanmır.
- B. Capability-based vahid model + protokol adapterləri.

**Seçilmiş variant (təklif): B**  
**Səbəb:** Cihaz “nədir” deyil, “nə edə bilir” əsasında modelləşir → yeni cihazlar adaptasiya ilə əlavə olunur.  
**Risklər:** Adapter qatının gecikməsi; hər protokolun capability xəritəsi fərqli.  
**Status:** Təklif — **Hardware + Networking ilə birgə** (Dalğa 1).

---

## 3. AÇIQ TEXNİKİ MƏSƏLƏLƏR (Qərara ehtiyac)

| ID | Məsələ | Kimə | Təcili |
|---|---|---|---|
| **Q-T1** | D1 paketində “texniki arxitektura” bölməsinin **dərinlik səviyyəsi** — 5 səhifəlik icmal, yoxsa 20 səhifəlik detallı sənəd? Bu, 4 günlük iş həcmini birbaşa müəyyən edir. | Layihə sahibi | **Kritik — bugün** |
| **Q-T2** | D3 veto — “təsirlənən iş”in sərhədi nədir (yalnız konkret komponent, yoxsa asılı komponentlər də)? Yenidən başlama təsdiqini **Security rəhbəri tək** verir, yoxsa CTO ilə birgə? | Layihə sahibi + Təhlükəsizlik rəhbəri | Yüksək |
| **Q-T3** | D5 — “Təhlükəsizlik rəhbəri ilk dalğadan” = rəhbər səviyyəsində nəzarət (audit checklist, review). Security **komandası** Dalğa 3-də qalır. Bu ikisinin sərhədi təsdiqlənməlidir. | Layihə sahibi | Orta |
| **Q-T4** | D4 — marşrutlaşdırma qeydi “PM sənədi tam (b. 1–11)” deyir, D4 isə “b. 1–6 tamamlanmalı” deyir. **Uyğunsuzluq.** PM aktivləşdirməsi üçün hansı doğrudur? | Layihə sahibi | Yüksək |
| **Q-T5** | Cihaz parkı — hansı protokollar (Matter, Zigbee, WiFi, Z-Wave) dəstəklənəcək? ADR-005-in məzmunu bundan asılıdır. | Layihə sahibi / Hardware | Yüksək |
| **Q-T6** | D1 paketində “test strategiyası” var, lakin Testing komandası Dalğa 3-də (28 noyabr) aktivləşir. Test strategiyası üçün **Keyfiyyət rəhbəri** ilə koordinasiya vaxtı kifayətdirmi? Yoxsa test strategiyası CTO tərəfindən yazılmalı, QA sonradan rəy verir? | Layihə sahibi | Orta |

---

## 4. D1 PAKETİ ÜZRƏ CTO MƏSULİYYƏT BÖLMƏLƏRİ

D1-in 10 bölməsindən CTO-nun birbaşa məsuliyyətində olan 4 bölmə:

| Bölmə | Məzmun planı | Asılılıq |
|---|---|---|
| **Texniki arxitektura** | ADR-001…005 + sistem diaqramı + komponent sərhədləri | Dalğa 1 komandalarının çıxışları |
| **Məlumat və təhlükəsizlik arxitekturası** | ADR-002 + ADR-003 + data axını + silinmə protokolu | Təhlükəsizlik rəhbəri, Hüquqi danışman |
| **Test strategiyası** | Test səviyyələri, keyfiyyət qapıları, qəbul meyarları | Keyfiyyət rəhbəri (Dalğa 3) — Q-T6 |
| **Risk reyestri** | R1–R5 (TSK-005) + yeni risklər, ehtimal/təsir/azaltma | Bütün komandalar |

---

## 5. İNTERFEYS MÜQAVİLƏSİ ŞABLONU (qısa)

```
İM-XXX: [A komponenti] ↔ [B komponenti]
Versiya: vX.Y
Status: Təklif | Təsdiqlənib
Mübadilə olunan məlumat: [struktur/sxema]
Protokol / transport: [REST/gRPC/MQTT/event]
Gecikmə hədəfi: [ms]
Xəta davranışı: [retry / fail-fast / fallback]
Təhlükəsizlik: [auth, şifrələmə, icazə səviyyəsi]
Versiyalama: [geriyə uyğunluq qaydası]
Test interfeysi: [kontrakt testi harada]
```

**İlkin müqavilə cütləri** (Dalğa 1-də başlayan): Hardware↔Networking, Hardware↔Backend, Security↔bütün, Testing↔bütün.

---

## 6. “FAIL-SAFE” VƏ İCAZƏ SƏRHƏDLƏRİ YOXLAMA SİYAHISI (qısa)

Hər texniki təklif üçün:

- [ ] Əməliyyatın risk sinfi (A/B/C) təyin edilib?
- [ ] C sinfi üçün insan təsdiqi yolu göstərilib?
- [ ] Şübhəli vəziyyətdə sistem **dayanır** (fail-stop), davam etmir?
- [ ] Audit izi yazılır?
- [ ] Geri qaytarma planı var?
- [ ] Məlumat izolyasiyası pozulmur?
- [ ] Default-deny prinsipi tətbiq olunub?
- [ ] Təhlükəsizlik rəhbəri (D3 çərçivəsində) baxıb?

---

## 7. NÖVBƏTİ ADDIMLAR (CTO tərəfindən)

1. **Bugün:** ADR-001…005-i Təhlükəsizlik rəhbəri və Dalğa 1 komandaları ilə koordinasiyaya vermək (aktivləşdikdən sonra).
2. **Bugün:** Documentation komandasına D1 paketinin strukturunu və CTO bölmələrinin yerini ötürmək.
3. **27 noyabr:** Dalğa 2 komandalarına (Backend, Frontend) ADR-001 və ADR-004 əsasında brifinq.
4. **28 noyabr:** Security və QA ilə ADR-002/003 rəsmiləşdirməsi.
5. **29–30 noyabr:** D1 paketinin CTO bölmələrinin yekun konsolidasiyası.

---

**Yekun:** D1–D6 qəbul edildi və texniki plana inteqrasiya olundu. **Q-T1 və Q-T4 bugün cavablandırılmalıdır** — əks halda Dalğa 1-in çıxışları yanlış hədəfə yönəlir.

Hörmətlə,  
**Əlyağa**  
CTO — SI-HOME  
SESS-2026-11-26-01 / TSK-005