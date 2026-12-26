
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

HOST = "localhost"
PORT = 8000
APP_NAME = "Todo API"
VERSION = "0.2"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            status = 200
            data = {"app": APP_NAME, "version": VERSION,
                    "message": f"Xin chao tu {APP_NAME} v{VERSION}"}
        elif self.path == "/health":
            status = 200
            data = {"status": "ok"}
        elif self.path == "/version":
            status = 200
            data = {"version": VERSION}
        elif self.path == "/about":
            status = 200
            data = {"name": "Ten cua ban", "started": "2026-12-16"}
        else:
            status = 404
            data = {"error": "Not found", "path": self.path}

        body = json.dumps(data)
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body.encode())

print(f"Server chay tai http://{HOST}:{PORT}")
HTTPServer((HOST, PORT), Handler).serve_forever()