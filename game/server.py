#!/usr/bin/env python3
"""Serve the game and keep one shared save, for a home network. usage: server.py [HOST] [PORT]

Default is this machine only. Use 0.0.0.0 to reach it from a phone on the LAN.
shortcut: no login, anyone on that network can read or replace the save; add auth before exposing it further.
"""
import json
import os
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
SAVE = os.environ.get("REMPARTS_SAVE") or os.path.join(ROOT, "save.json")
PUBLIC = {"/", "/index.html", "/content.js", "/core.js"}
LIMIT = 64 * 1024


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/save":
            try:
                with open(SAVE, "rb") as f:
                    data = f.read()
            except FileNotFoundError:
                return self.send_error(404)
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            return self.wfile.write(data)
        if path not in PUBLIC:
            return self.send_error(404)
        super().do_GET()

    def do_HEAD(self):
        self.send_error(405)

    def do_PUT(self):
        length = self.headers.get("Content-Length", "")
        # The JSON content type forces a preflight from other websites, which we never answer.
        if self.path != "/save" or self.headers.get("Content-Type") != "application/json":
            return self.send_error(400)
        if not length.isdigit() or not 0 < int(length) <= LIMIT:
            return self.send_error(413)
        data = self.rfile.read(int(length))
        try:
            if not isinstance(json.loads(data), dict):
                raise ValueError
        except ValueError:
            return self.send_error(400)
        with open(SAVE + ".tmp", "wb") as f:
            f.write(data)
        os.replace(SAVE + ".tmp", SAVE)
        self.send_response(204)
        self.end_headers()


if __name__ == "__main__":
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 8787
    print(f"http://{host}:{port}")
    ThreadingHTTPServer((host, port), Handler).serve_forever()
