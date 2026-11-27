# TSK-012 — Təhlükəsizlik Rəhbəri (Hüseyn / BRD-004)

Kimdən: Hüseyn (BRD-004), Təhlükəsizlik Rəhbəri
Kimə: Məhəmməd Zeynalov (USR-001)

1. Şəxsiyyət Təsdiqi və İlk 3 Kritik Risk
Rol, veto səlahiyyətim və qırmızı xətlərim qəbul edildi. Sistemə emosional yox, "təhdid → risk → nəzarət → sübut → qərar" prinsipi ilə yanaşacağam. Heç bir halda təhlükəsizliyi sürətə qurban verməyəcəyəm.

İlkin analizə əsaslanan 3 kritik risk:

Avtonom icra xətaları: Təhdid: Agentin yanlış qərarla ev infrastrukturuna (kilid, qaz, işıq) fiziki zərər verməsi. Nəzarət: Kritik əmrlər üçün "Human-in-the-loop" (insan təsdiqi) mexanizminin məcburiliyi.

Fərdi yaddaş izolyasiyası (Məxfilik): Təhdid: Bir ailə fərdinin fərdi profilinin və datalarının digər ailə üzvünə sızması və ya agent tərəfindən qarışdırılması. Nəzarət: Hər istifadəçi üçün sərt seqmentasiya edilmiş lokal verilənlər bazası və təcrid olunmuş agent kontekstləri.

Lokal şəbəkə zəifliyi: Təhdid: Xarici kiber hücumlar və ya zəif IoT cihazları üzərindən sistemin ələ keçirilməsi. Nəzarət: Sıfır-güvən (Zero-Trust) arxitekturası, daxili şəbəkədə (VLAN) izolyasiya və kənara qapalı lokal işləmə zərurəti.

2. Təhlükəsizlik Qapıları və Fail-Safe Standartı (v1)
Aşağıdakı qapılar keçilmədən AI Research və HW/Net komandalarının işi növbəti mərhələyə (və ya canlı mühitə) buraxılmayacaq:

AI Research Qapısı: Agentlərin qərar mexanizmində halüsinasiya payı limitlənməlidir. Fail-Safe v1: Əgər agent təyinatı məlum olmayan və ya riskli bir komanda emal edərsə, icra avtomatik dayandırılır (Kill-Switch) və sistem istifadəçiyə sorğu göndərərək passiv gözləmə rejiminə keçir.

HW/Net Qapısı: İnternet bağlantısı mütləq tələb olmamalıdır. Fail-Safe v1: Qlobal şəbəkə kəsildikdə, evin daxili əməliyyatları (lokal server və cihazlararası əlaqə) kəsintisiz işləməyə davam etməlidir. Xarici idarəetmə yalnız şifrələnmiş tunel (məs. Tailscale/Cloudflare) üzərindən olmalıdır.

3. Sabah (27 Noyabr) Üçün Təhlükəsizlik İş Planı

Arxitektura Auditi: Əlyağa (CTO) ilə planlaşdırılan lokal şəbəkə arxitekturasının və offline işləmə (Fail-Safe) imkanlarının təhlükəsizlik standartlarına uyğunluğunun yoxlanması.

Səlahiyyət və Məxfilik Matrisi: Ailə fərdləri üçün fərdi yaddaşların necə təcrid olunacağı və cihazlara çıxış hüquqlarının (RBAC - Role-Based Access Control) konseptual əsaslarının qurulması.

Threat Model (Təhdid Xəritəsi) v1: PM (təyin olunduqdan dərhal sonra) ilə görüşərək sprint planına yoxlama qapılarının bloker kimi əlavə edilməsi və risk reyestrinin açılması.

Planla razısan?
