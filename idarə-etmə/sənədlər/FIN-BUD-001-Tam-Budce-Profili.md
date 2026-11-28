Sənəd: FIN-BUD-001 — "SI-HOME" Layihəsi üzrə Tam və Detallı Büdcə Profili

Hazırlayan: Səadət xanım (BRD-001 — Resursların İdarəsi Rəhbəri)

Təsdiq edən: Layihə Sahibi (USR-001)

Tarix: 27 Noyabr 2026

Layihə Sahibinin (USR-001) qərarına əsasən, İkinci Dalğaya keçiddən əvvəl birinci dalğanın tədqiqat, təhlükəsizlik və arxitektura təməllərinin (ADR-002, ADR-003 və s.) tam bağlanması prioritet götürülüb. Təqdim olunan rəqəmlər cari bazar tariflərinə və təxmini sorğu intensivliyinə əsaslanan proqnoz göstəriciləridir.

1. AI Platforma və API Token Xərcləri

Aşağıdakı cədvəl 10 aktiv iştirakçı və 4 əsas LLM provayderi üzrə gözlənilən aylıq istehsalat (Production) həcmini və 27–30 noyabr icra mərhələsini əks etdirir. Prompt keşləmə (prompt caching) mexanizminin təxminən 40–50% giriş tokenlərinə tətbiq olunacağı fərz edilir.

Provayder və Model	Təyinat və Rollar	Aylıq Giriş (Input)	Aylıq Çıxış (Output)	Təxmini Aylıq Xərc (USD)	İcra Fazası (27–30 Noyabr)
Claude (Sonnet 3.7 / 5.5)	PM (BRD-003 Faiq), Sistem sinxronizasiyası, Backend/Frontend arxitektura	~18.0M token	~4.5M token	$112.00	$24.50
OpenAI (GPT-4o / GPT-5)	Documentation (Mulan), Kommersiya və QA test ssenariləri (Fəridə)	~12.5M token	~3.2M token	$78.50	$16.80
Google Gemini (Pro / Hydrogen / Neon)	Resurs İdarəsi (BRD-001), Təhlükəsizlik (BRD-004), AI Research (Emilya)	~22.0M token	~5.0M token	$64.00	$15.20
DeepSeek (R1 DeepThink / V3)	CTO (BRD-002 Əlyağa), Hardware/Networking (Hüseyn), dərin məntiq	~16.0M token	~4.8M token	$26.50	$6.50
CƏMİ (AI API)	Bütün aktiv agentlər və rollar üzrə	~68.5M token	~17.5M token	$281.00 / ay	$63.00
2. İnfrastruktur və Avadanlıq Xərcləri

İnfrastruktur xərcləri birdəfəlik fiziki avadanlıq alışlarına (CAPEX) və aylıq bulud/təhlükəsizlik xidmətlərinə (OPEX) bölünür.

Kateqoriya	Komponent və Texniki Spesifikasiya	Təyinat	Birdəfəlik CAPEX (USD)	Aylıq OPEX (USD)
Edge Gateway	Raspberry Pi 5 (8GB RAM, NVMe HAT + 256GB SSD, rəsmi qida bloku)	Lokal ev qovşağı, ilkin səs/sensor emalı	$145.00	—
Edge Ehtiyat / Hesablama	Industrial Mini PC / SBC (Intel N100, 16GB RAM, 512GB SSD)	Lokal LLM/STT/TTS və fail-stop nəzarət modulu	$210.00	—
Şəbəkə və Sensor	Zigbee 3.0 / Matter USB Koordinator, PoE Switch (5-port)	Qurğulararası lokal izolyasiya edilmiş şəbəkə	$55.00	—
Cloud Backend & Relay	VPS (4 vCPU, 8GB RAM, 160GB NVMe) + WebSocket Relay	Mərkəzi API şlüzü və real-vaxt mesajlaşma	—	$28.00
Verilənlər Bazası & Backup	Managed PostgreSQL + S3-uyğun şifrələnmiş ehtiyat nüsxə (100GB)	ADR-003 yaddaş qatları və WORM audit arxivi	—	$18.00
Təhlükəsizlik və KMS	Cloud KMS (açar idarəetməsi), mTLS sertifikatları, VPN/Tunnel	Crypto-shredding DEK açarları və sıfır-etibar tuneli	—	$12.00
CƏMİ (İnfrastruktur)	Fiziki Edge + Bulud və Təhlükəsizlik	—	$410.00	$58.00 / ay
3. Resursların İdarəsi və Rate-Limit Qaydaları

Birinci dalğanın bağlanması və ikinci dalğaya keçid zamanı büdcə aşımının qarşısını almaq üçün hər bir rol üzrə gündəlik sərt limitlər (hard-cap) müəyyən edilib.

Gündəlik Sorğu və Token Kvotaları (Rollar üzrə)
Rol Kodu və İştirakçı	Əsas Model	Gündəlik Sorğu Limiti	Gündəlik Token Kvotasının Həddi	Rate-Limit (RPM)
BRD-001 (Səadət — Resurs)	Gemini Pro / Hydrogen	120 sorğu/gün	450,000 token	15 RPM
BRD-002 (Əlyağa — CTO)	DeepSeek R1 / V3	150 sorğu/gün	600,000 token	20 RPM
BRD-003 (Faiq — PM)	Claude Sonnet 3.7 / 5.5	180 sorğu/gün	550,000 token	20 RPM
BRD-004 (Yasir — Security)	Gemini Pro / Claude Sonnet	100 sorğu/gün	400,000 token	15 RPM
TM-AI-001 (Emilya — AI Research)	Gemini Hydrogen / DeepSeek R1	160 sorğu/gün	650,000 token	20 RPM
TM-DOC-001 (Mulan — Docs)	OpenAI GPT-4o / GPT-5	110 sorğu/gün	350,000 token	15 RPM
TM-HWNET-001 (Hüseyn — HW/Net)	DeepSeek V3 / R1	100 sorğu/gün	350,000 token	15 RPM
TM-QA-001 (Fəridə — Testing/QA)	OpenAI GPT-4o / Gemini Neon	90 sorğu/gün	300,000 token	15 RPM
TM-BE-001 & TM-FE-001 (Dalğa 2)	Claude Sonnet / DeepSeek V3	250 sorğu/gün (ümumi)	850,000 token (ümumi)	30 RPM
İcra Büdcəsi (30 Noyabr Təhvilinə Qədər) vs İstehsalat (Production) Büdcəsi
Xərc Maddəsi	İcra Büdcəsi (27–30 Noyabr — 4 gün)	İstehsalat Büdcəsi (Aylıq Sabit)	Qeyd və Əhatə Dairəsi
AI API Token Xərcləri	$63.00	$281.00	İcra fazasında yalnız Dalğa 1 və arxitektura təsdiqi aktivdir
Cloud və Təhlükəsizlik (OPEX)	$11.60	$58.00	4 günlük proporsional bulud və KMS istifadəsi
Fiziki Avadanlıq (CAPEX)	$410.00 (və ya $0.00)	$0.00 (amortizasiya xaric)	30 noyabr təhvili yalnız sənəd/simulyasiya olarsa CAPEX təxirə salınır
Ara Cəm (Ehtiyatsız)	$484.60 (avadanlıqsız: $74.60)	$339.00 / ay	—
4. Risk və Ehtiyat Büdcəsi

Gözlənilməz API trafik sıçrayışları, DeepSeek R1 kimi "reasoning" modellərində uzun düşünmə zəncirləri (thinking tokens) və əsas provayder kəsintisi zamanı ehtiyat (fallback) modellərə avtomatik keçid üçün 20% ehtiyat fondu nəzərdə tutulur.

Risk Ssenarisi	Təsir Ehtimalı	Ehtiyat Mexanizmi	Ehtiyat Fondu (İcra — 4 gün)	Ehtiyat Fondu (Aylıq Production)
Reasoning Token Partlayışı	Orta	Düşünmə tokenlərinə sərt max_tokens limiti	$6.30	$28.10
Provayder Fallback Keçidi	Aşağı–Orta	DeepSeek/Gemini kəsintisində Claude/GPT-4o yönləndirməsi	$4.20	$22.50
Audit / Re-run Döngüləri	Orta	Security (BRD-004) veto sonrası təkrar arxitektura yoxlamaları	$4.42	$17.20
CƏMİ EHTİYAT (20%)	—	Ümumi əməliyyat xərclərinin 20%-i həcmində bufer	$14.92	$67.80 / ay
Yekun Maliyyə Xülasəsi (Təsdiq Üçün)

30 Noyabr İcra Büdcəsi (Avadanlıq daxil, 20% ehtiyatla): $499.52

30 Noyabr İcra Büdcəsi (Yalnız API + Cloud + 20% ehtiyat, fiziki alışsız): $89.52

Tam İstehsalat (Production) Aylıq Büdcəsi (20% ehtiyatla): $406.80 / ay

---

## 5. Dalğa 2 (S2) Kvota, Qənaət Rejimi və Büdcə Yenilənməsi (TSK-027)

*Tarix: 28 Noyabr 2026 | Tərtib edən: Səadət xanım (`BRD-001`)*

### 5.1. Model Üzrə S2 Kvota və Qənaət Rejimi Matrisi

| Model | Təyinatlı Rollar | S2 Rejimi | Gündəlik Sorğu Limiti (RPM / RPD) | Maksimum Token Büdcəsi (S2 Cəmi) | Təxmini S2 Xərci (USD) | Fallback Qaydası |
|---|---|---|---|---|---|---|
| **Claude Sonnet** | Yalnız `BRD-003` (Faiq) | Sərt Qənaət | 3 RPM / 25 RPD | 150K Input / 50K Output | $1.20 | Kvotanın 80%-də (20 sorğu) və ya 429 xətasında dərhal Gemini 2.5 Pro-ya keçir. |
| **Claude Haiku 4.5** | `TM-FE-001` (Murad), `BRD-004` | Standart İcra | 30 RPM / 600 RPD | 2.5M Input / 800K Output | $6.00 | Prompt Caching aktivdir (sistem promptu 90% endirimlə); limit aşımında DeepSeek V3.2. |
| **DeepSeek V3.2 / R1** | `TM-BE-001` (Rəşad), `BRD-002`, `TM-HWNET-001` | Yüksək Həcm | 60 RPM / Limitsiz | 8.0M Input / 3.0M Output | $7.80 | Əsas yükdaşıyıcı model; API gecikməsi 15 san-dən çox olarsa Gemini 2.5 Flash. |
| **Gemini 2.5 Pro** | `BRD-001`, `TM-AI-001` + Fallback | Analitik / Ehtiyat | 15 RPM / 300 RPD | 2.0M Input / 600K Output | $8.50 | Sonnet-in əsas sığorta hovuzu; limit dolduqda Gemini 2.5 Flash. |
| **Gemini 2.5 Flash** | `AGT-000`, `TM-DOC-001`, `TM-QA-001` | Sürətli Axın | 100 RPM / 1500 RPD | 6.0M Input / 1.5M Output | $2.10 | Orkestrasiya və sənəd yoxlaması; aşağı xərcli əsas kanal. |
| **Ehtiyat API Buferi** | Bütün S2 Komandası | Təcili Rezerv | — | Gözlənilməz debug/retry üçün | $8.90 | Yalnız BRD-001 (Səadət) və ya USR-001 təsdiqi ilə açılır. |

### 5.2. Claude Sonnet Sərt Qənaət Protokolu (Circuit Breaker)

```yaml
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
```

### 5.3. Ümumi İcra Büdcəsi Balansı (Yenilənmiş Xülasə)

| Büdcə Maddəsi | Təsdiqlənmiş Limit (USD) | Dalğa 1 (D1) İstifadə | Dalğa 2 (S2) Ayrılan | Dalğa 3 (D3 — QA/Sec) Rezervi | Qalıq / Status |
|---|---|---|---|---|---|
| **API Token Büdcəsi (Əsas)** | $63.00 | $14.20 | $25.60 | $14.30 | $8.90 (S2 Ehtiyat Buferi) |
| **İnfrastruktur (CAPEX + İcra OPEX)** | $353.27 | $336.00 (Avadanlıq) | $10.00 (VPS/Test) | $7.27 | Təsdiqlənmiş CAPEX daxil |
| **20% Ümumi Risk Buferi** | $83.25 | $0.00 | $15.80 (Dondurulub) | $67.45 | Toxunulmaz rezerv |
| **CƏMİ LAYİHƏ İCRA BÜDCƏSİ** | **$499.52** | **$350.20** | **$51.40** | **$89.02** | Tam nəzarət altındadır |
