
from http.server import BaseHTTPRequestHandler, HTTPServer
import json



HOST = "localhost"
PORT = 8000
APP_NAME = "Todo API"
VERSION = "0.2"

def make_todos(n):
    todos = []
    for i in range(1,n+1):
        todos.append({
            "id": i,
            "title": f"Viec so {i}",
            "done": i % 2 == 0
        })
    return todos

def count_pending(todos): #nhận danh sách
    count = 0
    for todo in todos: #duyệt từng todo
        if not todo["done"]: #viết tương tự if todo["done"] == False:
            count += 1
        return count


def find_todo(todos,todo_id):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    return None
def route(path): #path là tham số chứa đường dẫn Client truy cập.
        """Nhan duong dan, tra ve (status, data)."""
        if path == "/": #trả thông tin ứng dụng.
            
            return 200, {"app": APP_NAME, "version": VERSION,
                    "message": f"Xin chao tu {APP_NAME} v{VERSION}"}
        elif path == "/health": #trả trạng thái server.
            return 200, {"status": "ok"}
        elif path == "/version": #trả phiên bản.
             return 200, {"version": VERSION}
        elif path == "/todos":
            return 200, {"count": len(TODOS), "pending": count_pending(TODOS),"todos": TODOS}
        elif path == "/about": #trả phiên bản.
            return 200, {
                "app": APP_NAME,
                "message": "This is my first Todo API"
            }
        else:
            return 404, {"error": "Not found", "path": path}
TODOS = make_todos(5) #tham số việc làm có 5
result = find_todo(TODOS, 10)
print(result)
class Handler(BaseHTTPRequestHandler):
    def do_GET(self): #Khi Client gửi yêu cầu GET, Python gọi hàm này.
        status, data = route(self.path)
        body = json.dumps(data)
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body.encode())

print(f"Server chay tai http://{HOST}:{PORT}")
HTTPServer((HOST, PORT), Handler).serve_forever()