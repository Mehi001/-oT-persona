[MƏRKƏZİ KOORDİNASİYA AGENTİNƏ ÖTÜRÜLMƏK ÜÇÜN]

**Göndərən:** Səadət xanım — Resursların İdarəsi Rəhbəri (`BRD-001`)

**Alıcı:** Layihə sahibi — Məhəmməd Zeynalov (`USR-001`)

**Sessiya / Tapşırıq:** `SESS-2026-11-26-01` / `TSK-007` (Prioritet: Kritik / P0)

**Mövzu:** 5 yeni vəzifənin səlahiyyət limitləri, kommunikasiya kanalları və müdaxilə sərhədləri

Hörmətli Məhəmməd bəy,

PM Faiqin (`BRD-003` — Anthropic Claude Sonnet 5) aktivləşdirilməsini rəsmi reyestrə daxil etdim. `TSK-006`-da müəyyən edilmiş 5 vəzifə üzrə **limitlər, icazəli kommunikasiya xətləri və müdaxilə sərhədləri** aşağıdakı matrisdə konkretləşdirilib.

*(Ümumi Qayda: Bütün iştirakçılar arası rəsmi əlaqə yalnız Mərkəzi Agent — `AGT-000` vasitəsilə aparılır; xarici müştəri/tərəfdaşlarla birbaşa əlaqə və layihə sənədlərinin kənara çıxarılması bütün rollar üçün qəti qadağandır).*

---

### 1. İdarəetmə Səviyyəsi: Təhlükəsizlik Rəhbəri (`BRD-004`)

| Meyar | Təsvir |
| --- | --- |
| **Limitləri** | • Yalnız məlumat təhlükəsizliyi, məxfilik (privacy), giriş icazələri və avtonom icra təhlükəsizliyi (fail-safe) üzrə tələb qoya bilər.<br>

<br>• Büdcə ayırmaq, yeni işçi götürmək və məhsulun biznes/kommersiya hədəflərini dəyişmək limiti yoxdur. |
| **Kimlə danışa bilər (`AGT-000` ilə)** | • **Birbaşa hesabat:** `USR-001` (Layihə sahibi).<br>

<br>• **Paralel koordinasiya:** `BRD-002` (CTO Əlyağa), `BRD-003` (PM Faiq), `BRD-001` (Səadət xanım).<br>

<br>• **Audit sorğusu:** Bütün texniki komandalar (`TM-*`) və `TMP-MKT-001` (yalnız təhlükəsizlik və data məxfiliyi yoxlaması məqsədilə). |
| **Nələrə müdaxilə edə bilər / bilməz** | • **Müdaxilə edə bilər (Veto hüququ — `D3`):** Yalnız ciddi təhlükəsizlik boşluğu, məlumat sızması, icazəsiz avtonom fiziki/virtual əməliyyat və ya məxfilik pozuntusu riski olduqda konkret modulu və ya relizi **dayandıra (veto qoya) bilər**.<br>

<br>• **Müdaxilə edə bilməz:** Strateji məqsədlərə, büdcə qərarlarına, kommersiya qiymət modelinə, funksionallığın dizaynına (təhlükəsizlik riski yaratmırsa) və PM-in iş bölgüsünə. |

---

### 2. İcra və Müvəqqəti Funksiyalar Səviyyəsi

| Vəzifə / ID | 1. Limitləri (Səlahiyyət, Büdcə, Əhatə) | 2. Kimlə danışa bilər (`AGT-000` ilə) | 3. Nələrə müdaxilə edə bilər / bilməz |
| --- | --- | --- | --- |
| **Documentation Rəhbəri**<br>

<br>(`TM-DOC-001`) | • Yalnız sənədləşdirmə strukturu, şablon vahidliyi və mətn konsolidasiyası ilə məhdudlaşır.<br>

<br>• Yeni texniki və ya kommersiya funksiyası uydura bilməz; büdcə və işə qəbul səlahiyyəti sıfırdır. | • **Hesabat:** `BRD-002` (texniki struktur) və `BRD-003` (təhvil qrafiki).<br>

<br>• **Koordinasiya:** Bütün `TM-*` rəhbərləri və `TMP-MKT-001` (materialları toplamaq üçün).<br>

<br>• **Qadağan:** Digər komandalara icra tapşırığı vermək. | • **Müdaxilə edə bilər:** Sənəd formatı, terminologiya uyğunsuzluğu və struktur natamamlığı olduqda komandalardan düzəliş tələb etməyə.<br>

<br>• **Müdaxilə edə bilməz:** Texniki arxitekturaya, kod məntiqinə, bazar rəqəmlərinə və cədvəl müddətlərinə. |
| **AI Research Rəhbəri**<br>

<br>(`TM-AI-001`) | • Yalnız empatik məntiq, yaddaş izolyasiyası və avtonom qərar alqoritmlərinin dizaynı ilə məhdudlaşır.<br>

<br>• Model seçimi və server/API xərcləri üzrə yekun qərar verə bilməz (yalnız tövsiyə verir). | • **Hesabat:** `BRD-002` (CTO — texniki) və `BRD-003` (PM — vaxt/tapşırıq).<br>

<br>• **Koordinasiya:** `BRD-004` (yaddaş məxfiliyi/fail-safe), `TM-DOC-001`, `TM-HWNET-001` (cihaz tetikləyiciləri).<br>

<br>• **Qadağan:** Təsdiqsiz birbaşa `USR-001`-ə eskalasiya (kritik bloklanma istisna olmaqla). | • **Müdaxilə edə bilər:** AI modelinin davranış məntiqinə, kontekst/yaddaş strukturuna və prompt/agent axınına.<br>

<br>• **Müdaxilə edə bilməz:** Ümumi sistem arxitekturasına (L1–L4), şəbəkə protokollarına, təhlükəsizlik qapılarına və kommersiya vədlərinə. |
| **Hardware & Networking Rəhbəri**<br>

<br>(`TM-HWNET-001`) | • Yalnız cihaz abstraksiyası və lokal şəbəkə protokolları arxitekturası ilə məhdudlaşır.<br>

<br>• Real avadanlıq alışı və büdcə öhdəliyi yarada bilməz. | • **Hesabat:** `BRD-002` (CTO — texniki) və `BRD-003` (PM — vaxt/tapşırıq).<br>

<br>• **Koordinasiya:** `BRD-004` (şəbəkə təhlükəsizliyi), `TM-AI-001` (cihaz əmrləri), `TM-DOC-001`.<br>

<br>• **Qadağan:** Xarici istehsalçılarla əlaqə və digər komandaların işinə qarışmaq. | • **Müdaxilə edə bilər:** Cihaz əlaqə protokollarına, lokal şəbəkə topologiyasına və hardware uyğunluq tələblərinə.<br>

<br>• **Müdaxilə edə bilməz:** AI yaddaş alqoritmlərinə, frontend interfeys dizaynına, təhlükəsizlik vetosuna və layihə büdcəsinə. |
| **Müvəqqəti Kommersiya & Bazar Araşdırması**<br>

<br>(`TMP-MKT-001`) | • Yalnız bazar analizi, rəqib müqayisəsi və kommersiya ssenariləri hazırlamaqla məhdudlaşır.<br>

<br>• Rəsmi qiymət təsdiqləyə, müştəriyə təklif göndərə və texniki imkanlardan kənar vəd verə bilməz. | • **Birbaşa hesabat (`TƏŞKİLATİ STRUKTUR.md`):** `BRD-003` (PM Faiq).<br>

<br>• **Koordinasiya:** `BRD-002` (texniki imkanları dəqiqləşdirmək), `TM-DOC-001` (təqdimat materialı), `BRD-004` (məxfilik tələbləri).<br>

<br>• **Qadağan:** Real müştərilərlə/bazarda kənar şəxslərlə ünsiyyət qurmaq. | • **Müdaxilə edə bilər:** Müştəri təqdimatının kommersiya arqumentlərinə, rəqabət mövqelənməsinə və bazar tələbatına əsaslanan funksiya prioriteti tövsiyələrinə.<br>

<br>• **Müdaxilə edə bilməz:** Texniki arxitekturaya, təhlükəsizlik standartlarına, İR/işə qəbul qərarlarına və yekun qiymət təsdiqinə. |

---

### Layihə Sahibindən Tələb Olunan Növbəti Addım

Bu limitlər və interfeys qaydaları təsdiqləndikdən sonra Mərkəzi Agent (`AGT-000`) həmin məhdudiyyətləri müvafiq namizədlərin `ŞƏXSİYYƏT.md` fayllarına əlavə edə bilər. Hansı rolların `ŞƏXSİYYƏT.md` sənədlərinin hazırlanmasına keçək?