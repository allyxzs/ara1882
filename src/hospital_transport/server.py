"""Local HTTP server: 127.0.0.1 only, stdlib http.server."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import analyze, demo_result
from .web import PAGE_HTML

PORTA = 18820


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, content_type):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE_HTML, "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": "ara1882",
                                         "porta": PORTA}), "application/json")
        elif self.path == "/api/demo":
            self._send(200, json.dumps(demo_result()), "application/json")
        else:
            self._send(404, "not found", "text/plain")

    def do_POST(self):
        if self.path != "/api/schedule":
            self._send(404, "not found", "text/plain")
            return
        length = min(int(self.headers.get("Content-Length") or 0), 1 << 20)
        try:
            payload = json.loads(self.rfile.read(length) or b"{}")
            self._send(200, json.dumps(analyze(payload)), "application/json")
        except Exception as exc:  # honest 400 with the reason
            self._send(400, str(exc), "text/plain")

    def log_message(self, *args):
        pass


def serve():
    print(f"ARA 1882 at http://127.0.0.1:{PORTA}")
    HTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()
