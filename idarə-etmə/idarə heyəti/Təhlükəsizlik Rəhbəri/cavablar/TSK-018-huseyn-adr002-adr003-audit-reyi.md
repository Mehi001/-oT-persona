ADR-002 və ADR-003 üzrə Təhlükəsizlik Auditi rəyi aşağıdakı kimidir.

1. Rəsmi Audit Qərarı

ADR-002 (Avtonom İcra İcazə Modeli): Şərtlə təsdiq

Səbəb: Səlahiyyət bölgüsü, default-deny, fail-stop və son icazə sözünün Təhlükəsizlik Rəhbərinə (BRD-004) verilməsi qənaətbəxşdir. Lakin Sinif B kateqoriyasındakı "siyasət əsaslı avtomatik icra" sərhədi həddindən artıq genişdir. İşıq və temperatur kimi fiziki cihazların idarəedilməsi müəyyən hədləri aşdıqda (məsələn, istilik sisteminin həddən artıq yüksəldilməsi və ya kritik cihazların söndürülməsi) Sinif C-yə — yəni fiziki təsir və təhlükə riskinə keçir. Sinif B üçün sərt rəqəmsal və fiziki limitlər (guardrails) müəyyən edilmədən tam təsdiq verilmir.

ADR-003 (Fərdi Yaddaş İzolyasiyası və Silinmə Protokolu): Şərtlə təsdiq

Səbəb: Kontekstlərin ayrılması və defense-in-depth yanaşması məqbuldur. Lakin Emilyanın (TM-AI-001) qaldırdığı hard-delete və audit izi ziddiyyəti həll olunmayıb. Eyni zamanda paylaşılan "ev konteksti"nə fərdi məlumatların sızmasının (context leakage / prompt injection yolu ilə) qarşısını alan texniki filtr mexanizmi sənəddə göstərilməyib.

2. Fail-Safe v1 Qapılarının Tətbiq Qaydası

Fail-Safe v1 qapıları hər iki arxitektura qərarında passiv yoxlama deyil, icradan əvvəl işə düşən aktiv bloklayıcı (pre-execution gate) kimi tətbiq edilməlidir:

ADR-002 üzrə tətbiq:

Hədd aşımı qapısı (Threshold Gate): Sinif B əməliyyatları icra olunmazdan əvvəl siyasət mühərriki (Policy Engine) parametrləri yoxlayır.