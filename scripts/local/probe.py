"""Probe only the fixed Arani loopback origin with explicitly scoped trust."""

import argparse
import ssl

import httpx

from backend.arani.app import LIVE, READY
from backend.arani.settings import PRIVATE, private_secret

ORIGIN = "https://127.0.0.1:8443"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expect", choices=("ready", "unready"), default="ready")
    options = parser.parse_args()
    context = ssl.create_default_context(cafile=str(PRIVATE / "localhost.pem"))
    key = private_secret(PRIVATE / "operator.secret").get_secret_value()

    with httpx.Client(base_url=ORIGIN, verify=context, trust_env=False, timeout=6) as client:
        def verify(route: str, status: int, body: dict, *, operator: bool = False) -> None:
            headers = {"X-Arani-Operator-Key": key} if operator else {}
            response = client.get(route, headers=headers, follow_redirects=False)
            if response.status_code != status:
                raise SystemExit(f"Unexpected HTTP {response.status_code} for {route}")
            content = response.json()
            valid = (content.get("code") == body["code"]) if "code" in body else content == body
            if not valid:
                raise SystemExit(f"Unexpected response shape for {route}")
            print(f"{route} HTTP {status} {'operator' if operator else 'public'}")

        verify(LIVE, 200, {"status": "live"})
        verify(READY, 404, {"code": "resource_not_found"})
        verify(READY, 200 if options.expect == "ready" else 503, {"status": options.expect}, operator=True)


if __name__ == "__main__":
    main()
