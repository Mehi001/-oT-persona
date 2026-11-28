"""S3 mənfi və sərhəd ssenari testləri (QA-S3-001 / TSK-033)."""
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.core.memory_isolation import MemoryIsolationManager
from app.guardrails import GuardrailViolation, PreExecutionGate

client = TestClient(app)

API_HEADERS = {"X-VLAN-ID": "20"}
RPC_HEADERS = {"X-VLAN-ID": "10", "X-Target-VLAN": "10"}


def test_missing_vlan_rejected():
    """X-VLAN-ID başlığı olmadan sorğu 403 qaytarmalıdır."""
    response = client.get("/api/dashboard/status")
    assert response.status_code == 403
    body = response.json()
    assert "error" in body
    assert body["error"]["code"] == -32005


def test_invalid_vlan_rejected():
    """İcazəsiz VLAN (99) 403 qaytarmalıdır."""
    response = client.get(
        "/api/dashboard/status",
        headers={"X-VLAN-ID": "99"},
    )
    assert response.status_code == 403
    body = response.json()
    assert "error" in body
    assert body["error"]["code"] == -32005


def test_unknown_capability_rejected():
    """Naməlum capability qeydiyyatdan keçməməli və rədd edilməlidir."""
    payload = {
        "jsonrpc": "2.0",
        "method": "device.command.execute",
        "params": {
            "device_id": "dev-01",
            "command": "nonexistent_capability_xyz",
            "args": {},
        },
        "id": "neg-1",
    }
    response = client.post("/rpc", json=payload, headers=RPC_HEADERS)
    assert response.status_code == 200
    body = response.json()
    assert "error" in body, f"Naməlum capability qəbul edildi: {body}"
    assert body["error"]["code"] in (-32001, -32601, -32602)


def test_guardrail_missing_temperature():
    """Parametrsiz set_temperature çağırışı xəta verməlidir."""
    payload = {
        "jsonrpc": "2.0",
        "method": "device.command.execute",
        "params": {
            "device_id": "dev-01",
            "command": "set_temperature",
            "args": {},
        },
        "id": "neg-2",
    }
    response = client.post("/rpc", json=payload, headers=RPC_HEADERS)
    body = response.json()
    is_error = "error" in body
    result = body.get("result", {}) if isinstance(body.get("result"), dict) else {}
    is_escalated = result.get("status") == "escalated_to_class_c"
    assert is_error or is_escalated, f"Parametrsiz çağırış qəbul edildi: {body}"


def test_guardrail_invalid_param_type():
    """Yanlış tipli parametr xəta verməlidir."""
    payload = {
        "jsonrpc": "2.0",
        "method": "device.command.execute",
        "params": {
            "device_id": "dev-01",
            "command": "set_temperature",
            "args": {"temperature": "isti"},
        },
        "id": "neg-3",
    }
    response = client.post("/rpc", json=payload, headers=RPC_HEADERS)
    body = response.json()
    is_error = "error" in body
    result = body.get("result", {}) if isinstance(body.get("result"), dict) else {}
    is_escalated = result.get("status") == "escalated_to_class_c"
    assert is_error or is_escalated, f"Yanlış tipli parametr qəbul edildi: {body}"


def test_unapproved_class_c_rejected():
    """Approval olmadan Sinif C əməliyyatı bloklanmalıdır."""
    payload = {
        "jsonrpc": "2.0",
        "method": "device.command.execute",
        "params": {
            "device_id": "dev-01",
            "command": "unlock_front_door",
            "args": {},
        },
        "id": "neg-4",
    }
    response = client.post("/rpc", json=payload, headers=RPC_HEADERS)
    body = response.json()
    if "result" in body and isinstance(body["result"], dict):
        status = body["result"].get("status")
        assert status in (
            "escalated_to_class_c",
            "pending_approval",
            "rejected",
            "blocked",
        ), f"Təsdiqlənməmiş Sinif C icra olundu: {body}"
    else:
        assert "error" in body, f"Sinif C üçün nə xəta, nə də bloklama: {body}"


def test_cross_vlan_memory_isolation():
    """Fərqli VLAN kontekstində yaddaş oxuma cəhdi sızma verməməlidir."""
    manager = MemoryIsolationManager()
    manager.allocate("vlan_a_ctx", "secret_rec", {"secret": "vlan_a_data"})
    manager.allocate("vlan_b_ctx", "public_rec", {"public": "vlan_b_data"})
    assert manager.verify_isolation("vlan_a_ctx", "vlan_b_ctx") is True
    ids_a = set(manager._store.get("vlan_a_ctx", {}).keys())
    ids_b = set(manager._store.get("vlan_b_ctx", {}).keys())
    assert ids_a.isdisjoint(ids_b), "VLAN-lar arasında yaddaş sızması var"
    assert "secret_rec" not in ids_b


def test_memory_delete_isolation():
    """ContextMemory DELETE əməliyyatı doğrulanmalıdır."""
    manager = MemoryIsolationManager()
    manager.allocate("ctx_del_1", "rec_1", {"data": "to_delete"})
    manager.allocate("ctx_del_2", "rec_2", {"data": "to_keep"})
    assert manager.free("ctx_del_1", "rec_1") is True
    assert "rec_1" not in manager._store.get("ctx_del_1", {})
    assert "rec_2" in manager._store.get("ctx_del_2", {})
    log = manager.get_audit_log()
    assert len(log) == 1
    assert log[0]["action"] == "free"
    assert log[0]["context_id"] == "ctx_del_1"
    assert log[0]["record_id"] == "rec_1"


def test_fake_approval_rejected():
    """Saxta approval ID (fake-123) göndərildikdə əməliyyat bloklanmalı və pending qalmalıdır (QA-S3-002 / TSK-040)."""
    payload = {
        "jsonrpc": "2.0",
        "method": "device.command.execute",
        "params": {
            "device_id": "dev-01",
            "command": "unlock_front_door",
            "args": {"approval_id": "fake-unauthorized-token-123"},
        },
        "id": "neg-fake-appr",
    }
    response = client.post("/rpc", json=payload, headers=RPC_HEADERS)
    body = response.json()
    assert "result" in body
    assert body["result"]["status"] == "pending_approval"
    assert body["result"]["reason"] == "requires_valid_approval_token"


def test_valid_approval_accepted():
    """Server-side təsdiqlənmiş etibarlı tokenlə Sinif C əmri icraya qəbul edilməlidir."""
    payload = {
        "jsonrpc": "2.0",
        "method": "device.command.execute",
        "params": {
            "device_id": "dev-01",
            "command": "unlock_front_door",
            "args": {"approval_id": "appr-valid-test-token"},
        },
        "id": "pos-valid-appr",
    }
    response = client.post("/rpc", json=payload, headers=RPC_HEADERS)
    body = response.json()
    assert "result" in body
    assert body["result"]["status"] == "queued"

