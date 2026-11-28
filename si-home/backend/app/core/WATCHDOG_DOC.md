# Watchdog və Latency Büdcəsi Arasındakı Fərq (BE-8 / CTO TSK-023)

## Normal Gecikmə (Latency Budget)
- **target_e2e_ms**: 100 ms — normal şəraitdə icra müddəti.
- **worst_case_ms**: 70 ms — ən pis halda gözlənilən gecikmə.
- **margin_ms**: 30 ms — büdcə marjası.
- **adapter_overhead_ms**: 5 ms — hardware adapterin əlavə etdiyi gecikmə.

## Gateway Nasazlığı (Watchdog)
- **watchdog_timeout_ms**: 500 ms — gateway nasazlığını aşkar etmək üçün gözləmə müddəti.

## Niyə 5x Fərq?
500 ms watchdog müddəti latency büdcəsindən (100 ms) 5 dəfə böyükdür. Bu, aşağıdakı səbəblərə görədir:
1. **Müvəqqəti Gecikmələrə Dözüm**: Şəbəkə və ya cihaz adapterində qısamüddətli gecikmələr (məsələn, 100–200 ms) normal sayılmalıdır; watchdog dərhal işə düşməməlidir.
2. **Yanlış Müsbətliyin Qarşısının Alınması**: Çox aşağı watchdog müddəti (məsələn, 100 ms) tez-tez yanlış nasazlıq siqnalları verə bilər.
3. **Gateway Nasazlığının Dəqiq Aşkarlanması**: 500 ms gatewayin həqiqətən nasaz olduğunu (məsələn, cavab vermədiyini) etibarlı şəkildə göstərir.

Beləliklə, normal əməliyyatlar 100 ms büdcə daxilində tamamlanmalıdır; 500 ms yalnız gateway nasazlığı halında tətbiq olunur.
