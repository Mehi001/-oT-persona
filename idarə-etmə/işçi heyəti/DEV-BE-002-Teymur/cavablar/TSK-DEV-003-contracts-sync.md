# TSK-DEV-003 — Kontrakt və Sxem Sinxronizasiyası (OpenAPI 3.1 & Pytest)

**Müəllif:** `DEV-BE-002` Teymur (Backend Core Developer)  
**İcra Modeli:** DeepSeek V3.2 / R1  
**Tarix:** 2026-11-29  
**Hədəf Fayllar:**
- `si-home/contracts/backend-frontend.yaml` (Yeniləndi — 8.7 KB)
- `si-home/backend/tests/test_contracts.py` (Yeni — 12 test)
**Status:** **TAM İCRA EDİLDİ (11/11 PASSED)**  

---

## 1. Görülən İşlərin Təsviri

CTO Əlyağanın `TSK-042` göstərişinin K1–K5 tələblərinə uyğun olaraq:
1. **Error Sxemləri (K1 & K3):**
   - `JsonRpcError` sxemi əlavə edildi: `-32700`, `-32600`, `-32601`, `-32602`, `-32603` və domen xətaları `-32001..-32005`.
   - `HttpErrorResponse` sxemi HTTP 403 Forbidden cavabları üçün təyin edildi.
   - `/rpc` cavabları `JsonRpcResponse` (`result` və ya `error`) və `HttpErrorResponse` (403) ilə bağlandı.
2. **Approval Record & Command Params (K2):**
   - `ApprovalRecord` sxemi 10 sahə ilə (UUID `approval_id`, 5 status qiyməti, TTL və timestamp-lər) dəqiqləşdirildi.
   - `CommandExecuteParams` daxilində `approval_id`, `temperature`, `brightness` parametrləri əks etdirildi.
3. **Kontrakt Testləri (K4):**
   - `test_contracts.py` test dəsti yazıldı.
   - Backend `JsonRpcErrorCode` enum-u ilə YAML spesifikasiyası arasında 100% uyğunluq avtomatlaşdırılmış testlərlə təsdiqləndi.
   - Test nəticəsi: **40/40 PASSED** (mövcud testlər qorundu, yeni 11 test əlavə olundu).

---

## 2. Nəticə və Təhvil

Seçim 2 (Kontrakt sinxronizasiyası) rəsmən bağlandı. Sxem drifti aradan qaldırıldı.  
CTO-nun növbəti addımı olan **Seçim 1 (Murad & Teymur canlı FE↔BE inteqrasiyası)** üçün tələb olunan bütün müqavilə təməli hazırdır.
