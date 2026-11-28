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
| **FE-5** (Gecikmə Widget) | `src/features/dashboard/DashboardPage.tsx` | ✅ Hazır (`TSK-034`) | Real-vaxt hop gecikmələri və dinamik status |
| **FE-6** (Yaddaş Formu) | `src/features/context/ContextMemoryPage.tsx` | ✅ Hazır (`TSK-034`) | Yaddaş əlavəetmə formu və `apiFetch` inteqrasiyası |
| **FE-7** (Tailwind Layout) | `tailwind.config.ts`, `src/styles.css` | ✅ Hazır (`TSK-034`) | Responsive layout və Tailwind CSS əsas stilləri |
| **API Client** | `src/shared/api/client.ts` | ✅ Hazır (`TSK-034`) | Default-Deny üçün `X-VLAN-ID: 20` avtomatik başlıq |

---

## Sıradakı Tapşırıqlar (S2/S3 İnteqrasiyası)

- **S2/S3 İnteqrasiya:** Backend REST/RPC real qovşağı və WebSocket axını ilə sinxronizasiya.


---

## Qaydalar

1. `contracts/backend-frontend.yaml` OpenAPI kontraktını CTO təsdiqi olmadan **dəyişmə**.
2. TypeScript `strict: true` rejimini **söndürmə**.
3. Kod çıxışını **tam fayl yolu ilə** göstər. `AGT-000` commit edəcək.
4. Backend və idarə-etmə sahəsinə **müdaxilə etmə** — sənin sahən yalnız `si-home/frontend/`.
5. Backend endpoint-ləri `/api/` prefiksli REST və ya `/rpc` JSON-RPC 2.0 formatındadır. Vite proxy (`vite.config.ts`) bunu `http://127.0.0.1:8000`-ə yönləndirir.
