#!/usr/bin/env python3
"""A stand-in for an Exponential installation in CI: answers GET /api/content/v1/version with tests/fixtures/version.json
and the schema hash header, anything else with an RFC 9457 problem. Usage: python3 tests/mock_server.py [port]"""
import http.server
import json
import pathlib
import sys

FIXTURE = pathlib.Path(__file__).parent / "fixtures" / "version.json"


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] == "/api/content/v1/version":
            body = FIXTURE.read_bytes()
            self.send_response(200)
            self.send_header("X-Exponential-Schema", json.loads(body)["schemaHash"])
        else:
            body = json.dumps({"type": "about:blank", "title": "Not found", "status": 404, "code": "not_found"}).encode()
            self.send_response(404)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8765), Handler).serve_forever()
