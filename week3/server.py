
from http.server import BaseHTTPRequestHandler, HTTPServer
import json



HOST = "localhost"
PORT = 8000
APP_NAME = "Todo API"
VERSION = "0.2"

TODOS = []

for i in range(1, 4):
    TODOS.append({
        "id": i,
        "title": f"Viec so {i}",
        "done": False
    })

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            status = 200
            data = {"app": APP_NAME, "version": VERSION,
                    "message": f"Xin chao tu {APP_NAME} v{VERSION}"}
        elif self.path == "/health":
            status = 200
            data = {"status": "ok"}
        elif self.path == "/todos":
            status = 200
            data = {"count": len(TODOS), "todos": TODOS}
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