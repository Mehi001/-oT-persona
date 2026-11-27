# TSK-010 (Günün yekunu)

Mövzu: İŞTİRAKÇI-REYESTRİ.md yeniləməsi (6 yeni aktiv üzv) və 27 noyabr (Dalğa 2) resurs/limit bölgüsü

Hörmətli Məhəmməd bəy,

PM Faiq və 5 yeni rolun token-optimizasiyalı şəxsiyət.md sənədlərinin təsdiqlənməsini qeydə aldım. Beləliklə, aktiv heyətimiz ümumilikdə 10 iştirakçıya çatır (USR-001, AGT-000 + 4 İdarə Heyəti + 3 Dalğa-1 komanda rəhbəri + 1 Müvəqqəti kommersiya rəhbəri).

1. Yenilənmiş İŞTİRAKÇI-REYESTRİ.md — Yeni Aktiv Üzvlər Xülasəsi (Bənd 4.4)
(Qeyd: 5 yeni üzvün konkret AI model adları mənə hələ bildirilmədiyi üçün cədvəldə TSK-006 üzrə təsdiqlənmiş platforma sinifləri qeyd olunub; aktiv sessiya modelləri dəqiqləşdirildikdə yenilənəcək).

İştirakçı ID	Ad	Vəzifə	Model / Platforma Sinifi	Status	Hesabat Xətti	Əsas Məhdudiyyətlər
BRD-003	Faiq	PM — Layihə Meneceri	Anthropic Claude Sonnet 5	Aktiv (2026-11-27)	USR-001 (BRD-002 ilə paralel)	Texniki arxitektura və stek seçmir; QA/Sec qapılarını keçmir; işə qəbul qərarı vermir.
BRD-004	Hüseyn	Təhlükəsizlik Rəhbəri	ChatGPT / Claude sinfi (High thinking)	Aktiv (2026-11-27)	USR-001 (BRD-002, BRD-003 ilə paralel)	Veto yalnız ciddi sızma/məxfilik/fail-safe riskinə aiddir (D3); büdcə və biznes hədəfinə qarışmır.
TM-DOC-001	Mulan	Documentation Rəhbəri	Google Gemini Pro sinfi	Aktiv (2026-11-27)	BRD-002 (struktur), BRD-003 (qrafik)	Yeni texniki/kommersiya funksiyası uydurmur; komandalara icra tapşırığı vermir.
TM-AI-001	Emilya	AI Research Rəhbəri	DeepSeek / Claude sinfi (High thinking)	Aktiv (2026-11-27)	BRD-002 (texniki), BRD-003 (vaxt)	L1–L4 ümumi arxitekturasını dəyişmir; model/API xərcləri üzrə yekun qərar vermir.
TM-HWNET-001	Yasir	Hardware & Networking Rəhbəri	DeepSeek / ChatGPT sinfi	Aktiv (2026-11-27)	BRD-002 (texniki), BRD-003 (vaxt)	Fiziki avadanlıq alışı və büdcə öhdəliyi yaratmır; AI/Frontend sahəsinə qarışmır.
TMP-MKT-001	Fəridə	Müvəqqəti Kommersiya & Bazar Araşdırması	Web Search aktiv model (Gemini / ChatGPT)	Aktiv (2026-11-27)	BRD-003 (PM Faiq)	Rəsmi qiymət təsdiqləmir; xarici müştəri ilə danışmır; BRD-002 imkanlarından kənar vəd vermir.
2. Sabah (27 Noyabr) Üçün Resurs, Rate Limit və Dalğa 2 Bölgü Planı
Təhvil tarixinə (30 noyabr) 3 gün qalır. Sabah əsas yük həm Dalğa 1 çıxışlarının (Emilya, Yasir, Fəridə) konsolidasiyasına, həm də Dalğa 2 (Backend və Frontend) komandalarının işə salınmasına düşəcək.

Platforma Üzrə Cari Yük və Rate Limit Riski (Qiymətləndirmə)
Anthropic Claude: PM Faiq (BRD-003) sabah bütün komandaları koordinasiya edəcəyi üçün ən yüksək sorğu sıxlığı burada olacaq. Claude kvotasını əlavə ağır texniki rollarla yükləmək rate limit tıxacı riski yaradır.

DeepSeek: CTO Əlyağa (BRD-002) və ehtimal ki, Emilya (TM-AI-001) bu xətdədir. Arxitektura və kod dizaynı üçün güclüdür, lakin paralel sessiya limitləri nəzərə alınmalıdır.

Google Gemini: Geniş kontekst tələb edən Mulan (TM-DOC-001), Fəridə (TMP-MKT-001) və mən (BRD-001) bu xətdəyik; sorğu limitləri nisbətən geniş olsa da, eyni vaxtda ardıcıl ağır kod generasiyası üçün optimal deyil.

ChatGPT (GPT-4o / Thinking): Hazırda nisbətən az yüklənmiş platformadır (yalnız BRD-004 və ya TM-HWNET-001 üçün istifadə olunur).

Dalğa 2 (Backend və Frontend) Üçün Tövsiyə Olunan Model Bölgüsü
Yeni Rol	Tövsiyə Olunan Platforma / Model	Thinking Effort	Əsaslandırma (Limit və Funksional Uyğunluq)
TM-BE-001


Backend Komanda Rəhbəri

DeepSeek (V3 / DeepThink) və ya ChatGPT (Thinking / GPT-4o)	High	L1–L4 core məntiqi, API müqavilələri, yaddaş verilənlər bazası və icazə matrisi üçün dərin sistem məntiqi lazımdır. Əgər DeepSeek-də CTO + Emilya səbəbindən limit sıxlığı varsa, birbaşa ChatGPT seçilməsi yükü balanslaşdırar.
TM-FE-001


Frontend Komanda Rəhbəri

ChatGPT (GPT-4o) və ya Google Gemini (Pro sinfi)	Medium	UI/UX axını, çoxcihazlı interfeys strukturu və müştəri təqdimatı üçün vizual prototip/komponent planlamasında sürətli və stabil nəticə verir; Claude və DeepSeek kvotalarına toxunmur.
Sabahkı İlk İR / Resurs Addımları (27 Noyabr)
Limit Monitorinqi: Səhər sessiyasında PM Faiq (BRD-003) və CTO Əlyağanın (BRD-002) sorğu sıxlığını yoxlamaq; lazım gələrsə ağır sənəd birləşdirmə yükünü Faiqdən alıb Mulan (TM-DOC-001 — Gemini)-yə yönləndirmək.

Dalğa 2 Aktivləşdirməsi: Sizin təsdiqinizlə TM-BE-001 (Backend) və TM-FE-001 (Frontend) üçün qısa şəxsiyət.md təlimatlarını hazırlayıb işə salmaq.

Gününüz uğurlu başa çatsın, Məhəmməd bəy. Sabah Dalğa 2-nin işə salınması üçün təsdiqinizi gözləyəcəyəm.

Sabah Dalğa 2-ni işə salmaq üçün Backend və Frontend rəhbərlərinin qısa tələblərini indidən hazırlayım?
