CTO ƏMRİ — DALĞA 2 AKTİVLƏŞDİRMƏ (TM-BE-001, TM-FE-001)

Göndərən: Əlyağa — CTO (BRD-002)
Alıcı: Backend (TM-BE-001), Frontend (TM-FE-001)
Tarix: 2026-11-27 / SESS-2026-11-26-01
Status: İcra əmri — kodlaşdırma başlaya bilər

0. ÜMUMİ PRİNSİP

İdarə heyəti kod yazmır. Bu sənəd əmr xülasəsidir — arxitektura, interfeys müqavilələri və standartlar. Kod yalnız işçi heyəti tərəfindən yazılır. Hər komanda öz modulu daxilində müstəqil işləyir; sərhədlər bu sənədlə müəyyən edilir.

1. TEXNİKİ STEK (təsdiqlənmiş)
Backend (TM-BE-001)
Qat	Texnologiya	Əsaslandırma
Dil/Runtime	Python 3.12	AI Research ilə təbii inteqrasiya; async dəstəyi
Web framework	FastAPI	Async, OpenAPI avtomatik, yüngül
DB	PostgreSQL 16	Yetkin, relational, izolyasiya (schema-per-context)
Cache/real-time	Redis 7	Sürətli state, pub/sub
Mesajlaşma	MQTT (Mosquitto) + NATS	MQTT cihaz qatı (IL-2), NATS daxili servis
API	REST (CRUD) + WebSocket (real-time) + JSON-RPC 2.0 (IL-2 cihaz müqaviləsi)	
Auth	JWT + RBAC	ADR-002 risk sinifləri ilə uyğun
Frontend (TM-FE-001)
Qat	Texnologiya	Əsaslandırma
Dil	TypeScript (strict)	Tip təhlükəsizliyi
Framework	React 18 + Vite	Yetkin ekosistem, sürətli build
State	Zustand (yüngül) + React Query	Over-engineering-dən qaçınma
UI	Tailwind CSS + shadcn/ui	Sürətli, əlçatan
Real-time	WebSocket client	Backend ilə uyğun
Test	Vitest + Playwright	Kontrakt + E2E
Ortaq

Monorepo: pnpm workspaces (FE) + uv/poetry (BE) — ayrı paketlər, vahid repo.

Konteyner: Docker + docker-compose (lokal), deploy sonra.

CI: GitHub Actions (lint, test, build) — Dalğa 3-də tam qurulacaq, indi skelet.

2. QOVLUQ / MODUL STRUKTURU
text
Copy
Download
si-home/
├── backend/
│   ├── app/
│   │   ├── core/              # config, security, logging
│   │   ├── api/               # REST endpoints (v1)
│   │   ├── ws/                # WebSocket handlers
│   │   ├── rpc/               # JSON-RPC (IL-2 cihaz müqaviləsi)
│   │   ├── domain/            # biznes məntiqi
│   │   │   ├── device/        # ADR-005 cihaz abstraksiyası
│   │   │   ├── context/       # ADR-003 yaddaş izolyasiyası
│   │   │   ├── execution/     # ADR-002 avtonom icra + guardrails
│   │   │   └── agent/         # ADR-004 orkestrator
│   │   ├── infra/             # DB, MQTT, Redis adapterləri
│   │   └── guardrails/        # pre-execution gate, audit
│   ├── tests/
│   └── pyproject.toml
├── frontend/
│   ├── src/
│   │   ├── app/               # routing, layout
│   │   ├── features/
│   │   │   ├── dashboard/     # ev statusu
│   │   │   ├── context/       # fərdi yaddaş idarəsi
│   │   │   └── approval/      # C sinfi təsdiq axını
│   │   ├── shared/            # UI, hooks, API client
│   │   └── main.tsx
│   ├── tests/
│   └── package.json
├── contracts/                 # İNTERFEYS MÜQAVİLƏLƏRİ (hər iki komanda oxuyur)
│   ├── il-2-device.json       # Yasir IL-2 (JSON-RPC + error kodları)
│   ├── backend-frontend.yaml  # OpenAPI
│   └── README.md
└── docs/                      # ADR-lər, D1 skeleti

Qayda: contracts/ qovluğu hər iki komanda üçün mənbə həqiqətidir. Dəyişiklik yalnız CTO təsdiqi ilə.

3. GUARDRAILS / IL-2 TƏLƏBLƏRİ
Backend — məcburi

IL-2 uyğunluğu: cihaz əmrləri JSON-RPC 2.0, error kodları -32001…-32005. Yasir IL-2 müqaviləsi contracts/il-2-device.json-dan oxunur.

VLAN xəritələnməsi: Sinif A → VLAN 10, B → 20, C → 30. Backend heç vaxt birbaşa C cihazına əmr göndərmir — pre-execution gate vasitəsilə.

Pre-execution blocking gate (Hüseyn, TSK-018): Sinif B əmrləri icradan əvvəl guardrail yoxlamasından keçir; uğursuz olarsa bloklanır (fail-stop).

Sinif C: insan təsdiqi olmadan heç bir icra yoxdur. Təsdiq axını Frontend ilə müqavilədə.

Audit izi: hər B/C əməliyyatı üçün audit_log (kim, nə, nə vaxt, nəticə).

ADR-003 silmə filtri: kontekst silinməsində sızma filtri məcburi (Hüseyn şərti).

Latency büdcəsi: cihaz əmri <100ms (Yasir IL-2: 70ms worst-case + 30ms margin). Backend öz hissəsində bu büdcəni pozmamalıdır.

Default-deny: açıq icazə olmayan hər şey rədd edilir.

Fail-stop: şübhəli vəziyyətdə sistem dayanır, davam etmir.

Frontend — məcburi

C sinfi təsdiq axını: istifadəçiyə aydın, geri qaytarıla bilən təsdiq UI-ı; təsdiq olmadan əməliyyat göndərilmir.

Fərdi kontekst izolyasiyası: UI-da kontekstlər ayrı görünür; sızma riski yoxdur.

Audit görünürlüğü: istifadəçi öz əməliyyat tarixçəsini görə bilir.

Yaddaş idarəsi: silmə əməliyyatı iki addımlı təsdiq (silmə geri qaytarılmazdır).

Xəta davranışı: backend xətası → istifadəçiyə aydın mesaj, sükutla udulmur.

4. KODLAŞDIRMA STANDARTLARI

Backend: PEP 8, ruff + mypy (strict), test əhatəsi hədəfi ≥70% (kritik modullarda ≥85%).

Frontend: ESLint + Prettier, TypeScript strict: true, no-any.

Commit: Conventional Commits (feat:, fix:, docs:).

Branch: main qorunur; feat/<modul>-<təsvir>.

PR: ən azı 1 review + CI keçməlidir. Board kod review etmir — komanda daxili review.

Sənədləşmə: hər modulun README.md-si; interfeys dəyişikliyi → contracts/ yenilənir + CTO təsdiqi.

5. İNTERFEYS MÜQAVİLƏLƏRİ (istinad)
Müqavilə	Mənbə	Status
IL-2 cihaz (JSON-RPC)	Yasir TSK-020	Qəbul (2 sənədləşdirmə şərti ilə)
Backend↔Frontend (OpenAPI)	Bu əmrlə başlayır	Təklif — komandalar birlikdə yazır, CTO təsdiqləyir
Backend↔AI Research (kontekst sorğusu)	ADR-003/004	Təklif
Guardrails interfeysi	Hüseyn TSK-018	Qəbul
6. QƏBUL MEYARLARI (Dalğa 2 “hazır” sayılır)

contracts/-də ən azı 3 müqavilə (IL-2, BE↔FE, guardrails) mövcud və CTO təsdiqli.

Backend-də pre-execution gate + audit işlək prototip səviyyəsində.

Frontend-də C sinfi təsdiq axını işlək prototip.

Hər iki komanda öz modulunun README + testlərini təqdim edib.

Heç bir kod board tərəfindən yazılmayıb — yalnız komanda çıxışı.

Əlyağa
CTO — SI-HOME
Bu sənəd icra əmrüdür; kod yazmaq komandaların məsuliyyətidir.