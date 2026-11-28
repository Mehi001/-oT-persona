# TSK-037 — Backend Komanda Rəhbəri Rəsmi Cavabı (S3 Mənfi Testlər)

**Göndərən:** `TM-BE-001` — Rəşad (Backend Komanda Rəhbəri)  
**Tarix:** 28 Noyabr 2026  
**Status:** İcra Olundu  
**Əlaqəli Tapşırıq:** QA-S3-001 (Fəridə auditinin bağlanma meyarları)  
**Fayl:** `si-home/backend/tests/test_negative_s3.py`

---

## 1. Giriş və Əhatə Dairəsi

QA Lead Fəridənin `QA-S3-001` audit hesabatında qeyd etdiyi kritik bağlanma meyarlarına uyğun olaraq, backend tərəfində 8 yeni mənfi və sərhəd ssenari testi hazırlanaraq `si-home/backend/tests/test_negative_s3.py` faylında təqdim edilmişdir.

## 2. Hazırlanmış Testlər

1. `test_missing_vlan_rejected`: Sorğu `X-VLAN-ID` başlığı olmadan gəldikdə sistem 403 status kodu və `-32005` xəta kodu ilə imtina edir (Default-Deny).
2. `test_invalid_vlan_rejected`: İcazəsiz VLAN (məsələn: `99`) ilə gələn sorğu 403 status kodu ilə bloklanır.
3. `test_unknown_capability_rejected`: Qeydiyyatdan keçməmiş naməlum capability RPC səviyyəsində rədd edilir (`-32001`, `-32601` və ya `-32602`).
4. `test_guardrail_missing_temperature`: Məcburi parametr çatışmadıqda guardrail pre-execution gate tərəfindən aşkar edilir və ya xəta verir, ya da Sinif C eskalasiyasına yönləndirilir.
5. `test_guardrail_invalid_param_type`: Yanlış tipli parametr ötürüldükdə guardrail icranı dayandırır.
6. `test_unapproved_class_c_rejected`: Təsdiqlənməmiş Sinif C (məs: `unlock_front_door`) çağırışı ya təsdiq gözləmə statusu alır, ya da bloklanır; heç bir halda avtomatik icra edilmir.
7. `test_cross_vlan_memory_isolation`: Müxtəlif kontekst identifikatorları arasında yaddaş izolyasiyası (`MemoryIsolationManager`) yoxlanılır, sızma istisna edilir.
8. `test_memory_delete_isolation`: Yaddaşdan qeydin silinməsi (`free`) və audit jurnalına qeydiyyatı təsdiqlənir.
