"""Real HTTP exchanges with the local TLS server and compiled frontend."""

import re
import ssl
from uuid import UUID

import httpx
import pytest

from backend.arani.app import LIVE, READY
from backend.arani.settings import PRIVATE, private_secret


@pytest.fixture
def client():
    context = ssl.create_default_context(cafile=str(PRIVATE / "localhost.pem"))
    with httpx.Client(base_url="https://127.0.0.1:8443", verify=context, trust_env=False, timeout=6) as client:
        yield client


def test_liveness_and_operator_boundary(client):
    live = client.get(LIVE)
    assert live.status_code == 200 and live.json() == {"status": "live"}
    assert live.headers["cache-control"] == "no-store"
    for headers in ({}, {"X-Arani-Operator-Key": "wrong-operator-key"}):
        denied = client.get(READY, headers=headers)
        assert denied.status_code == 404
        assert denied.json()["code"] == "resource_not_found"
    key = private_secret(PRIVATE / "operator.secret").get_secret_value()
    assert client.get(READY, headers=[("X-Arani-Operator-Key", key)] * 2).status_code == 404
    ready = client.get(READY, headers={"X-Arani-Operator-Key": key})
    assert ready.status_code == 200 and ready.json() == {"status": "ready"}
    assert ready.headers["cache-control"] == "no-store"


def test_shell_navigation_refresh_and_assets(client):
    root = client.get("/")
    about = client.get("/about", headers={"Accept": "text/html"})
    assert about.status_code == root.status_code == 200
    assert client.get("/about").content == about.content == root.content
    assert client.head("/about").status_code == 200
    assert "text/html" in about.headers["content-type"]
    assets = re.findall(r'(?:src|href)="(/assets/[^"]+)"', root.text)
    assert len(assets) >= 2
    for path in assets:
        asset = client.get(path)
        assert asset.status_code == 200 and len(asset.content) > 0
        assert "text/html" not in asset.headers["content-type"]
    assert any(b"Ignite what you know." in client.get(path).content for path in assets if path.endswith(".js"))


def test_errors_keep_their_status_and_provenance(client):
    for path in ("/api/v1/unknown", "/assets/missing.js", "/unknown"):
        error = client.get(path, headers={"Accept": "text/html", "X-Request-ID": "caller-supplied"})
        assert error.status_code == 404
        assert error.headers["content-type"] == "application/problem+json"
        assert error.json()["status"] == 404 and error.json()["code"] == "resource_not_found"
        rid = error.headers["x-request-id"]
        assert str(UUID(rid)) == rid == error.json()["correlation_id"]
    invalid_method = client.post(LIVE)
    assert invalid_method.status_code == 405
    assert set(invalid_method.headers["allow"].split(", ")) == {"GET", "HEAD"}
    head = client.head(LIVE)
    assert head.status_code == 200 and head.content == b""


def test_untrusted_tls_exchange_is_rejected():
    with httpx.Client(trust_env=False, timeout=6) as untrusted:
        with pytest.raises(httpx.ConnectError, match="CERTIFICATE_VERIFY_FAILED"):
            untrusted.get("https://127.0.0.1:8443/")
