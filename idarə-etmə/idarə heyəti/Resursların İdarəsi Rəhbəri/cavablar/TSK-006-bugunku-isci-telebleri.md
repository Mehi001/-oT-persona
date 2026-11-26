[MƏRKƏZİ KOORDİNASİYA AGENTİNƏ ÖTÜRÜLMƏK ÜÇÜN]

**Göndərən:** Səadət xanım — Resursların İdarəsi Rəhbəri (`BRD-001`)

**Alıcı:** Layihə sahibi — Məhəmməd Zeynalov (`USR-001`)

**Sessiya / Tapşırıq:** `SESS-2026-11-26-01` / `TSK-006` (Prioritet: Kritik / P0)

**Mövzu:** 26 noyabr üzrə işə salınacaq bütün rolların vəzifə tələbləri, model seçimləri və bazar araşdırmasına start paketi

Hörmətli Məhəmməd bəy,

`Q-007` qərarını (təhvilin "tam icra planı + müştəri təqdimatına hazırlıq" fokusunu və CTO Əlyağanın Dalğa 1 ardıcıllığını) rəsmi icra bazası kimi qəbul etdim.

---

### Analitik Çərçivə: Faktlar, Fərziyyələr və Resurs Balansı

* **Faktlar:**
* 30 noyabr təhvili məhsulun tam fiziki kodlaşdırılması deyil, **tam icra planı + müştəri təqdimatına hazırlıq**dır.
* **Dalğa 1 (26–27 noyabr):** `Documentation` + `AI Research` + `Hardware/Networking`.
* **PM (`BRD-003`):** `şəxsiyət.md` faylı yaradılıb, yuxarı bloku (Bənd 1–6 və model seçimi) tamamlandıqdan sonra aktivləşdiriləcək.
* **Bugünkü əlavə prioritet:** Bazar araşdırmasına dərhal başlanılması.


* **Fərziyyələr:**
* Eyni anda 5–6 yeni sessiyanın açılması platforma sorğu limitlərini (rate limits) sürətlə tükədə bilər. Buna görə 4 günlük "planlama + təqdimat" mərhələsi üçün bir-birinə sıx bağlı texniki sahələri birləşdirmək və platformalar arasında yükü bölmək daha səmərəlidir.


* **Tövsiyə (Hardware & Networking Birləşdirilməsi):**
* Bu mərhələdə fiziki prototip lehimlənmir, **cihaz abstraksiyası və lokal şəbəkə protokolları arxitekturası** yazılır. Buna görə `Hardware` və `Networking` funksiyalarını iki ayrı adama bölüb koordinasiya itkisi yaratmaq əvəzinə, **vahid `Hardware & Networking` Komanda Rəhbəri** kimi aktivləşdirmək tövsiyə olunur.



---

### Bu Gün (26 Noyabr) İşə Salınacaq Rolların Vəzifə Tələbləri Paketi

#### 1. Təhlükəsizlik Rəhbəri (`BRD-004` — `Q-006`)

* **(a) Məqsəd və bugünkü çıxış artefaktı:** Sistemin təhlükəsizlik sərhədlərini en başından müəyyənləşdirmək. *Bugünkü çıxış:* Avtonom icra (insan təsdiqi olmadan fiziki/virtual əməliyyatlar), giriş icazələri və yaddaş məxfiliyi üzrə **Məcburi Təhlükəsizlik Qapıları (Security Gates) və Fail-Safe Standartı**.
* **(b) Məcburi bacarıqlar:** IoT/lokal şəbəkə təhlükəsizliyi, icazə matrisi (RBAC/ABAC), avtonom AI agentlərdə icra məhdudiyyətləri (guardrails) və risk auditi.
* **(c) Hesabat xətti və səlahiyyət sərhədi:** Birbaşa `USR-001`-ə hesabat verir; `BRD-002` (CTO) və `BRD-003` (PM) ilə paralel işləyir. Təhlükəsizlik riski yaradan istənilən arxitektura və ya sənəd blokuna **veto / işi dayandırma** səlahiyyətinə malikdir.
* **(d) Tövsiyə olunan AI platforması / modeli:** **ChatGPT (GPT-4o / Thinking)** və ya **Claude (Sonnet sinfi)** — *Thinking effort:* **High** (kənar halları — edge cases — və zəiflikləri qaçırmamaq üçün).

---

#### 2. Documentation Komanda Rəhbəri (`TM-DOC-001` — Dalğa 1)

* **(a) Məqsəd və bugünkü çıxış artefaktı:** Layihənin yekun təhvil məhsulu olan sənədlər paketinin strukturunu qurmaq və digər komandaların çıxışlarını vahid peşəkar formata salmaq. *Bugünkü çıxış:* **"Tam İcra Planı və Müştəri Təqdimatı" Master Skeleti** və komandalar üçün vahid sənəd şablonları.
* **(b) Məcburi bacarıqlar:** Texniki və biznes sənədləşdirmə arxitekturası, məlumat konsolidasiyası, icraçı xülasə (Executive Summary) və təqdimat strukturu qurma.
* **(c) Hesabat xətti və səlahiyyət sərhədi:** Texniki struktur üzrə `BRD-002` (CTO), vaxt və təhvil cədvəli üzrə `BRD-003` (PM) ilə işləyir. Texniki və kommersiya məzmununu özbaşına dəyişmir, yalnız strukturlaşdırır və vahid üsluba salır.
* **(d) Tövsiyə olunan AI platforması / modeli:** **Google Gemini (Pro sinfi)** — *Thinking effort:* **Medium** (bütün komandaların mətnlərini eyni anda kontekstdə birləşdirmək üçün geniş kontekst üstünlüyü).

---

#### 3. AI Research Komanda Rəhbəri (`TM-AI-001` — Dalğa 1)

* **(a) Məqsəd və bugünkü çıxış artefaktı:** SI-HOME-un "ailə fərdi kimi bağ quran" empatik davranış, istifadəçi nəzarətli fərdi yaddaş və avtonom qərarvermə mexanizminin konseptual/texniki dizaynını hazırlamaq. *Bugünkü çıxış:* **Empatiya, Yaddaş İzolyasiyası və Avtonom Qərar Mühərriki Spesifikasiyası**.
* **(b) Məcburi bacarıqlar:** Multi-agent arxitekturası, RAG / vektor yaddaş izolyasiyası, kontekstual empatiya modelləşdirməsi və avtonom tetikləyicilər (triggers).
* **(c) Hesabat xətti və səlahiyyət sərhədi:** Texniki cəhətdən `BRD-002` (CTO)-ya tabedir; təhlükəsizlik sərhədlərini `BRD-004` ilə razılaşdırır. Ümumi sistem arxitekturasını (L1–L4) dəyişdirə bilməz.
* **(d) Tövsiyə olunan AI platforması / modeli:** **DeepSeek (V3 / DeepThink)** və ya **Claude (Sonnet sinfi)** — *Thinking effort:* **High** (dərin məntiqi və alqoritmik modelləşdirmə üçün).

---

#### 4. Hardware & Networking Komanda Rəhbəri (`TM-HWNET-001` — Dalğa 1, Birləşdirilmiş Rol)

* **(a) Məqsəd və bugünkü çıxış artefaktı:** Evin mövcud və gələcək cihazlarının sistem səviyyəsində birbaşa idarəsi və lokal şəbəkə əlaqəsi üçün vahid texniki model qurmaq. *Bugünkü çıxış:* **Cihaz Abstraksiya Qatı (Device Abstraction Layer) və Lokal Şəbəkə / IoT Protokolları Xəritəsi** (Matter, Zigbee, MQTT, yerli API-lər və s.).
* **(b) Məcburi bacarıqlar:** IoT protokolları, lokal şəbəkə (LAN/WLAN/BLE) arxitekturası, aşağı gecikməli cihaz idarəetməsi və əməliyyat sistemi səviyyəsində inteqrasiya.
* **(c) Hesabat xətti və səlahiyyət sərhədi:** Texniki cəhətdən `BRD-002` (CTO)-ya tabedir. Fiziki avadanlıq seçimi yalnız arxitektura və icra planı çərçivəsində tövsiyə xarakterlidir; büdcə öhdəliyi yaratmır.
* **(d) Tövsiyə olunan AI platforması / modeli:** **DeepSeek (V3)** və ya **ChatGPT (GPT-4o)** — *Thinking effort:* **Medium/High**.

---

#### 5. Müvəqqəti Kommersiya Hazırlığı və Bazar Araşdırması Rəhbəri (`TMP-MKT-001` — `TƏŞKİLATİ STRUKTUR.md` Bənd 8)

* **(a) Məqsəd və bugünkü çıxış artefaktı:** 30 noyabr müştəri təqdimatı üçün real bazar sübutları toplamaq və layihənin kommersiya əsaslandırmasını qurmaq. *Bugünkü çıxış (İlk gün tapşırığı):*
1. **Rəqib və Analoq Xəritəsi** (Apple Home, Google Home, Home Assistant, Josh.ai və yeni AI-native smart-home həllərinin zəif/güclü tərəfləri);
2. **Hədəf Müştəri Seqmentləri və Ağrı Nöqtələri** (empatik və avtonom sistemə real tələbat);
3. **İlkin Qiymət və Monetizasiya Ssenariləri** (abunəlik vs. birdəfəlik lisenziya/avadanlıq paketi).


* **(b) Məcburi bacarıqlar:** Rəqabət kəşfiyyatı, bazar seqmentasiyası, dəyər təklifi (Value Proposition) formalaşdırma, qiymət modelləşdirməsi və pitch/təqdimat məntiqi.
* **(c) Hesabat xətti və səlahiyyət sərhədi:** Birbaşa `USR-001`-ə hesabat verir; təqdimat materialı üzrə `TM-DOC-001`, icra cədvəli üzrə `BRD-003` (PM) ilə koordinasiya aparır. Texniki funksiyalar vəd edərkən `BRD-002` (CTO)-nun təsdiqlədiyi imkanlardan kənara çıxa bilməz (yalan vəd qadağandır).
* **(d) Tövsiyə olunan AI platforması / modeli:** **Real-time Web Axtarış (Search) aktiv olan model** — məsələn, **Google Gemini (Search aktiv)** və ya **ChatGPT (Web Search aktiv)** — *Thinking effort:* **Medium** (real bazar qiymətlərini və 2025–2026 rəqib məlumatlarını faktlarla toplamaq üçün).

---

### Platforma Üzrə Yük Bölgüsü Xülasəsi (Limit Optimizasiyası)

| Platforma | Təyin Edilən Rollar | Məqsəd |
| --- | --- | --- |
| **Google Gemini** | `BRD-001` (Səadət xanım), `TM-DOC-001` (Documentation), `TMP-MKT-001` (Bazar Araşdırması — Web Search) | Geniş kontekst konsolidasiyası və canlı web bazar axtarışı. |
| **DeepSeek** | `BRD-002` (CTO Əlyağa), `TM-AI-001` (AI Research) | Dərin texniki arxitektura və AI alqoritm dizaynı. |
| **ChatGPT / Claude** | `BRD-003` (PM), `BRD-004` (Təhlükəsizlik), `TM-HWNET-001` (Hardware/Net) | İcra planlaması, təhlükəsizlik auditi və protokol strukturizasiyası. |

---

### Layihə Sahibindən Tələb Olunan Növbəti Addımlar

1. **PM (`BRD-003`) Aktivləşdirməsi:** `idarə heyəti/PM/şəxsiyət.md` faylının yuxarı hissəsini (Bənd 1–6 və model seçimi) tamamlayıb təsdiqləməyiniz — PM aktivləşən kimi bu gün işə salınan komandaların tapşırıq saatlarını dərhal böləcək.
2. **Bu 5 Rolun Təsdiqi:** Yuxarıdakı 5 rolun (xüsusilə `Hardware & Networking`-in birləşdirilmiş rol kimi açılmasının və `TMP-MKT-001` bazar araşdırması rolunun) təsdiqi. Təsdiqinizdən dərhal sonra Mərkəzi Agent vasitəsilə onların `ŞƏXSİYYƏT.md` təlimatlarını çıxarıb reyestrə daxil edə bilərik.