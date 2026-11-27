"""Device domain xidməti — BE-2 / DOC-001.
VLAN yoxlaması device əməliyyatlarından əvvəl aparılmalıdır.
"""
from typing import Any, Protocol


class DeviceService(Protocol):
    async def execute_command(
        self, device_id: str, command: str, args: dict[str, Any]
    ) -> dict[str, Any]: ...

    async def get_state(self, device_id: str) -> dict[str, Any]: ...

    async def stream_telemetry(
        self, device_id: str, stream_id: str | None
    ) -> dict[str, Any]: ...
