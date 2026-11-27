SI-HOME — HW↔NET İNTERFEYS MÜQAVİLƏSİ v0.1 (QARALAMA)

Göndərən: Yasir (TM-HWNET-001) | Tarix: 2026-11-27 | Status: Qaralama — Q-T5 protokol dəqiqləşməsini gözləyir | Təhvil: 30 noyabr 2026
Qeyd: Aşağıdakı port/protokol dəyərləri təklifdir, "təsdiqlənmiş" deyil. CTO (BRD-002) təsdiqi və Q-T5 nəticəsi ilə dəqiqləşəcək. Ölçülmüş test nəticəsi deyil — hədəf büdcəsidir.

1. HARDWARE ↔ NETWORKING İNTERFEYS MÜQAVİLƏSİ
1.1 Ümumi prinsiplər

Transport: JSON-RPC 2.0 (request/response) + event axını (pub/sub).

Model: yalnız capability əsaslı — cihaz tipi deyil, cap_id müqaviləsi.

Sərhəd: Backend/ Frontend birbaşa cihaza müraciət etmir; yalnız Gateway → DAL adapteri üzərindən.

Versiya: hər mesajda schema_version; geriyə uyğunluq qorunur.

1.2 Əsas metodlar (RPC)
Metod	İstiqamət	Təyinat
device.capabilities.list	Backend → DAL	Cihazın bacarıq kataloqu
device.status.get	Backend → DAL	Vəziyyət/health snapshot
device.telemetry.subscribe	Backend → DAL	Telemetriya axınına abunə
device.command.execute	Backend/Gateway → DAL	İcra əmri
device.event	DAL → Gateway (push)	Vəziyyət dəyişikliyi / nasazlıq
1.3 Mesaj strukturu (nümunə)

Status:

json
Copy
Download
{
  "schema_version": "0.1",
  "device_id": "dev-a-014",
  "segment": "A",
  "state": "online",
  "capabilities": ["sensor.motion", "sensor.temperature"],
  "health": { "rssi_dbm": -58, "battery_pct": 92, "uptime_s": 86400 },
  "last_seen": "2026-11-27T00:55:12Z",
  "degraded": false
}

Telemetriya (event):

json
Copy
Download
{
  "schema_version": "0.1",
  "method": "device.event",
  "params": {
    "device_id": "dev-a-014",
    "cap_id": "sensor.motion",
    "value": true,
    "unit": null,
    "ts": "2026-11-27T00:55:12.340Z",
    "seq": 10241,
    "quality": "good"
  }
}

İdarəetmə əmri:

json
Copy
Download
{
  "schema_version": "0.1",
  "jsonrpc": "2.0",
  "id": "cmd-7f3a-001",
  "method": "device.command.execute",
  "params": {
    "device_id": "dev-b-007",
    "cap_id": "actuator.light.set",
    "args": { "state": "on", "level": 80 },
    "qos": { "max_latency_ms": 50, "fallback": "hold_last" },
    "idempotency_key": "7f3a-001",
    "auth_ref": "tok-scoped-***"
  }
}

Cavab:

json
Copy
Download
{
  "jsonrpc": "2.0",
  "id": "cmd-7f3a-001",
  "result": {
    "status": "executed",
    "applied_state": { "state": "on", "level": 80 },
    "latency_ms": 18,
    "degraded": false
  },
  "error": null
}

Xəta kodları (qaralama): -32001 capability dəstəklənmir · -32002 auth uğursuz · -32003 timeout · -32004 degraded rejimdə icazəsiz əmr · -32005 fiziki nasazlıq.

1.4 Seqmentlər üzrə marşrutlaşdırma və port tələbləri
Seqment	Tərkib	VLAN (təklif)	Şəbəkəyə çıxış	Port/protokol (təklif, Q-T5 gözləyir)
A	Kritik sensorlar + lokal edge	VLAN 10	Yalnız Gateway (şərq-qərb)	UDP 5000–5099 (telemetriya, aşağı gecikmə) · TCP 8883 (mTLS idarəetmə)
B	Məişət cihazları	VLAN 20	Yalnız Gateway	UDP 5100–5199 · TCP 8883 (mTLS)
C	Kənar/qonaq cihazlar	VLAN 30	Yalnız internet + captive portal	DNS 53 · DHCP · TCP 5200–5299 (portal, məhdud)

Marşrutlaşdırma qaydaları:

Default deny — seqmentlər arası bütün trafik bloklanır; yalnız Gateway marşrutlaşdırır (policy enforcement point).

A → B yalnız Gateway-də qərar qəbulundan sonra icra əmri kimi keçir; birbaşa A↔B və ya A↔C trafiki yoxdur.

C seqmenti A/B-yə heç bir halda çıxış almır; internetə yalnız NAT + filtr.

Broadcast/multicast yalnız öz seqmenti daxilində; seqmentlər arası yayım qadağandır.

Edge/cloud sərhədi Gateway-dədir; WAN kəsiləndə seqmentlər lokal qalır.

2. SUB-100ms GECİKMƏ BÜDCƏSİ
2.1 End-to-end hədəf bölgüsü (A seqmenti, real-time zolaq)
#	Mərhələ	Hədəf (ms)	Qeyd
1	Sensor sampling + hadisə aşkarlama	≤10	cihaz səviyyəsi
2	DAL adapteri: normalize + validate	≤5	lokal edge
3	A seqmenti → Gateway (şəbəkə)	≤5	VLAN 10, UDP
4	Gateway: policy + qərar	≤20	edge qərarı, offline qabiliyyətli
5	Gateway → aktuator (şəbəkə)	≤5	B/A seqmenti
6	Aktuator əmri + fiziki icra	≤25	cihaz səviyyəsi
	Cəmi (worst-case hədəf)	≤70	
	Ehtiyat (margin)	30	şəbəkə variasiyası + auth overhead
	End-to-end hədəf	≤100	

Qeyd (dünənki riskə cavab): Təhlükəsizlik overhead-ı büdcəyə daxildir — A seqmentində yüngül lokal auth (sessiya tokeni, mTLS handshake əvvəlcədən), ağır yoxlama Gateway-də. Bu, gecikmə/təhlükəsizlik gərginliyini həll edir; ölçmə testi ilə sübut tələb olunur (hələ icra olunmayıb).

2.2 Offline / degraded rejim — fail-safe

Aşkarlama: Gateway WAN itkisini ≤1s-də qeyd edir; degraded=true bütün mesajlarda.

Davranış: Gateway lokal qaydalar dəsti ilə işləyir (bulud olmadan); DAL adapterləri lokal qalır.

Fail-safe prinsipi (nümunə, cihaz-spesifik deyil):

Təhlükəsizlik kilidləri → fail-secure (kilidli qalır).

Su/qaz klapanları → bağlı vəziyyət.

İşıq/iqlim → son sabit vəziyyət (hold_last).

Naməlum vəziyyət → təhlükəsiz default + istifadəçiyə bildiriş.

Maksimum gecikmə həddi (offline): lokal zolaqda ≤120ms (100ms + 20ms margin); watchdog timeout 500ms — cavab yoxdursa fail-safe tətbiq olunur.

Bərpa: WAN qayıdanda vəziyyət sinxronizasiyası, konflikt həlli qaydası (lokal vəziyyət prioritet, audit qeydi ilə).

3. BACKEND və TƏHLÜKƏSİZLİK ÜÇÜN İNTERFEYS TƏLƏBLƏRİ
3.1 Backend komandasına (TM-.../Backend)

Yalnız Gateway API istifadə etsin — cihaza birbaşa müraciət qadağandır.

Sxem versiyalaşdırma (schema_version) və geriyə uyğunluq tələbi.

İdempotentlik: hər əmrdə idempotency_key; təkrar əmrlər təsirsiz.

State modeli: cihaz vəziyyəti üçün vahid model (online/offline/degraded/fault); UI yalnız bu modeli göstərir.

Event axını: seq monotonik; quality sahəsi (good/degraded/stale) UI-da göstərilməlidir.

Backpressure: abunə axınında limit; itki halında stale işarəsi.

Vaxt sinxronizasiyası: NTP; ts UTC ISO-8601.

Data sərhədi: telemetriya saxlanması Konseptin "istifadəçi tam idarəsi" tələbinə uyğun (retention + silmə protokolu).

3.2 Təhlükəsizlik komandasına (BRD-004)

Cihaz identifikasiyası: hər cihaza unikal credential; paylaşılan açar qadağandır; mTLS (təklif).

Capability-scoped token: hər əmr yalnız icazəli cap_id üzrə; auth_ref ilə izlənir.

Şəbəkə siyasəti: default deny, mikro-seqmentasiya (A/B/C), yalnız Gateway keçid nöqtəsi.

Port minimallaşdırma: yalnız cədvəldəki portlar; qalanı bağlı.

Audit: hər idarəetmə əmri loglanır (kim, nə, nə vaxt, nəticə).

Fiziki sərhəd: debug portları bağlı; firmware imzası (hardware tərəfi ilə koordinasiya).

Gecikmə büdcəsi ilə uyğunluq: auth addımları A seqmentində ≤5ms; daha ağır yoxlama Gateway-də.

Degraded rejimdə təhlükəsizlik: offline-da da auth qüvvədə qalır; "offline = authsuz" qadağandır.

Növbəti addım: Bu qaralamanın CTO (BRD-002) təsdiqi, sonra Backend və Security ilə interfeys razılaşması. Ölçmə testləri (gecikmə büdcəsi sübutu) hələ icra olunmayıb — plan üzrə ayrıca təqdim ediləcək.
Eskalasiya: Yoxdur; açıq məsələ — Q-T5 protokol seçimi (portların dəqiqləşməsi ondan asılıdır).