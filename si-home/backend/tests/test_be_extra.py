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
