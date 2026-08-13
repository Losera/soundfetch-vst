from http import HTTPStatus

import pytest

from soundfetch_vst_helper.api import ApiApplication, ApiConfig


def test_health_is_public_and_versioned() -> None:
    app = ApiApplication(ApiConfig(token="secret"), source_loader=list)

    status, payload = app.dispatch("GET", "/v1/health", None)

    assert status == HTTPStatus.OK
    assert payload["ok"] is True
    assert payload["api_version"] == "v1"


def test_sources_requires_bearer_token() -> None:
    app = ApiApplication(ApiConfig(token="secret"), source_loader=lambda: ["archive"])

    status, payload = app.dispatch("GET", "/v1/sources", "Bearer wrong")

    assert status == HTTPStatus.UNAUTHORIZED
    assert payload == {"ok": False, "error": "unauthorized"}


def test_sources_are_returned_after_authentication() -> None:
    app = ApiApplication(
        ApiConfig(token="secret"), source_loader=lambda: ["archive", "freesound", "video"]
    )

    status, payload = app.dispatch("GET", "/v1/sources?ignored=true", "Bearer secret")

    assert status == HTTPStatus.OK
    assert payload["sources"] == ["archive", "freesound", "video"]


@pytest.mark.parametrize(
    "host", ["0.0.0.0", "::1", "localhost", "192.0.2.1", "example.com"]
)
def test_non_loopback_bind_is_rejected(host: str) -> None:
    with pytest.raises(ValueError, match="loopback"):
        ApiConfig(token="secret", host=host)


def test_empty_token_is_rejected() -> None:
    with pytest.raises(ValueError, match="token"):
        ApiConfig(token="")
