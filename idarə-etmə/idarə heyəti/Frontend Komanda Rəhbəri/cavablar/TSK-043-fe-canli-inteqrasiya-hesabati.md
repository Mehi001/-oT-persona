# TSK-043 — Frontend Canlı İnteqrasiya və Sxem Uyğunluğu Hesabatı (I1–I5)

**Müəllif:** `TM-FE-001` Murad (Frontend Team Lead)  
**İcra Modeli:** Claude (Anthropic)  
**Tarix:** 2026-11-29  
**Hədəf Fayllar:**
- `si-home/frontend/src/shared/api/client.ts` (Tam yeniləndi — 5.7 KB)
- `si-home/frontend/src/features/approval/ApprovalFlow.tsx` (Tam yeniləndi — 3.4 KB)
- `si-home/frontend/src/features/dashboard/DashboardPage.tsx` (Tam yeniləndi — 3.3 KB)
- `si-home/frontend/src/App.tsx` (Sinxronlaşdırıldı)
**Status:** **TAM İCRA EDİLDİ (I1–I5 Tələbləri Bağlandı)**  

---

## 1. İcra Edilən Arxitektur Tələblər

CTO Əlyağanın `TSK-042` rəsmi göstərişinin b. 3.2 tələblərinə uyğun olaraq:

1. **I1 (Vite Proxy + apiFetch Canlı Backend Qoşulması):**
   - Mock tam söndürüldü, `apiFetch` birbaşa `/api/` və `/health` endpoint-lərinə bağlandı.
   - Default-Deny prinsipi: Sabit `X-VLAN-ID: 20` başlığı hər sorğuya avtomatik tətbiq edilir.
   - JSON-RPC 2.0 üçün `rpcCall<T>(method, params, id)` metodu əlavə edildi (`/api/rpc` üzərindən).

2. **I2 (Real Dashboard Çağırışları):**
   - `DashboardPage` real `/api/dashboard/status` və `/health` endpoint-lərini sorğulayır.
   - Status, health və latency məlumatları real vaxt rejimində sinxronlaşdırılır.

3. **I3 (Approval Axını End-to-End):**
   - `ApprovalFlow` birbaşa backend-in `ApprovalRecord` sxemi (`approval_id`, `status: pending | approved | rejected | expired`) ilə işləyir.
   - Qərar qəbulu zamanı `/api/approvals/{id}/decision` endpoint-inə atomik POST sorğusu göndərilir.

4. **I4 (403 və RPC Xətalarının Strukturlu Göstərilməsi):**
   - **403-də retry qəti QADAĞAN EDİLDİ.** Avtorizasiya uğursuzluğunda polling dərhal dayandırılır.
   - `-32601` (method not found), `-32602` (invalid params) və `403` xətaları üçün `describeError` vasitəsilə istifadəçiyə dəqiq, strukturlu vizual bildiriş təqdim edilir.

5. **I5 (Latency Ölçməsi və Gecikmə İzlənməsi):**
   - `recordLatency` modulu son 50 sorğu üzrə gecikmə pəncərəsini saxlayır.
   - Adapter gecikməsi (`X-Adapter-Latency-Ms`) və ümumi E2E şəbəkə gecikməsi real trafiklə dashboard-da əks olunur.

---

## 2. Nəticə

Seçim 1 (Canlı FE ↔ BE inteqrasiyası) proqram təminatı səviyyəsində tam təhvil verildi.
Kontrakt testi və backend testləri (`40/40 PASSED`) ilə bərabər frontend təbəqəsi canlı server ilə inteqrasiyaya tam hazırdır.
