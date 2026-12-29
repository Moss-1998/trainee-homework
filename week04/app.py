import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit

from storage import add_todo, init_db, list_todos


class TodoHandler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        text = json.dumps(data, ensure_ascii=False)
        body = text.encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != "/todos":
            return self.send_json(404, {"error": "路径不存在"})

        self.send_json(200, list_todos())

    def do_POST(self):
        url = urlsplit(self.path)
        if url.path != "/todos":
            return self.send_json(404, {"error": "路径不存在"})

        if self.headers.get_content_type() != "application/json":
            return self.send_json(400, {"error": "请使用 application/json"})

        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0:
                return self.send_json(400, {"error": "请求体不能为空"})

            body = self.rfile.read(length)
            text = body.decode("utf-8")
            data = json.loads(text)
        except ValueError:
            return self.send_json(400, {"error": "请求格式错误"})

        title = None
        if isinstance(data, dict):
            title = data.get("title")

        if not isinstance(title, str) or not title.strip():
            return self.send_json(400, {"error": "title 必须是非空字符串"})

        todo = add_todo(title.strip())
        self.send_json(201, todo)


if __name__ == "__main__":
    init_db()
    with HTTPServer(("127.0.0.1", 8000), TodoHandler) as server:
        print("http://127.0.0.1:8000/todos")
        server.serve_forever()
