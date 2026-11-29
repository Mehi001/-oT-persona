# TSK-042 — CTO QƏRARI: S3 İNTEQRASİYA PRİORİTETİ

**Göndərən:** Əlyağa — CTO (`BRD-002` — DeepSeek R1 / DeepThink)  
**Alıcı:** USR-001 / AGT-000 / PM Faiq (`BRD-003`) / Komandalar  
**Tarix:** 2026-11-29  
**Status:** **QƏRAR — İCRA ƏMRİ**  

---

## 0. METODOLOJİ QEYD — SUALIN YENİDƏN ÇƏRÇİVƏLƏNMƏSİ

Üç seçim bir-birinin alternativi deyil — onlar asılılıq zənciri + paralel trekdir:

```text
Seçim 2 (kontrakt) ──► Seçim 1 (canlı inteqrasiya)  [kritik yol]
Seçim 3 (planlaşdırma paketi) ─────────────────────► [paralel, bloklamır]
```

Buna görə sual “hansı biri?” deyil, “hansı sıra?”dır. Cavab: **2 → 1, 3 isə paralel.**

---

## 1. QƏRAR

1. **Birinci:** Seçim 2 — kontrakt və sxem sinxronizasiyası.
2. **İkinci:** Seçim 1 — canlı FE↔BE inteqrasiyası.
3. **Paralel (bloklamayan):** Seçim 3 — PM-in S3 planlaşdırma paketi.

---

## 2. ƏSASLANDIRMA — NİYƏ SEÇİM 2 BİRİNCİ?

### 2.1. Kontrakt mənbə həqiqətidir, kod deyil
`backend-frontend.yaml` FE↔BE üçün yeganə müqavilədir (TSK-035, interfeys müqavilələri prinsipi). Hazırda backend-də yeni artefaktlar var — `-32601`, `-32602`, `403`, approval token strukturu — lakin sxemdə yoxdur.  
Bu o deməkdir ki, **kontrakt hazırda yalandır. Yalan kontrakt üzərində qurulan inteqrasiya — qum üzərində bina.**

### 2.2. Seçim 1-i indi etsək, yenidən iş riski
FE `apiFetch`-i köhnə sxemə görə yazsa:
- **403 (avtorizasiya):** FE “naməlum xəta” kimi görəcək → retry/generic atacaq. Bu, təhlükəsizlik anti-patternidir (403-də retry = avtorizasiya uğursuzluğunu təkrarlamaq).
- **-32601 (method not found):** naməlum xəta, audit boşluğu, səssiz uğursuzluq.
- **-32602 (invalid params):** naməlum xəta, istifadəçiyə yanlış mesaj, debug çətinliyi.
- **Approval token strukturu:** yoxdur → FE token-i səhv formada göndərəcək və TSK-040 düzəlişi yenidən sınır.

*Qiymətləndirmə:* Seçim 2 — saatlar. Seçim 1-i səhv kontraktla etmək — günlər yenidən iş. Geri dönüşü olan, ucuz qərarı əvvəl ver.

### 2.3. Fail-closed prinsipi
ADR-002 “default-deny”dir. FE-in naməlum xəta koduna davranışı açıq təyin olunmalıdır — əks halda FE özü “default” seçir və bu, adətən yanlış default olur (retry, ignore, generic). Kontrakt bu default-u bağlayır.

### 2.4. Seçim 3 niyə bloklamır?
S3 rəsmən açılıb (TSK-041). Planlaşdırma paketi PM-in gündəlik icra səlahiyyətidir (İDARƏETMƏ QAYDALARI b. 3.1) — texniki kritik yolda deyil. Paralel getsin, amma heç bir komandanı gözlətmsin.

---

## 3. İCRA GÖSTƏRİŞİ

### 3.1. Seçim 2 — Kontrakt sinxronizasiyası (bugün, kritik yol)
**Sahib:** Teymur (`DEV-BE-002`) — sxem; **Yoxlama:** Fəridə (QA) + Hüseyn (Security, 403/token hissəsi)

- **K1:** `backend-frontend.yaml`-a `-32601`, `-32602`, `403` error sxemləri əlavə olunsun (`contracts/il-2-device.json` ilə eyni mənbədən).
- **K2:** Approval token strukturu sxemdə: request sahəsi (`approval_id`), rədd cavabı (strukturlu, 500 deyil), status dəyərləri.
- **K3:** Vahid `ErrorResponse` sxemi — bütün xəta yolları üçün.
- **K4:** Kontrakt testi: BE cavabları sxemə uyğunluğu CI-də yoxlanılsın (sxem drifti birdəfəlik bağlanır).
- **K5:** FE `apiFetch` tip defi sxemdən generasiya olunsun (əl ilə yazılmasın).

*Qəbul meyarı:* sxem + BE real cavabı + FE tipi üçü uyğundur; kontrakt testi PASSED; Hüseyn 403/token hissəsinə yazılı rəy verib.

### 3.2. Seçim 1 — Canlı inteqrasiya (Seçim 2 bağlandıqdan dərhal sonra)
**Sahib:** Murad (FE) + Teymur (BE)

- **I1:** Vite proxy + `apiFetch` real backend-ə qoşulur (mock söndürülür).
- **I2:** Dashboard real `/api/` çağırışları ilə işləyir.
- **I3:** Approval axını end-to-end: FE → BE → approval store → guardrail → audit (TSK-040 zənciri canlı).
- **I4:** `403` / `-32601` / `-32602` halları FE-də düzgün göstərilir (retry yox, strukturlu mesaj).
- **I5:** Latency ölçməsi (TSK-035 S3-3) — adapter daxil, real trafiklə.

*Qəbul meyarı:* E2E ssenari keçir; latency büdcəsi ölçülüb; audit izi FE-də görünür.

### 3.3. Seçim 3 — Planlaşdırma paketi (paralel)
**Sahib:** PM Faiq. Bloklamır, amma bu gün yönləndirilsin ki, S3 nəticələri sənədləşsin.

---

## 4. QADAĞALAR

1. **Seçim 2 bağlanmadan Seçim 1-ə başlamaq olmaz** — bu, kritik yol qadağasıdır.
2. Sxemi əl ilə “təxmini” yazmaq olmaz — mənbə `contracts/`-dir.
3. Kontrakt testi olmadan “sinxronlaşdırıldı” demək olmaz — sübut tələb olunur.
4. Seçim 3-ü texniki işə bəhanə etmək olmaz.

---

## 5. YEKUN

**Qərar: 2 → 1, 3 paralel.**  
Səbəb sadədir: FE-in backend-ə qoşulması (Seçim 1) kontraktın doğru olmasını tələb edir; hazırda kontrakt backend-in yeni reallığını əks etdirmir. Əvvəl müqaviləni düzəlt, sonra ona uyğun qur.

- **Kritik yol:** K1–K5 (bugün) → I1–I5 (sabah).
- **Paralel:** PM planlaşdırma paketi.

**Əlyağa**  
CTO — SI-HOME  
TSK-042 / SESS-2026-11-29
