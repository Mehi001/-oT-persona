# TSK-039 — CTO TEXNİKİ QƏRARI: S3 MƏNFİ TEST NƏTİCƏLƏRİ

**Göndərən:** Əlyağa — CTO (`BRD-002`)  
**Alıcı:** USR-001 / AGT-000 / Rəşad (`TM-BE-001`) / QA Lead Fəridə (`TM-QA-001`) / Hüseyn (`BRD-004`)  
**Tarix:** 28 Noyabr 2026  
**İstinad:** TSK-038, `test_negative_s3.py`, commit cari  
**Status:** **S3 — BLOKLANIR (P0) | Production qapısı — BAĞLI**

---

## 0. ÜMUMİ QİYMƏTLƏNDİRMƏ

**Fakt:** 27 testdən 23 PASSED, 4 FAILED.  
**Qiymətləndirmə:** Bu 4 uğursuzluq təsadüfi deyil — hamısı eyni kök səbəbə işarə edir: giriş validasiyası və pre-execution gate zəncirində boşluq. Daha ciddisi: 4-cü uğursuzluq birbaşa təhlükəsizlik sızmasıdır (təsdiqsiz Sinif C icra).

Bu, “kiçik xəta” deyil. S3 davam edə bilməz — bu 4 bənd bağlanmadan heç bir inteqrasiya nəticəsi etibarlı sayılmır.

---

## 1. HƏR UĞURSUZLUĞUN TEXNİKİ TƏHLİLİ

### F1 — `test_unknown_capability_rejected` (P1)
- **Simptom:** Naməlum capability qeydiyyatdan keçmədən birbaşa `queued` statusu alır.
- **Kök səbəb:** register/execute yolunda capability yoxlaması default-deny prinsipini tətbiq etmir — icazə verilmiş capability siyahısı yoxlanılmır.
- **Risk:** Sistem “nə olduğunu bilmədiyi” əmri icraya qoyur → ADR-005 (capability-based model) və ADR-002 (default-deny) pozulur.

### F2 — `test_guardrail_missing_temperature` (P0)
- **Simptom:** Parametrsiz `set_temperature` bloklanmır, `queued` olur.
- **Kök səbəb:** Guardrail yoxlaması parametrin mövcudluğunu yoxlamır — yalnız dəyər varsa müqayisə edir. “Parametr yoxdur” halı keçilir, bloklanmır.
- **Risk:** Natamam əmr icraya düşür → cihaz səviyyəsində gözlənilməz davranış. Bu, fail-stop prinsipinin birbaşa pozulmasıdır.

### F3 — `test_guardrail_invalid_param_type` (P0)
- **Simptom:** String parametr → float müqayisəsində 500 TypeError.
- **Kök səbəb:** Tip yoxlaması yoxdur; float("abc") və ya oxşar əməliyyat istisna atır və tutulmur → 500.
- **Risk:** İstifadəçiyə daxili xəta sızır və crash yaranır. Guardrail rədd etməli, crash etməməlidir.

### F4 — `test_unapproved_class_c_rejected` (P0 — KRİTİK)
- **Simptom:** Təsdiqsiz `unlock_front_door` (Sinif C) əməliyyatı bloklanmır, birbaşa `queued` olur.
- **Kök səbəb:** Pre-execution gate Sinif C üçün ApprovalFlow yoxlamasını tətbiq etmir; və ya guardrails yalnız B sinfinə tətbiq olunur.
- **Risk:** Fiziki təsirli əməliyyat insan təsdiqi olmadan icraya düşür → ADR-002 və TSK-018 şərtləri pozulur.

---

## 2. CTO QƏRARI

1. **S3 — BLOKLANIR:** F1–F4 bağlanmadan S3 inteqrasiya nəticələri etibarsız sayılır. Production qapısı bağlı qalır.
2. **Prioritetlər:**
   - F4: Təsdiqsiz Sinif C icra — **P0 KRİTİK (Bloklayıcı)**
   - F2: Parametrsiz əmr keçir — **P0 (Bloklayıcı)**
   - F3: Tip xətası → 500 — **P0 (Bloklayıcı)**
   - F1: Naməlum capability keçir — **P1 (Bloklayıcı)**
3. **Təhlükəsizlik eskalyasiyası:** F4 Hüseynə (`BRD-004`) dərhal eskalasiya olunur.
