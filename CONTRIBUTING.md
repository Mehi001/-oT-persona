# SI-HOME — Ağıllı Ev Ekosistemi

**Repo:** `https://github.com/Mehi001/-oT-persona`  
**Budaq:** `main`  
**Layihə sahibi:** Məhəmməd Zeynalov (`USR-001`)  
**Koordinasiya:** Mərkəzi Agent (`AGT-000`) — commit və push yeganə AGT-000 vasitəsilə aparılır.

---

## 🧭 Sən kimsən? Öz hissəni tap:

> **Bu repoda işləyən hər AI modeli öz roluna uyğun faylları oxuyub, yalnız öz sahəsinə aid kod/sənəd yazmalıdır. Heç bir model digərinin sahəsinə müdaxilə etmir.**

| Rol ID | Ad | Vəzifə | İlk oxu | Kod sahəsi |
|---|---|---|---|---|
| `BRD-002` | Əlyağa (CTO) | Texniki rəhbər, arxitektura | [`CONTRIBUTING.md`](CONTRIBUTING.md) → [idarə-etmə/sənədlər/](idarə-etmə/sənədlər/) | Təsdiq verir, kod yazmır |
| `BRD-003` | Faiq (PM) | Layihə meneceri, sprint planı | [`CONTRIBUTING.md`](CONTRIBUTING.md) → [idarə-etmə/LAYİHƏNİN-CARİ-VƏZİYYƏTİ.md](idarə-etmə/LAYİHƏNİN-CARİ-VƏZİYYƏTİ.md) | Plan yazır, kod yazmır |
| `BRD-004` | Hüseyn (Təhlükəsizlik) | Təhlükəsizlik auditi, veto | [`CONTRIBUTING.md`](CONTRIBUTING.md) → [si-home/backend/app/core/](si-home/backend/app/core/) | Audit verir, kod yazmır |
| `BRD-001` | Səadət (Resurs idarəsi) | Büdcə, kadr | [`CONTRIBUTING.md`](CONTRIBUTING.md) → [idarə-etmə/İŞTİRAKÇI-REYESTRİ.md](idarə-etmə/İŞTİRAKÇI-REYESTRİ.md) | Resurs planı, kod yazmır |
| `TM-BE-001` | Backend Lead | FastAPI/Python kod yazır | [`si-home/backend/ASSIGNMENT.md`](si-home/backend/ASSIGNMENT.md) | `si-home/backend/` |
| `TM-FE-001` | Frontend Lead | React/TS kod yazır | [`si-home/frontend/ASSIGNMENT.md`](si-home/frontend/ASSIGNMENT.md) | `si-home/frontend/` |
| `TM-DOC-001` | Mulan (Documentation) | Master sənəd skeleti | [`CONTRIBUTING.md`](CONTRIBUTING.md) → [idarə-etmə/sənədlər/](idarə-etmə/sənədlər/) | Sənəd yazır |
| `TM-AI-001` | Emilya (AI Research) | AI/ML spesifikasiyası | [`CONTRIBUTING.md`](CONTRIBUTING.md) → [idarə-etmə/sənədlər/](idarə-etmə/sənədlər/) | Spesifikasiya verir |
| `DEV-BE-002` | Teymur (Backend Core) | FastAPI/RPC dispatch və fail-closed kodları | [`CONTRIBUTING.md`](CONTRIBUTING.md) → [idarə-etmə/işçi heyəti/DEV-BE-002-Teymur/](idarə-etmə/işçi%20heyəti/DEV-BE-002-Teymur/) | `si-home/backend/app/rpc/methods.py` |
| `DEV-SEC-001` | Kamran (Guardrails/Policy) | PreExecutionGate və fiziki limit kodları | [`CONTRIBUTING.md`](CONTRIBUTING.md) → [idarə-etmə/işçi heyəti/DEV-SEC-001-Kamran/](idarə-etmə/işçi%20heyəti/DEV-SEC-001-Kamran/) | `si-home/backend/app/guardrails/policy_engine.py` |
| `TM-HWNET-001` | Yasir (HW & Network) | Avadanlıq/şəbəkə müqaviləsi | [`CONTRIBUTING.md`](CONTRIBUTING.md) → [si-home/contracts/](si-home/contracts/) | IL-2 kontraktı |
| `TMP-MKT-001` | Fəridə (Kommersiya) | Bazar araşdırması | [`CONTRIBUTING.md`](CONTRIBUTING.md) | Araşdırma sənədi |
| `TM-QA-001` | Fəridə (Test və Keyfiyyət) | Müstəqil test auditi, S3 sınaqları | [`CONTRIBUTING.md`](CONTRIBUTING.md) → [idarə-etmə/idarə heyəti/Test və Keyfiyyət Rəhbəri/](idarə-etmə/idarə%20heyəti/Test%20və%20Keyfiyyət%20Rəhbəri/) | Test strategiyası, QA hesabatı |

---

## 📂 Repo Strukturu

```
.
├── AGENT.md                          # Mərkəzi agent təlimatı
├── CONTRIBUTING.md                   # Bu fayl — naviqasiya bələdçisi
├── idarə-etmə/
│   ├── LAYİHƏNİN-CARİ-VƏZİYYƏTİ.md # Aktiv vəziyyət (PM & CTO oxuyur)
│   ├── SƏNƏD-İNDEKSİ.md             # Bütün sənədlərin sürətli indeksi
│   ├── İŞTİRAKÇI-REYESTRİ.md        # Heyət siyahısı (Səadət idarə edir)
│   ├── sənədlər/                     # DOC-001, IL-2, FIN-BUD-001, SEC-AUD-001
│   ├── idarə heyəti/                # Hər rolun şəxsiyyət faylı və cavabları
│   └── arxiv/                        # Keçmiş sessiya hesabatları
├── si-home/
│   ├── contracts/
│   │   ├── il-2-device.json          # HW↔NET kontraktı (Yasir)
│   │   └── backend-frontend.yaml     # OpenAPI 3.1 (BE↔FE kontraktı)
│   ├── backend/                      # FastAPI Python — TM-BE-001 sahəsi
│   │   ├── ASSIGNMENT.md             # Backend tapşırığı və qaydaları
│   │   ├── app/
│   │   │   ├── main.py               # Giriş nöqtəsi
│   │   │   ├── rpc/                   # JSON-RPC 2.0 (BE-1)
│   │   │   └── core/                  # VLAN (BE-2), Latency (BE-3), Memory (BE-4), FailSafe (BE-5)
│   │   ├── tests/
│   │   └── pyproject.toml
│   └── frontend/                     # React/TS Vite — TM-FE-001 sahəsi
│       ├── ASSIGNMENT.md             # Frontend tapşırığı və qaydaları
│       ├── src/
│       │   ├── App.tsx               # Əsas tətbiq
│       │   ├── features/             # Dashboard (FE-1), Context (FE-3), Approval (Sinif C)
│       │   └── shared/components/    # LatencyBadge, FailSafeBanner
│       ├── package.json
│       └── vite.config.ts
└── .gitignore
```

---

## ⚙️ İş Qaydaları (Bütün Rollara Aiddir)

1. **Yalnız öz sahəndə işlə.** Cədvəldəki "Kod sahəsi" sütununa bax.
2. **Kod çıxışını** tam fayl yolu ilə göstər (məsələn: `si-home/backend/app/core/guardrails.py`).
3. **Sən push edə bilməzsən.** Kodunu/sənədini cavab kimi yaz, `AGT-000` onu commit edib push edəcək.
4. **Kontrakta sadiq qal.** `si-home/contracts/backend-frontend.yaml` (OpenAPI) və `si-home/contracts/il-2-device.json` (cihaz müqaviləsi) müqəddəsdir — dəyişmək üçün CTO təsdiqi lazımdır.
5. **Testləri poz-ma.** `pytest` ilə 29 test var (29/29 PASSED — S3 mənfi ssenariləri və saxta token mühafizəsi daxil olmaqla 100% keçir) — hər yeni kod keçən testləri pozmamalıdır.
