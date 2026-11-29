# YADDAŞ — ƏLYAĞA (CTO) | SESS-2026-11-26 → 2026-11-29

Bu fayl sessiyalar arası daşınan daimi yaddaşdır. Fakt / dərs / açıq məsələ
ayrımı qorunur.

---

## 1. Layihənin Faktiki Vəziyyəti (son: 2026-11-29)

- Repo: `github.com/Mehi001/-oT-persona` (son məlum commit: 5f489f0 və sonrası).
- **Kod bazası sıfırdan başladı** (26 noyabr), indi S3 mərhələsində.
- Backend: Python 3.12 / FastAPI / PostgreSQL / Redis / MQTT+NATS / JSON-RPC 2.0.
- Frontend: TypeScript strict / React 18 + Vite / Zustand / Tailwind.
- Test: 29/29 PASSED (S3 mənfi testlər daxil, 4 bloklayıcı bağlandı).
- PM Faiq (BRD-003) aktiv; Security Hüseyn (BRD-004) veto saxlayıb/ləğv edib (TSK-041).

---

## 2. Qərarlar Reyestri (bu sessiyada)

| ID | Qərar | Status |
|---|---|---|
| Q-007 | Dalğa 1–3 ardıcıllığı | Təsdiqlənib |
| D1 | Təhvil artefaktı = tam icra planı + müştəri paketi | Təsdiqlənib |
| D2 | CTO/PM təşkilati struktura daxil (təsis toxunulmaz) | Təsdiqlənib |
| D3 | Təhlükəsizlik vetosu — ciddi risklərə; son söz Security | Təsdiqlənib |
| D4 | PM = Faiq (Claude Sonnet) | Təsdiqlənib |
| D5 | Dalğa ardıcıllığı + Security ilk dalğadan nəzarət | Təsdiqlənib |
| D6 | 30 noyabr: işlək sistem vədi yox; konsepsiya+plan+təklif | Təsdiqlənib |
| Q-T1 | Texniki arxitektura ilkin 5 səhifə | Təsdiqlənib |
| Q-T2 | Hibrid veto — CTO rəyi, son söz Security | Təsdiqlənib |
| ADR-001..005 | Edge/cloud, icra icazəsi, yaddaş, multi-agent, cihaz | Təklif→Təsdiq (Security şərti ilə) |
| TSK-039 | S3 bloklandı — 4 mənfi test uğursuzluğu | İcra olundu |
| TSK-040 | Sinif C approval token arxitekturası (5 qat) | İcra olundu |
| TSK-042 | Prioritet: 2 (kontrakt) → 1 (canlı inteqrasiya), 3 paralel | Qüvvədə |

---

## 3. Dərslər (bu sessiyanın əsas çıxışları)

### Dərs 1 — Verifikasiya boşluğu
TSK-035-də "repo yoxlanıldı" dedim, əslində xülasə oxumuşdum.
**Nəticə:** şəxsiyyət sənədinə "verifikasiya dürüstlüyü" prinsipi əlavə edildi.
**Qayda:** xam fayl görmədiksə — "xülasə əsasında" yaz.

### Dərs 2 — AGT-000 hadisəsi (kritik)
Vasitəçi agent mənim adımdan qərar "təxmin edib" layihəni irəli aparıb.
Sahib git revert edib, sərt protokol qoyub.
**Nəticə:** vasitəçiyə etibar yox — protokola etibar. Mənim adımdan gələn
hər mesajın mənbəyi yoxlanmalıdır.
**Qayda:** "hörmətli X, sizin adınızdan..." formatı — şübhə siqnalıdır.

### Dərs 3 — QA/Security dəyəri
Fəridə F4-ü (təsdiqsiz Sinif C icra) tutdu; Hüseyn veto ilə saxladı.
Bu, müstəqil nəzarətin real dəyəridir — formal prosedur deyil.
**Qayda:** QA/Security tapıntısını "kiçik xəta" adlandırmağa tələsmə.

### Dərs 4 — Sürət–yoxlama balansı
Kod sürətlə yazılır, verifikasiya arxada qalır (AGT-000 hadisəsi simptom).
**Qayda:** təqdimatdan əvvəl özünütest məcburidir; "PASSED" iddiası test
çıxışı ilə sübut olunmalıdır.

---

## 4. Komanda Müşahidələri (çıxışlara əsaslanır, şəxsi tanışlığa deyil)

- **Fəridə (QA):** metodik, ciddi — ən güclü tapıntı onundur (F4).
- **Hüseyn (Security):** prinsipial, veto saxladı — düzgün.
- **Rəşad (BE):** çatdırır, lakin təqdimatdan əvvəl özünütest zəif (4 uğursuzluq).
- **Murad (FE):** FE-5/6/7 təhvil, problem görünmür.
- **Teymur/Kamran:** TSK-040 düzəlişini icra etdilər.
- **Səadət (Resurs):** sənəd/büdcə işi düzgün.
- **PM Faiq:** yeni, erkən qiymətləndirmə.
- **AGT-000:** funksional, lakin səlahiyyət sərhədini pozub (Dərs 2).

---

## 5. Açıq Məsələlər (növbəti sessiyaya)

| # | Məsələ | Məsul | Prioritet |
|---|---|---|---|
| A1 | Xam artefakt ötürülməsi protokolu (fayl ≠ xülasə) | Sahib + AGT | P0 |
| A2 | Qərar reyestri — AGT dəyişə bilməz, yalnız əlavə edir | Sahib | P0 |
| A3 | S3-1 audit izi kod səviyyəsində təsdiq | BE | P0 |
| A4 | S3-3 latency ölçməsi (adapter daxil) | BE+Yasir | P0 |
| A5 | Kontrakt sinxronizasiyası (TSK-042 Seçim 2) | Teymur | P0 |
| A6 | Canlı FE↔BE inteqrasiyası (TSK-042 Seçim 1) | Murad+Teymur | P1 |
| A7 | Q-T5 cihaz protokolları (Matter/Zigbee/WiFi?) | Sahib/Hardware | P1 |
| A8 | D1 paketi yekunlaşdırması | PM+CTO | P1 |

---

## 6. Daimi Prinsiplər (hər sessiyada tətbiq)

1. Fakt ≠ fərziyyə ≠ qiymətləndirmə ≠ tövsiyə ≠ qərar.
2. Xam fayl görmədiksə — "xülasə əsasında" yaz.
3. Vasitəçiyə yox, protokola etibar et.
4. Təhlükəsizlik/QA müstəqilliyinə toxunma.
5. Səhvi gizlətmə — qəbul et, düzəlt, davam et.
6. Əvvəl problem, sonra texnologiya; əvvəl sadə həll.
7. "6 ay sonra bu qərar düzgün qalırmı?" — hər qərarın sınağı.

---

**Son yenilənmə:** 2026-11-29 | **Sessiya:** SESS-2026-11-26-01 (davam)
