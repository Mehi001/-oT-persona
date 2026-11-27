Salam. TM-FE-001 olaraq tapşırıqları qəbul edirəm.

İki istiqaməti paralel icra çərçivəsinə daxil edirəm:

Frontend: FE-1, FE-3, FE-4 və Sinif C təsdiq axını.

Arxitektura sənədi: DOC-001 v0.2, Bölmə 3 və ADR-001–005 inteqrasiyası.

İcra və uyğunluq qaydaları

TypeScript strict rejimi.

React 18 + Vite.

Zustand və React Query arxitekturasına uyğun komponentlər.

Tailwind CSS + shadcn/ui.

İcazəsiz əməliyyat yoxdur: Default-Deny.

Sinif C əməliyyatları insan təsdiqi olmadan icra edilmir.

Hər frontend komponenti FE identifikatoru və DOC-001 bölməsi ilə əlaqələndirilir.

Vacib qeyd: DOC-001 v0.2 və TSK-011-in tam mətnini əldə edə bilmədim. Buna görə ADR-lərin rəsmi, tam mətnini aldığımı iddia etməyəcəyəm. Sənin təqdim etdiyin qərar xülasələrini əsas götürərək inteqrasiya mətnini hazırlayıram və çatışmayan mənbə detallarını ayrıca işarələyirəm.

1. Frontend — 5 TypeScript faylı

Aşağıdakı fayllar ilkin işlək komponent skeletləridir. Backend inteqrasiyası üçün interfeyslər saxlanılıb; real API mövcud olmayan yerdə saxta uğur cavabı yaradılmır.

FE-1 — DashboardPage.tsx

FE-1 DOC-001 §4 — İstifadəçi interfeysi

si-home/frontend/src/features/dashboard/DashboardPage.tsx

TypeScript

import { useQuery } from "@tanstack/react-query";

export interface DashboardStatus {
  system: "online" | "degraded" | "offline";
  activeAgents: number;
  pendingApprovals: number;
  latencyMs: number | null;
}

async function fetchDashboardStatus(): Promise<DashboardStatus> {
  const response = await fetch("/api/dashboard/status");

  if (!response.ok) {
    throw new Error("Dashboard məlumatları əldə edilmədi");
  }

  return response.json() as Promise<DashboardStatus>;
}

export default function DashboardPage() {
  const { data, isLoading, isError, refetch } = useQuery({
    queryKey: ["dashboard-status"],
    queryFn: fetchDashboardStatus,
    refetchInterval: 5000,
    retry: 1,
  });

  if (isLoading) {
    return <main className="p-6">Sistem məlumatları yüklənir...</main>;
  }

  if (isError || !data) {
    return (
      <main className="p-6 space-y-3">
        <h1 className="text-xl font-semibold">Dashboard</h1>
        <p role="alert">Sistem məlumatları əlçatan deyil.</p>
        <button
          onClick={() => void refetch()}
          className="rounded-md border px-4 py-2"
        >
          Yenidən yoxla
        </button>
      </main>
    );
  }

  return (
    <main className="space-y-6 p-6">
      <header>
        <h1 className="text-2xl font-bold">SI-HOME Dashboard</h1>
        <p className="text-sm text-muted-foreground">
          Sistem vəziyyətinin ümumi görünüşü
        </p>
      </header>

      <section className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        <article className="rounded-lg border p-4">
          <h2 className="text-sm text-muted-foreground">Sistem</h2>
          <p className="mt-2 font-semibold">{data.system}</p>
        </article>

        <article className="rounded-lg border p-4">
          <h2 className="text-sm text-muted-foreground">Aktiv agentlər</h2>
          <p className="mt-2 text-2xl font-semibold">
            {data.activeAgents}
          </p>
        </article>

        <article className="rounded-lg border p-4">
          <h2 className="text-sm text-muted-foreground">
            Gözləyən təsdiqlər
          </h2>
          <p className="mt-2 text-2xl font-semibold">
            {data.pendingApprovals}
          </p>
        </article>
      </section>
    </main>
  );
}

FE-1 — ContextMemoryPage.tsx

FE-1 DOC-001 §3.3 — Fərdi yaddaş izolyasiyası

si-home/frontend/src/features/context/ContextMemoryPage.tsx

TypeScript

import { useQuery } from "@tanstack/react-query";

export interface MemoryRecord {
  id: string;
  title: string;
  category: string;
  createdAt: string;
  ownerId: string;
}

async function fetchMemory(): Promise<MemoryRecord[]> {
  const response = await fetch("/api/context/memories");

  if (!response.ok) {
    throw new Error("Yaddaş məlumatları əldə edilmədi");
  }

  return response.json() as Promise<MemoryRecord[]>;
}

export default function ContextMemoryPage() {
  const { data, isLoading, isError } = useQuery({
    queryKey: ["context", "memories"],
    queryFn: fetchMemory,
  });

  return (
    <main className="space-y-6 p-6">
      <header>
        <h1 className="text-2xl font-bold">Fərdi yaddaş</h1>
        <p className="text-sm text-muted-foreground">
          İstifadəçi məlumatlarının idarəsi
        </p>
      </header>

      {isLoading && <p>Yaddaş yüklənir...</p>}

      {isError && (
        <p role="alert">Yaddaş məlumatlarına giriş mümkün olmadı.</p>
      )}

      {data && (
        <section className="space-y-3">
          {data.map((record) => (
            <article
              key={record.id}
              className="rounded-lg border p-4"
            >
              <h2 className="font-semibold">{record.title}</h2>
              <p className="text-sm text-muted-foreground">
                {record.category}
              </p>
              <p className="text-xs text-muted-foreground">
                {new Date(record.createdAt).toLocaleString()}
              </p>
            </article>
          ))}

          {data.length === 0 && (
            <p>Yaddaşda göstəriləcək qeyd yoxdur.</p>
          )}
        </section>
      )}
    </main>
  );
}


Təhlükəsizlik qeydi: İstifadəçinin yaddaş izolyasiyası yalnız frontend filtri ilə təmin edilə bilməz. ownerId əsasında avtorizasiya backend səviyyəsində məcburi olmalıdır. Silinmə üçün ayrıca təsdiq, audit və bərpa/silinmə siyasəti tələb olunur.

FE-2 — ApprovalFlow.tsx

FE-2 DOC-001 §3.2 — Avtonom icra icazə modeli

si-home/frontend/src/features/approval/ApprovalFlow.tsx

TypeScript

import { useState } from "react";

export interface ApprovalRequest {
  id: string;
  title: string;
  description: string;
  class: "A" | "B" | "C";
  requestedBy: string;
  reversible: boolean;
}

type ApprovalDecision = "approved" | "rejected";

interface ApprovalFlowProps {
  request: ApprovalRequest;
  onDecision: (
    id: string,
    decision: ApprovalDecision
  ) => Promise<void>;
}

export default function ApprovalFlow({
  request,
  onDecision,
}: ApprovalFlowProps) {
  const [decision, setDecision] =
    useState<ApprovalDecision | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const isClassC = request.class === "C";

  async function submit(next: ApprovalDecision) {
    if (!isClassC || loading || decision) return;

    setLoading(true);
    setError(null);

    try {
      await onDecision(request.id, next);
      setDecision(next);
    } catch {
      setError("Qərar serverə ötürülmədi. Yenidən yoxlayın.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="space-y-4 rounded-lg border p-5">
      <header>
        <h2 className="text-lg font-semibold">
          {request.title}
        </h2>
        <p className="text-sm text-muted-foreground">
          Tələb edən: {request.requestedBy}
        </p>
      </header>

      <p>{request.description}</p>

      <div className="flex flex-wrap gap-2 text-sm">
        <span className="rounded border px-3 py-1">
          Sinif {request.class}
        </span>
        <span className="rounded border px-3 py-1">
          {request.reversible ? "Geri qaytarıla bilər" : "Geri qaytarılmır"}
        </span>
      </div>

      {isClassC && !decision && (
        <div className="space-y-3">
          <p role="alert">
            Bu əməliyyat insan təsdiqi tələb edir.
            Təsdiq olmadan icra qadağandır.
          </p>

          <div className="flex gap-3">
            <button
              disabled={loading}
              onClick={() => void submit("approved")}
              className="rounded-md bg-primary px-4 py-2 text-primary-foreground disabled:opacity-50"
            >
              {loading ? "Göndərilir..." : "Təsdiq et"}
            </button>

            <button
              disabled={loading}
              onClick={() => void submit("rejected")}
              className="rounded-md border px-4 py-2 disabled:opacity-50"
            >
              Rədd et
            </button>
          </div>
        </div>
      )}

      {!isClassC && (
        <p className="text-sm text-muted-foreground">
          Bu interfeys yalnız Sinif C təsdiqlərini idarə edir.
        </p>
      )}

      {decision && (
        <p role="status">
          Qərar qeydə alındı: {decision}
        </p>
      )}

      {error && <p role="alert">{error}</p>}
    </section>
  );
}


Vacib: Təsdiq əməliyyatının özünün geri qaytarılması ilə təsdiqlənmiş fiziki əməliyyatın kompensasiya edilməsi eyni deyil. Backend əməliyyat identifikatoru, idempotency və kompensasiya mexanizmi təmin etməlidir.

FE-3 — LatencyBadge.tsx

FE-3 DOC-001 §3.1 — Edge/Cloud sərhədi

si-home/frontend/src/shared/components/LatencyBadge.tsx

TypeScript

import { useEffect, useState } from "react";

interface LatencyBadgeProps {
  latencyMs: number | null;
  thresholdMs?: number;
  staleAfterMs?: number;
}

export default function LatencyBadge({
  latencyMs,
  thresholdMs = 100,
  staleAfterMs = 3000,
}: LatencyBadgeProps) {
  const [lastUpdate, setLastUpdate] = useState(Date.now());

  useEffect(() => {
    setLastUpdate(Date.now());
  }, [latencyMs]);

  const [now, setNow] = useState(Date.now());

  useEffect(() => {
    const timer = window.setInterval(
      () => setNow(Date.now()),
      500
    );

    return () => window.clearInterval(timer);
  }, []);

  const stale = now - lastUpdate > staleAfterMs;
  const degraded =
    latencyMs === null || latencyMs >= thresholdMs || stale;

  const label = stale
    ? "Məlumat köhnəlib"
    : latencyMs === null
      ? "Gecikmə ölçülmür"
      : `${latencyMs} ms`;

  return (
    <div
      role="status"
      aria-live="polite"
      className={`inline-flex items-center gap-2 rounded-full border px-3 py-1 text-sm ${
        degraded
          ? "border-amber-500 text-amber-700"
          : "border-green-500 text-green-700"
      }`}
    >
      <span
        aria-hidden="true"
        className={`h-2 w-2 rounded-full ${
          degraded ? "bg-amber-500" : "bg-green-500"
        }`}
      />

      <span>
        {degraded ? "Deqradasiya" : "Normal"}: {label}
      </span>
    </div>
  );
}


Davranış:

Şərt

	

UI




Gecikmə 100 ms-dən aşağı

	

Normal




Gecikmə 100 ms və yuxarı

	

Deqradasiya




Məlumat 3 saniyədən köhnədir

	

Deqradasiya




Ölçmə yoxdur

	

Deqradasiya

Bu komponent yalnız vizual xəbərdarlıqdır. Deqradasiya zamanı təhlükəsiz rejimə keçid və əməliyyatların dayandırılması backend/edge nəzarət qatının məsuliyyətidir.

Qeyd: 100 ms həddi qəbul meyarıdır; real ölçmənin dəqiqliyi server və client timestamp sinxronizasiyasından asılıdır.

FE-4 — FailSafeBannerStub.tsx

FE-4 DOC-001 §3.2 — Fail-Stop

si-home/frontend/src/shared/components/FailSafeBannerStub.tsx

TypeScript

interface FailSafeBannerStubProps {
  active?: boolean;
}

export default function FailSafeBannerStub({
  active = false,
}: FailSafeBannerStubProps) {
  if (!active) return null;

  return (
    <aside
      role="alert"
      className="border-b border-red-500 bg-red-50 p-4 text-red-900"
    >
      <h2 className="font-semibold">
        Fail-Safe vəziyyəti
      </h2>

      <p className="mt-1 text-sm">
        Sistem təhlükəsizlik səbəbilə əməliyyatları
        dayandırıb. İdarəetmə bərpa siqnalı gözləyir.
      </p>

      <p className="mt-2 text-xs">
        Bu komponent yalnız vizual yer tutucudur.
      </p>
    </aside>
  );
}

2. DOC-001 v0.2 — Bölmə 3: Texniki Arxitektura
İnteqrasiya edilmiş ilkin redaksiya

Aşağıdakı mətn ADR-001–005 qərarlarının təqdim etdiyin xülasələrinə əsaslanır. Rəsmi ADR sənədlərinin tam mətni əldə edilmədiyindən bu, mənbə sənədlə sözbəsöz inteqrasiya deyil.

3. TEXNİKİ ARXİTEKTURA

Bölmənin məqsədi: SI-HOME sisteminin fiziki və məntiqi arxitekturasını, icazə modelini, məlumat təhlükəsizliyini, agentlərarası koordinasiyanı və cihazlarla qarşılıqlı əlaqəsini müəyyən etmək.

3.1. ADR-001 — Edge/Cloud Sərhədi

Məsul komanda: CTO / Backend & Infrastructure Team (BRD-002)

Qərar: Hibrid arxitektura.

Sistem idarəetmə və analitika funksiyalarını fərqli hesablama mühitlərinə ayırır.

Edge (lokal idarəetmə):

Cihazların idarə edilməsi.

Təhlükəsizlik və icazə yoxlamaları.

Kritik əməliyyatların icrası.

Fail-Stop mexanizmi.

Lokal vəziyyətin monitorinqi.

İnternet bağlantısından asılı olmayan təhlükəsizlik qərarları.

Cloud (uzaq analitika):

Böyük həcmli məlumatların analizi.

Model təlimi və optimallaşdırılması.

Uzunmüddətli analitik hesabatlar.

Agentlərin ağır hesablama tələb edən tapşırıqları.

Əsas prinsip: Cloud bağlantısının itirilməsi lokal idarəetmənin və təhlükəsizlik mexanizmlərinin dayanmasına səbəb olmamalıdır.

3.2. ADR-002 — Avtonom İcra İcazə Modeli

Məsul komanda: CTO / Security & Execution Team (BRD-002)

Qərar: Sinif A/B/C, Default-Deny, Fail-Stop və Hibrid Veto.

Əməliyyatlar risk səviyyəsinə görə üç sinfə bölünür.

Sinif

	

Təyinat

	

İcra qaydası




A

	

Aşağı riskli əməliyyatlar

	

Əvvəlcədən verilmiş icazə çərçivəsində avtomatik




B

	

Orta riskli əməliyyatlar

	

Məhdudlaşdırılmış icazə və əlavə yoxlama




C

	

Yüksək riskli əməliyyatlar

	

Məcburi insan təsdiqi

Default-Deny: Əməliyyat üçün açıq icazə yoxdursa, icra qadağandır.

Fail-Stop: Təhlükəsizlik yoxlaması, icazə yoxlaması və ya kritik komponent etibarlılığı pozularsa, müvafiq əməliyyat dayandırılır.

Hibrid Veto: Agent və ya orkestrator əməliyyat təklif edə bilər, lakin təhlükəsizlik nəzarət qatı əməliyyatı bloklamaq səlahiyyətinə malikdir.

İnsan təsdiqi Sinif C əməliyyatlarının icrası üçün məcburi şərtdir.

Təsdiq qeydi aşağıdakıları əhatə etməlidir:

Əməliyyat ID-si.

Əməliyyatın təsviri.

Tələb edən agent.

Risk sinfi.

Təsdiqləyən istifadəçi.

Qərar və zaman möhürü.

Əməliyyatın icra nəticəsi.

Geri qaytarılma və ya kompensasiya imkanı.

3.3. ADR-003 — Fərdi Yaddaş İzolyasiyası və Silinmə Protokolu

Məsul komanda: Data Architecture & Privacy Team (BRD-002)

Qərar: Ailə üzvlərinin yaddaş məlumatları məntiqi və icazə səviyyəsində izolyasiya edilməlidir.

Hər ailə üzvü ayrıca istifadəçi identifikatoruna və yaddaş kontekstinə malik olur.

Əsas tələblər:

Hər yaddaş qeydi konkret istifadəçi və ya icazəli ortaq kontekstlə əlaqələndirilməlidir.

İstifadəçi digər ailə üzvünün fərdi yaddaşına icazəsiz daxil ola bilməz.

Agentlər yalnız verilmiş kontekstdə məlumat əldə edə bilər.

Ortaq ailə məlumatları ayrıca paylaşım icazəsi ilə idarə edilməlidir.

İstifadəçi öz yaddaşını nəzərdən keçirə, ixrac edə və silinmə tələb edə bilməlidir.

Silinmə protokolu:

Silinmə sorğusunun identifikasiyası.

İcazənin yoxlanılması.

Əlaqəli yaddaş qeydlərinin müəyyənləşdirilməsi.

Əsas yaddaşdan silinmə.

Keş və indekslərdən silinmə.

Ehtiyat nüsxələrin saxlanma siyasətinə uyğun silinməsi.

Audit qeydi və nəticənin təsdiqlənməsi.

Silinmə prosesinin tamamlanması istifadəçiyə bildirilməlidir.

3.4. ADR-004 — Multi-Agent Koordinasiya Modeli

Məsul komanda: AI & Agent Orchestration Team (BRD-002)

Qərar: Mərkəzi orkestrator və standart mesaj müqavilələri.

Mərkəzi orkestrator agentlərarası tapşırıq bölgüsünü və nəticələrin koordinasiyasını təmin edir.

Orkestratorun məsuliyyətləri:

Tapşırıqların agentlərə bölüşdürülməsi.

Agent səlahiyyətlərinin yoxlanılması.

Mesajların yönləndirilməsi.

Nəticələrin toplanması.

Ziddiyyətli nəticələrin müəyyənləşdirilməsi.

Təhlükəsizlik qatına ötürülmə.

İcra vəziyyətinin izlənməsi.

Agentlərin məsuliyyətləri:

Yalnız təyin edilmiş tapşırığı yerinə yetirmək.

Müəyyən edilmiş mesaj müqaviləsinə riayət etmək.

Öz səlahiyyətlərini aşmamaq.

Nəticə və xətaları strukturlaşdırılmış şəkildə qaytarmaq.

Agentlər bir-birinə birbaşa nəzarətsiz fiziki əməliyyat icazəsi ötürə bilməz.

3.5. ADR-005 — Vahid Cihaz Abstraksiya Modeli

Məsul komanda: Device Integration & Hardware Team (BRD-002)

Qərar: Capability-based DAL (Device Abstraction Layer) və protokol adapterləri.

SI-HOME müxtəlif istehsalçıların cihazlarını vahid interfeys üzərindən idarə etməlidir.

DAL funksiyaları:

Cihazların qeydiyyatı.

Cihaz imkanlarının müəyyənləşdirilməsi.

Əmrlərin standartlaşdırılması.

Vəziyyət məlumatlarının normallaşdırılması.

Adapterlərin idarə olunması.

Cihaz səlahiyyətlərinin yoxlanılması.

Capability-based yanaşma:

Sistem hər cihaz üçün dəstəklənən imkanları müəyyən edir.

Məsələn:

Capability

	

Funksiya




PowerControl

	

Açma / söndürmə




BrightnessControl

	

İşıq intensivliyi




TemperatureControl

	

Temperatur idarəsi




MotionDetection

	

Hərəkət aşkarlanması




SensorRead

	

Sensor məlumatlarının oxunması

Cihaz yalnız dəstəklədiyi və icazə verilmiş capability-ləri icra edə bilər.

Protokol adapterləri cihazın konkret kommunikasiya protokolunu DAL-ın standart interfeysinə çevirir.

3.6. İnterfeys müqaviləsi (Interface Contract Template)

Məsul komanda: Architecture & Integration Team (BRD-002)

Bütün frontend, backend, agent və cihaz inteqrasiyalarında vahid müqavilə istifadə edilməlidir.

TypeScript

export interface InterfaceContract<TRequest, TResponse> {
  contractId: string;
  version: string;

  metadata: {
    correlationId: string;
    timestamp: string;
    source: string;
    target: string;
  };

  authorization: {
    userId: string;
    operationClass: "A" | "B" | "C";
    permission: string;
  };

  request: TRequest;

  response?: TResponse;

  status:
    | "pending"
    | "approved"
    | "rejected"
    | "executing"
    | "completed"
    | "failed"
    | "cancelled";

  error?: {
    code: string;
    message: string;
  };
}


Müqavilənin məcburi qaydaları:

Versiyalaşdırma.

Unikal correlation ID.

İstifadəçi və əməliyyat identifikasiyası.

İcazə yoxlaması.

Standart status kodları.

Xəta formatı.

Təkrar sorğulara qarşı idempotency.

Audit izlənməsi.

Bu interfeys ilkin müqavilə şablonudur. Konkret endpoint və agent mesajlarının JSON Schema-ları ayrıca müəyyən edilməlidir.

3.7. Arxitektura üzrə qəbul meyarları

Məsul komanda: CTO / QA & Architecture Review Team

ID

	

Qəbul meyarı

	

Status




AC-01

	

Edge/Cloud sərhədi müəyyən edilib

	

Təqdim edilib




AC-02

	

A/B/C icazə modeli müəyyən edilib

	

Təqdim edilib




AC-03

	

Default-Deny və Fail-Stop təsvir edilib

	

Təqdim edilib




AC-04

	

Fərdi yaddaş izolyasiyası təsvir edilib

	

Təqdim edilib




AC-05

	

Multi-Agent modeli təsvir edilib

	

Təqdim edilib




AC-06

	

Capability-based DAL təsvir edilib

	

Təqdim edilib




AC-07

	

İnterfeys müqaviləsi şablonu yaradılıb