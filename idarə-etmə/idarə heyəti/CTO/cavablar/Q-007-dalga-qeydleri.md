# TSK-005 / Q-007 — CTO QISA TEXNİKİ CAVAB

**Göndərən:** Əlyağa — CTO  
**Alıcı:** Layihə sahibi — Məhəmməd Zeynalov  
**Tarix:** 2026-11-26

---

**Q-007 qəbul edildi.** Dalğa 1–3 ardıcıllığı texniki baxımdan əsaslandırılmış qərardır.

Dalğa 1 komandalarının bu gün işə salınması üçün **3 qısa texniki qeyd** (brifinq məzmununa daxil edilməlidir):

1. **Documentation — D1-dən asılılıq.** D1 (təhvil artefaktının məzmunu) hələ yoxdur. Documentation komandası **skelet strukturu** ilə başlamalıdır (bölmə başlıqları + boş yerlər); D1 gəldikdən sonra dərinlik və format uyğunlaşdırılır. Bu, vaxt itkisinin qarşısını alır.

2. **AI Research — arxitektura qərarlarından asılı olmayan çıxış.** Backend (Dalğa 2) və interfeys müqavilələri hələ yoxdur. AI Research **konseptual təklif** (avtonom icra modeli, empatiya simulyasiyası yanaşması, risk sinifləri) hazırlamalıdır — implementasiya detalı deyil. Əks halda yenidən iş riski yaranır.

3. **Hardware/Networking — vahid çıxış.** Bu iki komanda birlikdə işə salınır, lakin aralarında **cihaz-kəşf və protokol interfeysi** dərhal müəyyən edilməlidir. Əks halda eyni sahədə iki fərqli fərziyyə yaranır.

**Əlavə:** Security və QA Dalğa 3-də aktivləşsə də, onların **“əvvəldən qapı” yoxlama siyahıları** Dalğa 1 komandalarına bu gün verilməlidir (mənim tərəfimdən hazırlanacaq — Security/QA rəhbərləri təyin olduqda koordinasiya ediləcək). Bu, “sonda yoxlama” riskini aradan qaldırır.

**CTO tərəfindən paralel hazırlanacaq:** ADR şablonu + interfeys müqaviləsi şablonu + “fail-safe” yoxlama siyahısı (ŞƏXSİYYƏT b. 15 / Tapşırıq 4).

---

Qəbul edildi — Dalğa 1 komandaları aktivləşdikdə texniki brifinqə hazıram.