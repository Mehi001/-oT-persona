from fastapi.testclient import TestClient
from app.main import app
from app.core.fail_safe import fail_safe_controller
from app.core.memory_isolation import ContextLeakageFilter, memory_isolation_manager

client = TestClient(app)

API_HEADERS = {"X-VLAN-ID": "20"}


def test_health_check():
    """Health check VLAN yoxlanışından azaddır və 200 qaytarır."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert "x-latency-ms" in response.headers


def test_dashboard_status():
    """FE-1 Dashboard statusu düzgün qaytarılır."""
    response = client.get("/api/dashboard/status", headers=API_HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert data["system"] in ["online", "degraded", "safe_mode"]
    assert data["activeAgents"] == 12
    assert "pendingApprovals" in data
    assert "latencyMs" in data


def test_context_memories():
    """FE-3 Fərdi yaddaş qeydləri siyahısı qaytarılır."""
    response = client.get("/api/context/memories", headers=API_HEADERS)
    assert response.status_code == 200
    memories = response.json()
    assert isinstance(memories, list)
    assert len(memories) >= 1
    assert "ownerId" in memories[0]


def test_approvals_and_decision():
    """Sinif C təsdiq sorğusu və qərar qəbulu mexanizmi yoxlanılır."""
    resp = client.get("/api/approvals", headers=API_HEADERS)
    assert resp.status_code == 200
    approvals = resp.json()
    assert len(approvals) >= 1
    target_id = approvals[0]["id"]

    dec_resp = client.post(
        f"/api/approvals/{target_id}/decision",
        json={"decision": "approved"},
        headers=API_HEADERS,
    )
    assert dec_resp.status_code == 200
    result = dec_resp.json()
    assert result["status"] == "approved"
    assert result["id"] == target_id


def test_vlan_security_default_deny():
    """VLAN başlığı olmayan RPC sorğusu 403 Forbidden qaytarmalıdır (Default-Deny)."""
    payload = {
        "jsonrpc": "2.0",
        "method": "device.state.get",
        "params": {"device_id": "dev-01"},
        "id": "test-1",
    }
    response = client.post("/rpc", json=payload)
    assert response.status_code == 403
    assert response.json()["error"]["code"] == -32005


def test_vlan_security_allowed():
    """Doğru VLAN başlıqlı sorğu qəbul edilməlidir."""
    payload = {
        "jsonrpc": "2.0",
        "method": "device.state.get",
        "params": {"device_id": "dev-01"},
        "id": "test-2",
    }
    headers = {"X-VLAN-ID": "10", "X-Target-VLAN": "10"}
    response = client.post("/rpc", json=payload, headers=headers)
    assert response.status_code == 200
    assert response.json()["jsonrpc"] == "2.0"


def test_fail_safe_controller_and_endpoints():
    """BE-5: Fail-Safe v1 nəzarətçisi və API idarəetməsi yoxlanılır."""
    fail_safe_controller.recover()
    assert fail_safe_controller.get_state().value == "normal"

    # API vasitəsilə təhlükəsizlik rejimini aktivləşdir
    trig_resp = client.post(
        "/api/failsafe/trigger",
        params={"reason": "Test kritik hadisə"},
        headers=API_HEADERS,
    )
    assert trig_resp.status_code == 200
    assert trig_resp.json()["status"] == "safe_mode"

    # Dashboard-da statusun safe_mode olmasını yoxla
    status_resp = client.get("/api/dashboard/status", headers=API_HEADERS)
    assert status_resp.json()["system"] == "safe_mode"

    # Sistemi bərpa et
    rec_resp = client.post("/api/failsafe/recover", headers=API_HEADERS)
    assert rec_resp.status_code == 200
    assert rec_resp.json()["status"] == "normal"

    # Yenidən dashboard statusunu yoxla
    status_resp_after = client.get("/api/dashboard/status", headers=API_HEADERS)
    assert status_resp_after.json()["system"] == "online"


def test_memory_isolation_and_leakage_filter():
    """BE-4: ADR-003 sızma filtri və yaddaş izolyasiyası yoxlanılır."""
    raw_text = "Mənim parol: SecretPass123 və kartım 4169-1234-5678-9012 burada saxlanılsın"
    sanitized = ContextLeakageFilter.sanitize(raw_text)
    assert "SecretPass123" not in sanitized
    assert "4169-1234-5678-9012" not in sanitized
    assert "[REDACTED_SENSITIVE]" in sanitized

    # İki istifadəçi kontekstinin izolyasiyası
    memory_isolation_manager.allocate("USR-001", "key-a", {"val": "A"})
    memory_isolation_manager.allocate("USR-002", "key-b", {"val": "B"})
    assert memory_isolation_manager.verify_isolation("USR-001", "USR-002") is True


def test_api_default_deny_without_vlan():
    response = client.get("/api/dashboard/status")
    assert response.status_code == 403
    body = response.json()
    assert "error" in body
    assert body["error"]["code"] == -32005

