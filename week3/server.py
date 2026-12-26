
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

HOST = "localhost"
PORT = 8000
APP_NAME = "Todo API"
VERSION = "0.1"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        data = {
            "app": APP_NAME,
            "version": VERSION,
            "message": f"Xin chao tu {APP_NAME} v{VERSION}",
        }
        body = json.dumps(data)
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body.encode())

print(f"Server chay tai http://{HOST}:{PORT}")
HTTPServer((HOST, PORT), Handler).serve_forever()