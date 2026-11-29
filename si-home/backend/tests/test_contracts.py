"""Contract tests validating the backend-frontend OpenAPI schema.

Ensures the YAML contract stays in sync with the backend's JSON-RPC error
codes and exposes the schemas the frontend depends on.
"""
from __future__ import annotations

import pathlib
from typing import Any, Iterable

import pytest
import yaml

from app.rpc.errors import JsonRpcErrorCode


CONTRACT_PATH = (
    pathlib.Path(__file__).resolve().parents[2]
    / "contracts"
    / "backend-frontend.yaml"
)

REQUIRED_PATHS = {
    "/health",
    "/rpc",
    "/api/dashboard/status",
    "/api/context/memories",
    "/api/approvals",
    "/api/approvals/{id}/decision",
}

REQUIRED_SCHEMAS = {
    "JsonRpcResponse",
    "JsonRpcError",
    "HttpErrorResponse",
    "ApprovalRecord",
    "CommandExecuteParams",
}

REQUIRED_ERROR_CODES = {
    -32700,
    -32600,
    -32601,
    -32602,
    -32603,
    -32001,
    -32002,
    -32003,
    -32004,
    -32005,
}

REQUIRED_APPROVAL_STATUSES = {"pending", "approved", "rejected", "expired", "consumed"}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _load_contract() -> dict[str, Any]:
    assert CONTRACT_PATH.exists(), f"Contract file not found: {CONTRACT_PATH}"
    with CONTRACT_PATH.open("r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    assert isinstance(data, dict), "Contract must deserialize to a mapping"
    return data


def _iter_operations(spec: dict[str, Any]) -> Iterable[tuple[str, str, dict[str, Any]]]:
    for path, item in spec.get("paths", {}).items():
        if not isinstance(item, dict):
            continue
        for method, operation in item.items():
            if isinstance(operation, dict) and "responses" in operation:
                yield path, method, operation


def _backend_error_codes() -> set[int]:
    """Extract integer codes from JsonRpcErrorCode regardless of its shape."""
    codes: set[int] = set()

    members = getattr(JsonRpcErrorCode, "__members__", None)
    iterable: Iterable[Any]
    if isinstance(members, dict) and members:
        iterable = members.values()
    else:
        try:
            iterable = list(JsonRpcErrorCode)  # type: ignore[arg-type]
        except TypeError:
            iterable = [
                getattr(JsonRpcErrorCode, attr)
                for attr in dir(JsonRpcErrorCode)
                if not attr.startswith("_")
            ]

    for member in iterable:
        value = getattr(member, "value", member)
        try:
            codes.add(int(value))
        except (TypeError, ValueError):
            continue
    return codes


# ---------------------------------------------------------------------------
# Tests — file & structure
# ---------------------------------------------------------------------------

def test_contract_file_exists() -> None:
    assert CONTRACT_PATH.exists(), f"Missing contract: {CONTRACT_PATH}"


def test_contract_is_openapi_3_1() -> None:
    spec = _load_contract()
    assert spec.get("openapi") == "3.1.0", "Contract must target OpenAPI 3.1.0"
    assert "info" in spec and "paths" in spec and "components" in spec


def test_contract_validates_as_openapi() -> None:
    spec = _load_contract()
    pytest.importorskip("openapi_spec_validator")
    from openapi_spec_validator import validate  # type: ignore

    validate(spec)


def test_all_required_paths_present() -> None:
    spec = _load_contract()
    missing = REQUIRED_PATHS - set(spec["paths"].keys())
    assert not missing, f"Missing paths in contract: {sorted(missing)}"


def test_required_schemas_present() -> None:
    spec = _load_contract()
    schemas = spec["components"]["schemas"]
    missing = REQUIRED_SCHEMAS - set(schemas.keys())
    assert not missing, f"Missing schemas: {sorted(missing)}"


# ---------------------------------------------------------------------------
# Tests — error codes
# ---------------------------------------------------------------------------

def test_json_rpc_error_contains_required_codes() -> None:
    spec = _load_contract()
    enum = set(spec["components"]["schemas"]["JsonRpcError"]["properties"]["code"]["enum"])
    missing = REQUIRED_ERROR_CODES - enum
    assert not missing, f"Missing required error codes in YAML enum: {sorted(missing)}"
    for mandatory in (-32601, -32602, -32001, -32002, -32003, -32004, -32005):
        assert mandatory in enum, f"Missing mandatory error code: {mandatory}"


def test_backend_error_codes_match_yaml_enum() -> None:
    spec = _load_contract()
    yaml_codes = set(spec["components"]["schemas"]["JsonRpcError"]["properties"]["code"]["enum"])
    backend_codes = _backend_error_codes()

    assert backend_codes, "Could not extract codes from JsonRpcErrorCode"
    assert backend_codes == yaml_codes, (
        f"Mismatch between backend JsonRpcErrorCode {sorted(backend_codes)} "
        f"and YAML enum {sorted(yaml_codes)}"
    )


# ---------------------------------------------------------------------------
# Tests — /rpc response wiring
# ---------------------------------------------------------------------------

def test_rpc_200_uses_json_rpc_response() -> None:
    spec = _load_contract()
    schema = spec["paths"]["/rpc"]["post"]["responses"]["200"]["content"]["application/json"]["schema"]
    assert schema.get("$ref") == "#/components/schemas/JsonRpcResponse"


def test_rpc_403_uses_http_error_response() -> None:
    spec = _load_contract()
    schema = spec["paths"]["/rpc"]["post"]["responses"]["403"]["content"]["application/json"]["schema"]
    assert schema.get("$ref") == "#/components/schemas/HttpErrorResponse"


def test_all_403_responses_use_http_error_response() -> None:
    spec = _load_contract()
    for path, method, operation in _iter_operations(spec):
        responses = operation.get("responses", {})
        if "403" not in responses:
            continue
        schema = responses["403"].get("content", {}).get("application/json", {}).get("schema", {})
        assert schema.get("$ref") == "#/components/schemas/HttpErrorResponse", (
            f"{method.upper()} {path} 403 must reference HttpErrorResponse, got {schema}"
        )


# ---------------------------------------------------------------------------
# Tests — schema shapes
# ---------------------------------------------------------------------------

def test_approval_record_shape() -> None:
    spec = _load_contract()
    props = spec["components"]["schemas"]["ApprovalRecord"]["properties"]
    expected = {
        "approval_id",
        "status",
        "command_type",
        "target_device_id",
        "params_hash",
        "requested_by",
        "created_at",
        "expires_at",
        "consumed_at",
    }
    missing = expected - set(props.keys())
    assert not missing, f"ApprovalRecord missing fields: {sorted(missing)}"
    assert set(props["status"]["enum"]) == REQUIRED_APPROVAL_STATUSES


def test_command_execute_params_shape() -> None:
    spec = _load_contract()
    props = spec["components"]["schemas"]["CommandExecuteParams"]["properties"]
    for field in ("device_id", "command", "args"):
        assert field in props, f"CommandExecuteParams missing field: {field}"
    args_props = props["args"].get("properties", {})
    for arg in ("temperature", "brightness", "approval_id"):
        assert arg in args_props, f"CommandExecuteParams.args missing: {arg}"
