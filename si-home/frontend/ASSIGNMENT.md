# 🎨 Frontend Tapşırıq Faylı — TM-FE-001

**Repo:** `https://github.com/Mehi001/-oT-persona`  
**Sənin sahən:** `si-home/frontend/`  
**Stek:** React 18 · TypeScript strict · Vite · TanStack React Query · Zustand · Tailwind CSS  
**Kontraktlar:** [`contracts/backend-frontend.yaml`](../contracts/backend-frontend.yaml) (OpenAPI 3.1)

---

## Cari Vəziyyət (oxu, dəyişmə)

| Modul | Fayl | Status | Təsvir |
|---|---|---|---|
| **FE-1** (Dashboard) | `src/features/dashboard/DashboardPage.tsx` | ✅ Hazır | Sistem statusu, aktiv agentlər, gözləyən təsdiqlər |
| **FE-3** (Fərdi Yaddaş) | `src/features/context/ContextMemoryPage.tsx` | ✅ Hazır | Qorunan yaddaş qeydləri siyahısı |
| **Sinif C** (Təsdiq Axını) | `src/features/approval/ApprovalFlow.tsx` | ✅ Hazır | İnsan təsdiqi olmadan icra edilməyən əməliyyatlar |
| **Latency Badge** | `src/shared/components/LatencyBadge.tsx` | ✅ Hazır | <100ms gecikmə indikatoru |
| **Fail-Safe Banner** | `src/shared/components/FailSafeBanner.tsx` | ✅ Hazır (Real) | Dinamik Fail-Safe xəbərdarlığı və bərpa düyməsi |
| **App Shell** | `src/App.tsx`, `src/main.tsx` | ✅ Hazır | Tab naviqasiyası, polling, fail-safe inteqrasiyası |

---

## Sıradakı Tapşırıqlar (oxu, bunu işlə)

### FE-5: Real-vaxt Gecikmə Dashboard Widget
**Tələb:** Dashboard-da hər hop üçün gecikmə göstərən mini grafik əlavə et.
- `/api/dashboard/status` cavabından `latencyMs` istifadə et.
- Büdcə (<100ms) aşıldıqda rəng dəyişməli (yaşıl → sarı → qırmızı).

### FE-6: Yaddaş Əlavəetmə Formu
**Tələb:** ContextMemoryPage-ə yeni qeyd əlavə etmək üçün forma əlavə et.
- `POST /api/context/memories` endpointinə sorğu göndər (OpenAPI kontraktında bax).
- Backend-də `ContextLeakageFilter` avtomatik təmizləyir — UI-da əlavə filtr lazım deyil.

### FE-7: Responsive Layout & Tailwind Əsas Stilləri
**Tələb:** `tailwind.config.ts` və `postcss.config.js` yaradılması, əsas stil mühitinin hazırlanması.

---

## Qaydalar

1. `contracts/backend-frontend.yaml` OpenAPI kontraktını CTO təsdiqi olmadan **dəyişmə**.
2. TypeScript `strict: true` rejimini **söndürmə**.
3. Kod çıxışını **tam fayl yolu ilə** göstər. `AGT-000` commit edəcək.
4. Backend və idarə-etmə sahəsinə **müdaxilə etmə** — sənin sahən yalnız `si-home/frontend/`.
5. Backend endpoint-ləri `/api/` prefiksli REST və ya `/rpc` JSON-RPC 2.0 formatındadır. Vite proxy (`vite.config.ts`) bunu `http://127.0.0.1:8000`-ə yönləndirir.
