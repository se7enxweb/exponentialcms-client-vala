#!/usr/bin/env python3
"""A stand-in for an Exponential installation in CI: answers GET /api/content/v1/version with tests/fixtures/version.json
and the schema hash header, POST /api/content/v1/editorial/objects/42/lock (a write operation: the method, the
Content-Type and the JSON body are checked) with a lock, anything else with an RFC 9457 problem.
Usage: python3 tests/mock_server.py [port]"""
import http.server
import json
import pathlib
import sys

FIXTURE = pathlib.Path(__file__).parent / "fixtures" / "version.json"


def problem(status, title, code):
    return status, json.dumps({"type": "about:blank", "title": title, "status": status, "code": code}).encode()


class Handler(http.server.BaseHTTPRequestHandler):
    def answer(self, status, body, schema=None, ctype="application/json"):
        self.send_response(status)
        if schema:
            self.send_header("X-Exponential-Schema", schema)
        self.send_header("Content-Type", ctype if status < 400 else "application/problem+json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.split("?")[0] == "/api/content/v1/version":
            body = FIXTURE.read_bytes()
            self.answer(200, body, json.loads(body)["schemaHash"])
        else:
            self.answer(*problem(404, "Not found", "not_found"))

    def do_POST(self):
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b""
        if self.path.split("?")[0] != "/api/content/v1/editorial/objects/42/lock":
            self.answer(*problem(404, "Not found", "not_found"))
            return
        ctype = (self.headers.get("Content-Type") or "").split(";")[0].strip()
        if ctype != "application/json":
            self.answer(*problem(415, f"Content-Type is {ctype or 'missing'}, not application/json", "unsupported_media_type"))
            return
        try:
            sent = json.loads(raw)
        except ValueError:
            self.answer(*problem(400, "The body is not JSON", "invalid_body"))
            return
        if sent != {"language": "eng-GB"}:
            self.answer(*problem(400, f"Unexpected body {raw!r}", "invalid_body"))
            return
        lock = {"objectId": 42, "language": sent["language"], "held": True, "userId": 14, "userName": "Administrator",
                "acquired": "2026-12-18T10:00:00+00:00", "expires": "2026-12-18T10:30:00+00:00", "mine": True}
        self.answer(200, json.dumps(lock).encode())

    def log_message(self, *args):
        pass


http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8765), Handler).serve_forever()
