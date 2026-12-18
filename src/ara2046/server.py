"""Local-only HTTP server on 127.0.0.1 (http.server, stdlib only)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import AGENT, PORT, analyze, demo_result
from .web import pagina_html


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _send(self, status, content_type, body):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _json(self, status, obj):
        self._send(status, "application/json; charset=utf-8", json.dumps(obj, ensure_ascii=False))

    def do_GET(self):
        if self.path == "/":
            self._send(200, "text/html; charset=utf-8", pagina_html())
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": AGENT, "porta": PORT})
        elif self.path == "/api/demo":
            self._json(200, demo_result())
        else:
            self._json(404, {"ok": False, "error": "not found"})

    def do_POST(self):
        if self.path != "/api/evaluate":
            return self._json(404, {"ok": False, "error": "not found"})
        try:
            length = min(int(self.headers.get("Content-Length", 0)), 1_000_000)
            payload = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, analyze(payload))
        except Exception as exc:  # noqa: BLE001 - report as 400 JSON
            self._json(400, {"ok": False, "error": str(exc)})


def make_server(port=PORT):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve(port=PORT):
    print(f"ARA 2046 Robot Ethics Scenario Lab at http://127.0.0.1:{port}")
    make_server(port).serve_forever()
