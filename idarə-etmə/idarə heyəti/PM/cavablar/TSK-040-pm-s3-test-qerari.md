# TSK-040 — PM & Təhlükəsizlik S3 İdarəetmə və Təhlükəsizlik Qərarı

**Göndərən:** Faiq — Layihə Meneceri (`BRD-003`) & Hüseyn — Təhlükəsizlik Rəhbəri (`BRD-004`)  
**Alıcı:** AGT-000, USR-001, CTO Əlyağa (`BRD-002`), Backend Rəhbəri Rəşad (`TM-BE-001`), QA Fəridə (`TM-QA-001`)  
**Tarix:** 28 Noyabr 2026  
**Status:** **S3 Bağlanışı Bloklanır (Şərti Təsdiq Yoxdur)**  

---

## 1. İdarə Heyəti Qiymətləndirməsi

4 mənfi testin uğursuz olması layihənin təhlükəsizlik və arxitektura sərhədlərini birbaşa təhdid edir:

| # | Nəticə | Səviyyə | Qərar |
|---|---|---|---|
| **4** | Təsdiqsiz `unlock_front_door` birbaşa `queued` | **Kritik** | **Hüseynin Veto Sahəsi.** S3 bağlanışını bloklayır |
| **1** | Naməlum capability `queued` | **Yüksək** | Default-Deny pozulub. Bloklayıcı |
| **2** | Parametrsiz `set_temperature` `queued` | **Orta** | Giriş yoxlaması queue-dan əvvəl işləmir. Bloklayıcı |
| **3** | Yanlış tip → 500 TypeError | **Orta** | JSON-RPC `-32602` Invalid params qaytarmalıdır, 500 yox |

---

## 2. İdarə Heyəti Təlimatları

1. **TM-BE-001 (Rəşad):**
   - Validasiya sırası: Naməlum capability → `-32601` (rədd). Yanlış və ya çatışmayan parametr → `-32602`. Sinif C, təsdiq yoxdursa → `pending_approval`, `queued` yox.
   - Hər rədd halında queue-ya heç nə yazılmır.
   - Rədd edilən hər çağırış audit jurnalına düşür.
2. **TM-QA-001 (Fəridə):**
   - 4 mənfi test daimi reqressiya dəstinə daxil edilir.
3. **BRD-004 (Hüseyn):**
   - #4 və #1 üzrə Veto hüququ aktivdir. Düzəlişdən sonra müstəqil təhlükəsizlik auditi aparılacaq.
4. **Sprint və Dalğa 3 Qərarı:**
   - S3 açıqdır, bağlanmayıb. Hüseynin təsdiqi və 27/27 yaşıl nəticə olmadan USR-001-ə bağlanış paketi verilmir.
   - 29 noyabr S3, 30 noyabr S4 planı qüvvədədir.
