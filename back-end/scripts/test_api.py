"""Testa os endpoints do back-end deployado.

Uso:
    python scripts/test_api.py                          # usa URL default
    python scripts/test_api.py https://outra-url.com    # override
"""

import sys
import time
import urllib.request
import urllib.error
import json

DEFAULT_BASE_URL = "https://rag-bot-fiap-e9efefcfdtb2ebha.canadacentral-01.azurewebsites.net"
TIMEOUT = 30


def request(method: str, url: str, body: dict | None = None) -> tuple[int, dict | str]:
    data = json.dumps(body).encode() if body is not None else None
    headers = {"Content-Type": "application/json"} if data else {}
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            raw = resp.read().decode()
            try:
                return resp.status, json.loads(raw)
            except json.JSONDecodeError:
                return resp.status, raw
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()
    except urllib.error.URLError as e:
        return 0, f"URLError: {e.reason}"
    except TimeoutError:
        return 0, "timeout"


def check(name: str, status: int, body, expected: int = 200) -> bool:
    ok = status == expected
    icon = "✓" if ok else "✗"
    print(f"  {icon} [{status}] {name}")
    if not ok or isinstance(body, str):
        print(f"      response: {body}")
    elif isinstance(body, dict):
        snippet = json.dumps(body, ensure_ascii=False)
        print(f"      response: {snippet[:200]}")
    return ok


def main() -> int:
    base = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_BASE_URL
    base = base.rstrip("/")
    print(f"Base URL: {base}\n")

    print("1) GET /health")
    start = time.perf_counter()
    status, body = request("GET", f"{base}/health")
    print(f"  (took {time.perf_counter() - start:.2f}s)")
    if not check("health", status, body, expected=200):
        print("\nHealth check failed — abortando.")
        return 1

    print("\n2) GET /collections")
    status, body = request("GET", f"{base}/collections")
    check("list collections", status, body, expected=200)

    print("\n3) POST /chat (sem coleção)")
    payload = {"message": "Oi, tudo bem?", "history": []}
    status, body = request("POST", f"{base}/chat", payload)
    check("chat", status, body, expected=200)

    print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
