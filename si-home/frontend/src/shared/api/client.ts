
const API_HEADERS = {
  "X-VLAN-ID": "20",
};

export async function apiFetch<T>(
  input: string,
  init: RequestInit = {},
): Promise<T> {
  const headers = new Headers(init.headers);

  headers.set("X-VLAN-ID", API_HEADERS["X-VLAN-ID"]);

  if (init.body !== undefined && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }

  const response = await fetch(input, {
    ...init,
    headers,
  });

  if (!response.ok) {
    let message = `API xətası: HTTP ${response.status}`;

    try {
      const body = await response.json() as {
        detail?: string;
        message?: string;
      };

      message = body.detail || body.message || message;
    } catch {
      // JSON olmayan cavab üçün standart xəta saxlanılır.
    }

    throw new Error(message);
  }

  if (response.status === 204) {
    return undefined as T;
  }

  return await response.json() as T;
}
