from __future__ import annotations

import hmac
import json
from collections.abc import Callable
from dataclasses import dataclass
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

from . import __version__

SourceLoader = Callable[[], list[str]]


@dataclass(frozen=True)
class ApiConfig:
    token: str
    host: str = "127.0.0.1"
    port: int = 37373

    def __post_init__(self) -> None:
        if self.host != "127.0.0.1":
            raise ValueError("helper must bind to the IPv4 loopback address")
        if not self.token:
            raise ValueError("a non-empty capability token is required")


class ApiApplication:
    def __init__(self, config: ApiConfig, source_loader: SourceLoader | None = None) -> None:
        self.config = config
        self._source_loader = source_loader or self._load_soundfetch_sources

    @staticmethod
    def _load_soundfetch_sources() -> list[str]:
        import soundfetch

        return soundfetch.provider_names()

    def dispatch(self, method: str, path: str, authorization: str | None) -> tuple[int, dict]:
        route = urlsplit(path).path
        if method == "GET" and route == "/v1/health":
            return HTTPStatus.OK, {
                "ok": True,
                "api_version": "v1",
                "helper_version": __version__,
            }

        if not self._is_authorized(authorization):
            return HTTPStatus.UNAUTHORIZED, {"ok": False, "error": "unauthorized"}

        if method == "GET" and route == "/v1/sources":
            return HTTPStatus.OK, {"ok": True, "sources": self._source_loader()}

        return HTTPStatus.NOT_FOUND, {"ok": False, "error": "not_found"}

    def _is_authorized(self, authorization: str | None) -> bool:
        if not authorization or not authorization.startswith("Bearer "):
            return False
        supplied = authorization.removeprefix("Bearer ")
        return hmac.compare_digest(supplied, self.config.token)


def build_handler(app: ApiApplication) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        server_version = "SoundfetchVSTHelper/0.1"
        sys_version = ""

        def do_GET(self) -> None:
            status, payload = app.dispatch("GET", self.path, self.headers.get("Authorization"))
            body = json.dumps(payload, separators=(",", ":")).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format: str, *args: object) -> None:
            # Production logging will be structured and must redact credentials.
            return

    return Handler


def serve(config: ApiConfig, source_loader: SourceLoader | None = None) -> None:
    app = ApiApplication(config, source_loader)
    server = ThreadingHTTPServer((config.host, config.port), build_handler(app))
    server.serve_forever()
