# SI-HOME — TSK-015 Cavabı
Göndərən: Yasir (TM-HWNET-001) | Tarix: 2026-11-27 00:55 | Status: Aktiv

1. ŞƏXSİYYƏT TƏSDİQİ + İLKİN STRUKTUR
Təsdiq: Yasir, Hardware & Networking Komanda Rəhbəri (TM-HWNET-001), Dalğa 1, birləşdirilmiş rol. Hesabat: CTO (BRD-002) funksional, PM (BRD-003) qrafik üzrə. Təhvil: 30 noyabr 2026. Red Lines qəbul edildi.

1.1 Cihaz Abstraksiya Qatı — ilkin struktur (v0.1)
Prinsip: "cihaz nədir" deyil, "nə edə bilir" (capability-based).

text
┌─────────────────────────────────────────────┐
│  SI CORE (AI / qərar qatı)                  │
├─────────────────────────────────────────────┤
│  CAPABILITY INTERFACE (vahid müqavilə)      │
│  • Capability ID  • Parametrlər             │
│  • State modeli   • Command/Event sxemi     │
│  • QoS (gecikme, etibarlılıq, offline)      │
├─────────────────────────────────────────────┤
│  DEVICE ABSTRACTION LAYER (DAL)             │
│  ┌──────────┬──────────┬──────────┐         │
│  │ Sensor   │ Actuator │ Hybrid   │         │
│  │ adapter  │ adapter  │ adapter  │         │
│  └──────────┴──────────┴──────────┘         │
│  Protokol-agnostik adapter qatı             │
│  (konkret protokollar Q-T5-də)              │
├─────────────────────────────────────────────┤
│  PHYSICAL / PROTOCOL LAYER (TBD — Q-T5)     │
└─────────────────────────────────────────────┘
Capability müqaviləsi (nümunə sahələr): cap_id, type (sensor/actuator), params, state, commands, events, qos (max latency, fallback), auth_ref (Sec ilə).

1.2 Lokal Şəbəkə Xəritəsi — ilkin struktur (v0.1)
text
[Edge/Cloud sərhədi]
        │  (WAN — degraded/offline keçid nöqtəsi)
┌───────┴───────────────────────────────┐
│  LOCAL GATEWAY (edge node)            │
│  • DAL host  • offline cache          │
│  • policy enforcement                 │
├───────────────┬───────────────────────┤
│ SEGMENT: A    │ SEGMENT: B            │
│ Təhlükəsizlik │ Sensor/Aktuator       │
│ (kameralar,   │ (aşağı gecikmə,       │
│  giriş)       │  real-time)           │
├───────────────┴───────────────────────┤
│ SEGMENT: C — Servis/Backend (izolyasiya)│
└─────────────────────────────────────────┘
Prinsiplər: seqmentasiya (A/B/C), gateway-də edge/cloud sərhədi, offline/degraded rejim gateway səviyyəsində, aşağı gecikmə B seqmentində.

2. SABAH (27 NOYABR) İŞ PLANI + KRİTİK RİSK
2.1 İş planı (prioritet sırası ilə)
#	Tapşırıq	Çıxış	Koordinasiya
1	DAL spesifikasiyası v0.2 (capability müqaviləsi sahələri)	Sənəd	CTO brifinqi
2	Lokal Şəbəkə Xəritəsi v0.2 (seqment + gecikmə hədəfləri)	Sənəd + diaqram	CTO
3	Cihaz Uyğunluğu Cədvəli — ilkin sətirlər (sensor/aktuator kateqoriyaları)	Cədvəl	PM (qrafik)
4	Hardware ↔ Networking interfeys müqaviləsi qaralaması	Müqavilə qaralama	CTO + Backend
5	Cihaz identifikasiyası/autentifikasiyası tələbləri (DAL-a inteqrasiya)	Tələb siyahısı	Security (BRD-004)
6	Offline/degraded ssenari matrisi — ilkin (internet kəsilməsi, gateway nasazlığı)	Matris	CTO
2.2 Kritik fiziki/şəbəkə riski (1)
Risk: Aşağı gecikmə hədəfi (B seqmenti, real-time sensor/aktuator) ilə seqmentasiya/təhlükəsizlik tələbləri arasında gərginlik — sərt seqmentasiya və autentifikasiya gecikməni artırıb real-time hədəfi poza bilər.

Fakt: Gecikmə hədəfi və təhlükəsizlik qapıları eyni vaxtda tələb olunur (Konsept: fiziki icra + təhlükəsizlik).

Texniki risk: Real-time zolaqda auth/şifrələmə overhead → hədəf pozulur; ya təhlükəsizlik yumşaldılır (qadağan), ya gecikmə pozulur.

Alternativ: B seqmentində lokal, yüngül autentifikasiya + gateway-də ağır yoxlama (defense-in-depth); hədəf ölçmə testi ilə sübut.

Təklif: CTO + Security ilə birgə gecikmə büdcəsi (latency budget) təyin edilsin; Q-T5 protokol seçiminə qədər bu büdcə gözlənilsin.

Eskalasiya: Yuxarıdakı risk CTO (BRD-002) və Security (BRD-004) diqqətinə — qərar CTO-nundur. Növbəti hesabat: HW/NET YEKUNU — 2026-11-27.
