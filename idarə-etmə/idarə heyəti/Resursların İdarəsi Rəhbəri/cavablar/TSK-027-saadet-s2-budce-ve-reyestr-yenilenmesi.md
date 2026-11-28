TSK-027 — Dalğa 2 (S2) Resurs, Reyestr və Büdcə Yenilənməsi Hesabatı

Tarix: 28 Noyabr 2026

Müəllif: Səadət (BRD-001 — Resursların İdarəsi Rəhbəri)

Ünvanlanan: USR-001 (Məhəmməd Zeynalov), BRD-002 (Əlyağa — CTO), BRD-003 (Faiq — PM), AGT-000

Baza Sənədlər: ASSIGNMENT.md, FIN-BUD-001-Tam-Budce-Profili.md, İŞTİRAKÇI-REYESTRİ.md, TSK-032-cto-s2-texniki-qebul.md

Status: Tətbiqə Hazır (Dalğa 2 / S2 Aktiv)

1. İcra Xülasəsi və S2 Resurs Qərarları

CTO Əlyağanın (BRD-002) TSK-032 texniki qəbuluna və S2 icra planına əsasən Dalğa 2 (Backend və Frontend inteqrasiyası) rəsmi olaraq aktivləşdirilib. İcra komandasının genişlənməsi və Claude Sonnet üzərindəki aşağı kvota / yüksək xərc riski nəzərə alınaraq aşağıdakı struktur dəyişiklikləri təsdiqlənib:

İcraçı Rəhbərlərin Təyinatı: Backend komandasına Rəşad (TM-BE-001), Frontend komandasına Murad (TM-FE-001) rəhbər təyin edilib. İdarə heyəti üzvlərinin (BRD-001 – BRD-004) və digər sahə rəhbərlərinin (məsələn, Hüseyn) birbaşa kod yazması qəti qadağandır.

Claude Sonnet Sərt Qənaət Rejimi (Hard Austerity): Aşağı rate-limit və yüksək token xərcinə görə Claude Sonnet icraçı (worker) rollardan tamamilə çıxarılıb və yalnız PM (BRD-003 — Faiq) üçün memarlıq/planlaşdırma təsdiqlərində saxlanılıb.

Avtomatik Fallback Zənciri: Claude Sonnet gündəlik kvotası 80%-ə çatdıqda və ya 429 Too Many Requests xətası verdikdə sistem avtomatik olaraq Gemini 2.5 Pro (1-ci ehtiyat) və DeepSeek V3.2 (2-ci ehtiyat) modellərinə keçir.

Büdcə İntizamı: Təsdiqlənmiş $499.52 icra büdcəsi (avadanlıq daxil) çərçivəsində S2 mərhələsinin API xərci $34.50 (20% ehtiyat buferi ilə $41.40) həddində sabitləşdirilib.

2. Yenilənmiş İŞTİRAKÇI-REYESTRİ.md (Dalğa 2 / S2 Versiyası)

Aşağıdakı cədvəl idarə-etmə/İŞTİRAKÇI-REYESTRİ.md faylına birbaşa köçürülmək üçün hazırlanıb:

ID	Ad	Rol	Sahə / Bölmə	Təyin Edilmiş Model	Fallback Modeli	S2 Statusu	Məhdudiyyətlər və Səlahiyyətlər
USR-001	Məhəmməd Zeynalov	Project Owner	Ümumi Rəhbərlik	— (İnsan)	—	Aktiv	Yekun veto və büdcə təsdiqi
AGT-000	Koordinator	Sistem Orkestratoru	Mərkəzi İdarəetmə	Gemini 2.5 Flash	DeepSeek V3.2	Aktiv	Tapşırıq yönləndirmə, kvota nəzarəti
BRD-001	Səadət	Resursların İdarəsi Rəhbəri	İdarə Heyəti (Maliyyə/HR)	Gemini 2.5 Pro	Claude Haiku 4.5	Aktiv	Büdcə bloku, kvota dondurma; Kod yazmaq qadağandır
BRD-002	Əlyağa	CTO (Texniki Direktor)	İdarə Heyəti (Memarlıq)	DeepSeek R1 / V3.2	Gemini 2.5 Pro	Aktiv	Texniki qəbul (TSK-032), L1–L4 nəzarət; Kod yazmaq qadağandır
BRD-003	Faiq	PM (Layihə Meneceri)	İdarə Heyəti (Planlama)	Claude Sonnet (Qənaət)	Gemini 2.5 Pro	Aktiv (Limitli)	Yalnız kritik sprint qərarları; Kod yazmaq qadağandır
BRD-004	Yasir	Təhlükəsizlik Rəhbəri	İdarə Heyəti (Security)	Claude Haiku 4.5	DeepSeek V3.2	Hazırlıq (D3)	Audit və kritik risk vetosu; S2-də yalnız təhlükəsizlik rəyi
TM-DOC-001	Mulan	Sənədləşmə Rəhbəri	Dalğa 1 — Dok.	Gemini 2.5 Flash	DeepSeek V3.2	Dəstək (S2)	DOC-001 və API müqavilə yeniləmələri
TM-AI-001	Emilya	AI Tədqiqat Rəhbəri	Dalğa 1 — AI/ADR	Gemini 2.5 Pro	DeepSeek R1	Dəstək (S2)	ADR-002/003 inteqrasiya konsultasiyası
TM-HWNET-001	Hüseyn	Hardware & Şəbəkə Rəhbəri	Dalğa 1 — İnfrastruktur	DeepSeek V3.2	Gemini 2.5 Flash	Dəstək (S2)	VLAN/Edge konfiqurasiyası; Tətbiq kodu yazmaq qadağandır
TM-BE-001	Rəşad	Backend Team Lead	Dalğa 2 — Backend	DeepSeek V3.2	Gemini 2.5 Flash	Aktiv (Əsas)	FastAPI, WebSockets, DB sxemləri, L2/L3 API-lər
TM-FE-001	Murad	Frontend Team Lead	Dalğa 2 — Frontend	Claude Haiku 4.5	DeepSeek V3.2	Aktiv (Əsas)	React 18, TypeScript, Zustand, Tailwind, Class C UI
TM-QA-001	Fəridə	Test və QA Rəhbəri	Dalğa 3 — Keyfiyyət	Gemini 2.5 Flash	DeepSeek V3.2	Gözləmədə (D3)	S2 sonunda inteqrasiya test planını təhvil alır
3. Yenilənmiş FIN-BUD-001-Tam-Budce-Profili.md (S2 Kvota və Xərc Cədvəlləri)

Qeyd: Aşağıdakı rəqəmlər S2 icra dövrü (27–28 Noyabr 2026) üçün standart API token tarifləri və orta sorğu həcmləri əsasında modelləşdirilmiş tavan limitlərdir.

3.1. Model Üzrə S2 Kvota və Qənaət Rejimi Matrisi
Model	Təyinatlı Rollar	S2 Rejimi	Gündəlik Sorğu Limiti (RPM / RPD)	Maksimum Token Büdcəsi (S2 Cəmi)	Təxmini S2 Xərci (USD)	Fallback Qaydası
Claude Sonnet	Yalnız BRD-003 (Faiq)	Sərt Qənaət	3 RPM / 25 RPD	150K Input / 50K Output	$1.20	Kvotanın 80%-də (20 sorğu) və ya 429 xətasında dərhal Gemini 2.5 Pro-ya keçir.
Claude Haiku 4.5	TM-FE-001 (Murad), BRD-004	Standart İcra	30 RPM / 600 RPD	2.5M Input / 800K Output	$6.00	Prompt Caching aktivdir (sistem promptu 90% endirimlə); limit aşımında DeepSeek V3.2.
DeepSeek V3.2 / R1	TM-BE-001 (Rəşad), BRD-002, TM-HWNET-001	Yüksək Həcm	60 RPM / Limitsiz	8.0M Input / 3.0M Output	$7.80	Əsas yükdaşıyıcı model; API gecikməsi 15 san-dən çox olarsa Gemini 2.5 Flash.
Gemini 2.5 Pro	BRD-001, TM-AI-001 + Fallback	Analitik / Ehtiyat	15 RPM / 300 RPD	2.0M Input / 600K Output	$8.50	Sonnet-in əsas sığorta hovuzu; limit dolduqda Gemini 2.5 Flash.
Gemini 2.5 Flash	AGT-000, TM-DOC-001, TM-QA-001	Sürətli Axın	100 RPM / 1500 RPD	6.0M Input / 1.5M Output	$2.10	Orkestrasiya və sənəd yoxlaması; aşağı xərcli əsas kanal.
Ehtiyat API Buferi	Bütün S2 Komandası	Təcili Rezerv	—	Gözlənilməz debug/retry üçün	$8.90	Yalnız BRD-001 (Səadət) və ya USR-001 təsdiqi ilə açılır.
3.2. Claude Sonnet Sərt Qənaət Protokolu (Konfiqurasiya Qaydaları)

AGT-000 orkestratorunda S2 boyunca tətbiq ediləcək texniki məhdudiyyətlər:

Kod Generasiyası Qadağası: Claude Sonnet üzərindən .py, .ts, .tsx, .sql fayllarının generasiyası bloklanıb (bu işlər DeepSeek V3.2 və Claude Haiku 4.5 tərəfindən icra olunur).

Kontekst Pəncərəsi Limiti: Claude Sonnet çağırışlarında maksimum giriş konteksti 12,000 token ilə məhdudlaşdırılıb; tam fayl mətnləri əvəzinə yalnız xülasə (diff və ya başlıqlar) göndərilir.

Avtomatik Yönləndirmə (Circuit Breaker):

YAML
sonnet_austerity_policy:
  allowed_roles: ["BRD-003"]
  blocked_tasks: ["code_generation", "file_refactoring", "boilerplate"]
  max_input_tokens_per_call: 12000
  daily_call_cap: 25
  warning_threshold: 0.80  # 20-ci sorğuda BRD-001-ə xəbərdarlıq
  fallback_chain:
    - primary: "gemini-2.5-pro"
    - secondary: "deepseek-v3.2"
  trigger_conditions: ["http_429", "daily_cap_reached", "latency_gt_20s"]

3.3. Ümumi İcra Büdcəsi Balansı (FIN-BUD-001 Yenilənmiş Xülasə)
Büdcə Maddəsi	Təsdiqlənmiş Limit (USD)	Dalğa 1 (D1) İstifadə	Dalğa 2 (S2) Ayrılan	Dalğa 3 (D3 — QA/Sec) Rezervi	Qalıq / Status
API Token Büdcəsi (Əsas)	$63.00	$14.20	$25.60	$14.30	$8.90 (S2 Ehtiyat Buferi)
İnfrastruktur (CAPEX + İcra OPEX)	$353.27	$336.00 (Avadanlıq)	$10.00 (VPS/Test)	$7.27	Təsdiqlənmiş CAPEX daxil
20% Ümumi Risk Buferi	$83.25	$0.00	$15.80 (Dondurulub)	$67.45	Toxunulmaz rezerv
CƏMİ LAYİHƏ İCRA BÜDCƏSİ	$499.52	$350.20	$51.40	$89.02	Tam nəzarət altındadır
4. Tətbiq Addımları (AGT-000 və Repo Üçün)

idarə-etmə/İŞTİRAKÇI-REYESTRİ.md faylı 2-ci bölmədəki cədvəllə əvəz edilsin.

idarə-etmə/sənədlər/FIN-BUD-001-Tam-Budce-Profili.md faylına 3-cü bölmədəki S2 kvota və sonnet_austerity_policy bloku əlavə edilsin.

Rəşad (TM-BE-001) və Murad (TM-FE-001) üçün API açarları yalnız müvafiq olaraq DeepSeek V3.2 və Claude Haiku 4.5 limitləri ilə aktivləşdirilsin.

Bu yeniləmələri birbaşa fayl formatında (commit-ə hazır Markdown) təqdim edim?
Evet