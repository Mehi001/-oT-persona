from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    """Health check VLAN yoxlanışından azaddır və 200 qaytarır."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert "x-latency-ms" in response.headers


def test_dashboard_status():
    """FE-1 Dashboard statusu düzgün qaytarılır."""
    response = client.get("/api/dashboard/status")
    assert response.status_code == 200
    data = response.json()
    assert data["system"] == "online"
    assert data["activeAgents"] == 12
    assert "pendingApprovals" in data
    assert "latencyMs" in data


def test_context_memories():
    """FE-3 Fərdi yaddaş qeydləri siyahısı qaytarılır."""
    response = client.get("/api/context/memories")
    assert response.status_code == 200
    memories = response.json()
    assert isinstance(memories, list)
    assert len(memories) >= 1
    assert "ownerId" in memories[0]


def test_approvals_and_decision():
    """Sinif C təsdiq sorğusu və qərar qəbulu mexanizmi yoxlanılır."""
    # 1. Gözləyən sorğunu oxu
    resp = client.get("/api/approvals")
    assert resp.status_code == 200
    approvals = resp.json()
    assert len(approvals) >= 1
    target_id = approvals[0]["id"]

    # 2. Qərar göndər
    dec_resp = client.post(
        f"/api/approvals/{target_id}/decision",
        json={"decision": "approved"},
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
