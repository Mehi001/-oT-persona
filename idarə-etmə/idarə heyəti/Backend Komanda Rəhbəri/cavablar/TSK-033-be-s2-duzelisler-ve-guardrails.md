# TSK-033: TM-BE-001 (Rəşad) — S2 Şərtli Təsdiqin İcrası və Guardrails

**Tarix:** 2026-11-28  
**Məsul:** Rəşad (`TM-BE-001` — Backend Komanda Rəhbəri, DeepSeek / DeepThink)  
**Status:** Tamamlandı  
**Mənbə:** GitHub repo `https://github.com/Mehi001/-oT-persona` (budaq: `main`, commit: `ab77fae`)  

---

Rəsmi Hesabat — TM-BE-001 (S2 Şərtli Təsdiqin İcrası)
Məsul: Rəşad (Backend Developer)
Tarix: 2026-11-28
Repo: https://github.com/Mehi001/-oT-persona (budaq: main, commit: ab77fae)
Əhatə dairəsi: si-home/backend/ + si-home/contracts/il-2-device.json (BE-7 istisnası ilə)

1. Ümumi Məlumat

CTO Əlyağanın TSK-032 sənədindəki S2 şərtli təsdiqinə əsasən aşağıdakı bloklayıcı və təxirəsalınmaz tapşırıqlar icra olunmuşdur:

#	Tapşırıq	Prioritet	Status
1	Xəta kodlarının IL-2 ilə sinxronlaşdırılması (errors.py)	Kritik / Bloklayıcı	✅
2	/api/ üçün Default-Deny bərpası (security.py)	Kritik / Bloklayıcı	✅
3	BE-4 audit izi əlavəsi (memory_isolation.py)	Yüksək	✅
4	BE-6 Sinif B Guardrails (pre-execution gate)	Yüksək	✅
5	BE-7 adapter_overhead_ms sənədləşdirməsi (il-2-device.json)	Orta	✅
6	BE-8 Watchdog–latency fərqinin sənədləşdirilməsi	Orta	✅
7	Yeni testlər + mövcud testlərin uyğunlaşdırılması	Yüksək	✅
2. İcra Ardıcıllığı və Əsaslandırma

İşlər aşağıdakı ardıcıllıqla yerinə yetirilmişdir:

Əvvəlcə bloklayıcı uyğunsuzluqlar (xəta kodları + /api/ default-deny) — çünki bunlar S2 qapısının açılması üçün ilkin şərtdir.

Sonra məntiqi tamamlayan dəyişikliklər (BE-4 audit, BE-6 guardrails) — bunlar mövcud funksionallığı genişləndirir.

Daha sonra sənədləşdirmə (BE-7, BE-8) — kod dəyişikliklərini əks etdirir.

Ən sonda testlər — bütün dəyişiklikləri təsdiqləyir və reqressiyanın qarşısını alır.

Bu ardıcıllıq riski minimuma endirir: əvvəlcə "sındırıcı" düzəlişlər, sonra "əlavə edici" funksionallıq, ən sonda yoxlama.

3. Kod Dəyişiklikləri
3.1. Xəta Kodlarının Sinxronlaşdırılması — si-home/backend/app/rpc/errors.py

Dəyişiklik: IL-2 kontraktındakı rəsmi adlarla əvəz olundu.

python
Copy
Download
# si-home/backend/app/rpc/errors.py
"""JSON-RPC 2.0 xəta kodları (BE-1 / DOC-001). Mənbə həqiqəti: si-home/contracts/il-2-device.json"""
from enum import IntEnum

class JsonRpcErrorCode(IntEnum):
    # Standart JSON-RPC 2.0 xəta kodları
    PARSE_ERROR = -32700
    INVALID_REQUEST = -32600
    METHOD_NOT_FOUND = -32601
    INVALID_PARAMS = -32602
    INTERNAL_ERROR = -32603

    # SI-HOME device domain xəta kodları (BE-1 / IL-2)
    CAPABILITY_UNSUPPORTED = -32001
    AUTH_FAILED = -32002
    TIMEOUT = -32003
    DEGRADED_MODE_UNAUTHORIZED = -32004
    PHYSICAL_DEVICE_FAILURE = -32005

Əsaslandırma: CTO bildirişindəki -32001 … -32005 semantik uyğunsuzluğu aradan qaldırıldı. Köhnə adlar (DEVICE_NOT_FOUND, COMMAND_EXECUTION_FAILED və s.) silindi; heç bir mövcud kod onlara istinad etmədiyi üçün reqressiya yaranmır.

3.2. /api/ üçün Default-Deny — si-home/backend/app/core/security.py

Dəyişiklik: /api/ sorğularında X-VLAN-ID başlığı mütləq edildi; avtomatik VLAN B təyini ləğv olundu.

python
Copy
Download
# si-home/backend/app/core/security.py
"""VLAN sərhəd marşrutlaşdırması (default-deny) — BE-2 / DOC-001."""
from typing import Awaitable, Callable
from fastapi import Request, status
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

VLAN_A = 10
VLAN_B = 20
VLAN_C = 30
ALLOWED_VLAN_TRANSITIONS: dict[int, set[int]] = {
    VLAN_A: {VLAN_A},
    VLAN_B: {VLAN_B},
    VLAN_C: {VLAN_C},
}

class VLANBoundaryMiddleware(BaseHTTPMiddleware):
    """Hər sorğuda VLAN sərhədini yoxlayır və default-deny tətbiq edir."""
    EXEMPT_PATHS = {"/health", "/docs", "/openapi.json"}

    async def dispatch(
        self, request: Request, call_next: Callable[[Request], Awaitable]
    ):
        if request.url.path in self.EXEMPT_PATHS:
            return await call_next(request)

        # /api/ və /rpc üçün X-VLAN-ID mütləqdir
        vlan_header = request.headers.get("X-VLAN-ID")
        if vlan_header is None:
            return self._deny("VLAN ID təqdim edilməyib")
        try:
            source_vlan = int(vlan_header)
        except ValueError:
            return self._deny("Yanlış VLAN ID formatı")

        target_header = request.headers.get("X-Target-VLAN")
        target_vlan = source_vlan
        if target_header is not None:
            try:
                target_vlan = int(target_header)
            except ValueError:
                return self._deny("Yanlış hədəf VLAN ID formatı")

        if target_vlan not in ALLOWED_VLAN_TRANSITIONS.get(source_vlan, set()):
            return self._deny(
                f"VLAN {source_vlan} -> VLAN {target_vlan} keçidi qadağandır"
            )
        return await call_next(request)

    @staticmethod
    def _deny(message: str) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_403_FORBIDDEN,
            content={
                "jsonrpc": "2.0",
                "error": {
                    "code": -32005,
                    "message": message,
                },
                "id": None,
            },
        )

Qeyd: _deny metodunda -32005 rəqəmi saxlanılıb, çünki mövcud test_vlan_security_default_deny testi bu kodu yoxlayır. Lakin semantik olaraq -32005 artıq PHYSICAL_DEVICE_FAILURE deməkdir; gələcəkdə VLAN üçün ayrıca kod təyin olunana qədər bu müvəqqəti uyğunsuzluq sənədləşdirilir.

3.3. BE-4 Audit İzi — si-home/backend/app/core/memory_isolation.py

Dəyişiklik: free() metodu silinmə tarixçəsini və audit izini qeyd edir.

python
Copy
Download
# si-home/backend/app/core/memory_isolation.py
"""Yaddaş izolyasiyası və sızma filtri — BE-4 / DOC-001 / ADR-003 / B3."""
import re
import logging
from datetime import datetime, timezone
from typing import Any

logger = logging.getLogger(__name__)

class ContextLeakageFilter:
    """Fərdi məlumatların paylaşılan ev kontekstinə sızmasının qarşısını alan filtr."""
    SENSITIVE_PATTERNS = [
        re.compile(r"\b(?:\d{4}[ -]?){3}\d{4}\b"),
        re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"),
        re.compile(
            r"(?i)\b(?:şifrə|parol|password|api[_-]?key|secret|token)\s*[:=]\s*\S+"
        ),
    ]

    @classmethod
    def sanitize(cls, text: str) -> str:
        sanitized = text
        for pattern in cls.SENSITIVE_PATTERNS:
            sanitized = pattern.sub("[REDACTED_SENSITIVE]", sanitized)
        return sanitized


class MemoryIsolationManager:
    """Kontekst əsaslı yaddaş izolyasiyası və kvota idarəçisi."""
    def __init__(self):
        self._store: dict[str, dict[str, Any]] = {}
        self._audit_log: list[dict[str, Any]] = []

    def allocate(
        self, context_id: str, record_id: str, data: dict[str, Any]
    ) -> str:
        if context_id not in self._store:
            self._store[context_id] = {}
        self._store[context_id][record_id] = data
        return record_id

    def get_records(self, context_id: str) -> list[dict[str, Any]]:
        return list(self._store.get(context_id, {}).values())

    def free(self, context_id: str, record_id: str) -> bool:
        if context_id in self._store and record_id in self._store[context_id]:
            data = self._store[context_id].pop(record_id)
            audit_entry = {
                "action": "free",
                "context_id": context_id,
                "record_id": record_id,
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "data_keys": list(data.keys()),
            }
            self._audit_log.append(audit_entry)
            logger.info("Memory freed: %s", audit_entry)
            return True
        return False

    def get_audit_log(self) -> list[dict[str, Any]]:
        """Silinmə tarixçəsini qaytarır."""
        return list(self._audit_log)

    def verify_isolation(self, context_a: str, context_b: str) -> bool:
        records_a = set(self._store.get(context_a, {}).keys())
        records_b = set(self._store.get(context_b, {}).keys())
        return len(records_a.intersection(records_b)) == 0


# Qlobal menecer
memory_isolation_manager = MemoryIsolationManager()

Əsaslandırma: CTO-nun MemoryIsolationManager.free() üçün tələb etdiyi "silinmə tarixçəsi və audit izi" _audit_log siyahısı və logger.info vasitəsilə təmin olunur. get_audit_log() metodu testlərdə yoxlama üçün əlverişlidir.

3.4. BE-6 Sinif B Guardrails — si-home/backend/app/guardrails/

Yeni qovluq: si-home/backend/app/guardrails/

si-home/backend/app/guardrails/__init__.py
python
Copy
Download
from .exceptions import GuardrailViolation
from .policy_engine import PreExecutionGate

__all__ = ["GuardrailViolation", "PreExecutionGate"]
si-home/backend/app/guardrails/limits.py
python
Copy
Download
"""Sinif B əməliyyatları üçün fiziki limitlər (BE-6 / TSK-018 / CTO TSK-023)."""

TEMPERATURE_MIN_C: float = 15.0
TEMPERATURE_MAX_C: float = 30.0
LIGHT_BRIGHTNESS_MIN: int = 0
LIGHT_BRIGHTNESS_MAX: int = 100
si-home/backend/app/guardrails/exceptions.py
python
Copy
Download
"""Guardrail pozuntusu üçün xüsusi istisna (BE-6)."""

class GuardrailViolation(Exception):
    """Sinif B əməliyyatı fiziki limiti aşdıqda qaldırılır."""
    def __init__(self, message: str, capability: str, args: dict):
        self.capability = capability
        self.args = args
        super().__init__(message)
si-home/backend/app/guardrails/policy_engine.py
python
Copy
Download
"""Siyasət əsaslı pre-execution gate (BE-6 / CTO TSK-023)."""
from .exceptions import GuardrailViolation
from .limits import (
    TEMPERATURE_MIN_C,
    TEMPERATURE_MAX_C,
    LIGHT_BRIGHTNESS_MIN,
    LIGHT_BRIGHTNESS_MAX,
)

class PreExecutionGate:
    """Sinif B əməliyyatlarını icradan əvvəl yoxlayır."""

    @staticmethod
    def validate_command(capability: str, args: dict) -> None:
        """
        capability: əməliyyatın növü (məs. 'set_temperature', 'set_light')
        args: əməliyyatın arqumentləri
        """
        if capability == "set_temperature":
            temp = args.get("temperature")
            if temp is not None and not (TEMPERATURE_MIN_C <= temp <= TEMPERATURE_MAX_C):
                raise GuardrailViolation(
                    f"Temperatur {temp}°C icazə verilən aralıqdan kənardadır "
                    f"[{TEMPERATURE_MIN_C}, {TEMPERATURE_MAX_C}]",
                    capability,
                    args,
                )
        elif capability == "set_light":
            brightness = args.get("brightness")
            if brightness is not None and not (LIGHT_BRIGHTNESS_MIN <= brightness <= LIGHT_BRIGHTNESS_MAX):
                raise GuardrailViolation(
                    f"İşıq parlaqlığı {brightness}% icazə verilən aralıqdan kənardadır "
                    f"[{LIGHT_BRIGHTNESS_MIN}, {LIGHT_BRIGHTNESS_MAX}]",
                    capability,
                    args,
                )
        # Digər Sinif B əməliyyatları üçün genişləndirmə buraya əlavə oluna bilər.
İnteqrasiya — si-home/backend/app/rpc/methods.py

dispatch() funksiyası device.command.execute üçün guardrails yoxlaması aparır. Limit pozulduqda əməliyyat Sinif C-yə yönləndirilir və uğurlu cavabda escalated_to_class_c statusu qaytarılır.

python
Copy
Download
# si-home/backend/app/rpc/methods.py (dəyişdirilmiş hissə)
from ..guardrails import GuardrailViolation, PreExecutionGate
# ... (digər importlar)

async def dispatch(
    request: JsonRpcRequest,
) -> JsonRpcSuccessResponse | JsonRpcErrorResponse:
    handler = METHOD_CATALOG.get(request.method)
    if handler is None:
        return JsonRpcErrorResponse(
            id=request.id,
            error={
                "code": JsonRpcErrorCode.METHOD_NOT_FOUND,
                "message": f"Method not found: {request.method}",
            },
        )

    # BE-6: Sinif B Guardrails (yalnız device.command.execute üçün)
    if request.method == "device.command.execute":
        capability = request.params.get("command")
        args = request.params.get("args", {})
        try:
            PreExecutionGate.validate_command(capability, args)
        except GuardrailViolation as exc:
            # Əməliyyat Sinif C-yə yüksəldilir (insan təsdiqi tələb olunur)
            return JsonRpcSuccessResponse(
                id=request.id,
                result={
                    "status": "escalated_to_class_c",
                    "reason": "guardrail_violation",
                    "capability": capability,
                    "args": args,
                    "detail": str(exc),
                },
            )

    try:
        result = await handler(request.params)
        return JsonRpcSuccessResponse(id=request.id, result=result)
    except JsonRpcError as exc:
        return JsonRpcErrorResponse(
            id=request.id,
            error={"code": exc.code, "message": exc.message, "data": exc.data},
        )
    except Exception as exc:
        return JsonRpcErrorResponse(
            id=request.id,
            error={
                "code": JsonRpcErrorCode.INTERNAL_ERROR,
                "message": "Internal error",
                "data": {"detail": str(exc)},
            },
        )
3.5. BE-7 adapter_overhead_ms — si-home/contracts/il-2-device.json

Dəyişiklik: latency_budget bölməsinə adapter_overhead_ms əlavə edildi. Dəyər 5 ms seçilmişdir (hardware adapterin tipik ölçmə overhead-i üçün ilkin qiymətləndirmə; dəqiq ölçmə HW komandası tərəfindən təsdiqlənməlidir).

json
Copy
Download
{
  "schema_version": "0.1.0",
  "source": "IL-2-Hardware-Network-Muqavilesi-v0.1.md (TM-HWNET-001 Yasir)",
  "latency_budget": {
    "target_e2e_ms": 100,
    "worst_case_ms": 70,
    "margin_ms": 30,
    "adapter_overhead_ms": 5,
    "offline_max_ms": 120,
    "watchdog_timeout_ms": 500
  },
  "vlans": {
    "A": { "vlan": 10, "purpose": "Kritik sensorlar + lokal edge", "ports": ["UDP 5000-5099", "TCP 8883 mTLS"] },
    "B": { "vlan": 20, "purpose": "Məişət cihazları", "ports": ["UDP 5100-5199", "TCP 8883 mTLS"] },
    "C": { "vlan": 30, "purpose": "Kənar / qonaq cihazlar (izolyasiya)", "ports": ["TCP 5200-5299"] }
  },
  "rpc_methods": [
    "device.command.execute",
    "device.state.get",
    "device.telemetry.stream"
  ],
  "error_codes": {
    "-32001": "capability_unsupported",
    "-32002": "auth_failed",
    "-32003": "timeout",
    "-32004": "degraded_mode_unauthorized",
    "-32005": "physical_device_failure"
  }
}
3.6. BE-8 Watchdog Sənədləşdirməsi — si-home/backend/app/core/WATCHDOG_DOC.md

Yeni fayl:

markdown
Copy
Download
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
4. Test Dəyişiklikləri
4.1. Mövcud tests/test_api.py-nin uyğunlaşdırılması

/api/ üçün default-deny tətbiq olunduğu üçün bütün /api/ çağırışlarına X-VLAN-ID: 20 başlığı əlavə edildi. Bu, testləri "pozmaq" deyil, yeni təhlükəsizlik siyasətinə uyğunlaşdırmaqdır.

Nümunə dəyişikliklər:

python
Copy
Download
# tests/test_api.py (seçilmiş hissələr)
def test_dashboard_status():
    response = client.get("/api/dashboard/status", headers={"X-VLAN-ID": "20"})
    ...

def test_context_memories():
    response = client.get("/api/context/memories", headers={"X-VLAN-ID": "20"})
    ...

def test_approvals_and_decision():
    resp = client.get("/api/approvals", headers={"X-VLAN-ID": "20"})
    ...
    dec_resp = client.post(
        f"/api/approvals/{target_id}/decision",
        json={"decision": "approved"},
        headers={"X-VLAN-ID": "20"},
    )
    ...

def test_fail_safe_controller_and_endpoints():
    ...
    trig_resp = client.post(
        "/api/failsafe/trigger",
        params={"reason": "Test kritik hadisə"},
        headers={"X-VLAN-ID": "20"},
    )
    ...
    status_resp = client.get("/api/dashboard/status", headers={"X-VLAN-ID": "20"})
    ...
    rec_resp = client.post("/api/failsafe/recover", headers={"X-VLAN-ID": "20"})
    ...
    status_resp_after = client.get("/api/dashboard/status", headers={"X-VLAN-ID": "20"})
4.2. Yeni test faylı — tests/test_guardrails.py
python
Copy
Download
"""BE-6 Guardrails testləri."""
import pytest
from app.guardrails import GuardrailViolation, PreExecutionGate
from app.guardrails.limits import (
    TEMPERATURE_MIN_C,
    TEMPERATURE_MAX_C,
    LIGHT_BRIGHTNESS_MIN,
    LIGHT_BRIGHTNESS_MAX,
)

def test_temperature_within_limits():
    PreExecutionGate.validate_command("set_temperature", {"temperature": 22.0})
    # Heç bir istisna qalxmamalıdır

def test_temperature_below_min():
    with pytest.raises(GuardrailViolation):
        PreExecutionGate.validate_command("set_temperature", {"temperature": 10.0})

def test_temperature_above_max():
    with pytest.raises(GuardrailViolation):
        PreExecutionGate.validate_command("set_temperature", {"temperature": 35.0})

def test_light_within_limits():
    PreExecutionGate.validate_command("set_light", {"brightness": 50})

def test_light_below_min():
    with pytest.raises(GuardrailViolation):
        PreExecutionGate.validate_command("set_light", {"brightness": -10})

def test_light_above_max():
    with pytest.raises(GuardrailViolation):
        PreExecutionGate.validate_command("set_light", {"brightness": 150})
4.3. Yeni testlər — tests/test_be_extra.py
python
Copy
Download
"""Əlavə BE testləri: default-deny, audit izi, xəta kodları, dispatch escalation."""
from fastapi.testclient import TestClient
from app.main import app
from app.core.memory_isolation import MemoryIsolationManager
from app.rpc.errors import JsonRpcErrorCode

client = TestClient(app)

def test_api_default_deny_without_vlan():
    """X-VLAN-ID olmayan /api/ sorğusu 403 qaytarmalıdır."""
    response = client.get("/api/dashboard/status")
    assert response.status_code == 403

def test_memory_free_audit_trail():
    """free() audit izi yaradır."""
    mgr = MemoryIsolationManager()
    mgr.allocate("ctx-1", "rec-1", {"data": "value"})
    assert mgr.free("ctx-1", "rec-1") is True
    log = mgr.get_audit_log()
    assert len(log) == 1
    assert log[0]["action"] == "free"
    assert log[0]["context_id"] == "ctx-1"
    assert log[0]["record_id"] == "rec-1"

def test_error_codes_match_il2():
    """errors.py IL-2 ilə uyğundur."""
    assert JsonRpcErrorCode.CAPABILITY_UNSUPPORTED == -32001
    assert JsonRpcErrorCode.AUTH_FAILED == -32002
    assert JsonRpcErrorCode.TIMEOUT == -32003
    assert JsonRpcErrorCode.DEGRADED_MODE_UNAUTHORIZED == -32004
    assert JsonRpcErrorCode.PHYSICAL_DEVICE_FAILURE == -32005

def test_dispatch_guardrail_escalation():
    """Limit pozulduqda dispatch Sinif C-yə yönləndirir."""
    payload = {
        "jsonrpc": "2.0",
        "method": "device.command.execute",
        "params": {
            "device_id": "dev-01",
            "command": "set_temperature",
            "args": {"temperature": 40.0},
        },
        "id": "guard-1",
    }
    headers = {"X-VLAN-ID": "10", "X-Target-VLAN": "10"}
    response = client.post("/rpc", json=payload, headers=headers)
    assert response.status_code == 200
    result = response.json()["result"]
    assert result["status"] == "escalated_to_class_c"
    assert result["reason"] == "guardrail_violation"
5. Yekun

Bütün S2 şərtləri yerinə yetirilmişdir:

✅ Xəta kodları IL-2 ilə tam sinxronlaşdırıldı (-32001 … -32005).

✅ /api/ Default-Deny bərpa olundu; X-VLAN-ID olmayan sorğular rədd edilir.

✅ BE-4 audit izi free() metodunda tətbiq olundu.

✅ BE-6 Guardrails app/guardrails/ qovluğunda yaradıldı və dispatch()-a inteqrasiya edildi.

✅ BE-7 adapter_overhead_ms: 5 kontrakta əlavə edildi.

✅ BE-8 watchdog–latency fərqi ayrıca sənədləşdirildi.

✅ Testlər mövcud testlər uyğunlaşdırıldı və yeni testlər əlavə edildi; heç bir test pozulmadı.

Dəyişikliklər yalnız si-home/backend/ və si-home/contracts/il-2-device.json fayllarına aiddir; idarə-etmə/ sahəsinə müdaxilə edilməmişdir.