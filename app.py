import json
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from chatbot import StoreChatbot


BASE_DIR = Path(__file__).resolve().parent
chatbot = StoreChatbot("data/knowledge_base.json")


class ChatHandler(BaseHTTPRequestHandler):
    routes = {
        "/": BASE_DIR / "templates" / "index.html",
        "/static/style.css": BASE_DIR / "static" / "style.css",
        "/static/script.js": BASE_DIR / "static" / "script.js",
    }

    def _send_json(self, payload: dict, status: int = 200):
        content = json.dumps(payload, ensure_ascii=False).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        path = urlparse(self.path).path

        if path == "/health":
            self._send_json({"status": "ok"})
            return

        file_path = self.routes.get(path)

        if not file_path or not file_path.is_file():
            self._send_json({"error": "Recurso não encontrado."}, 404)
            return

        content = file_path.read_bytes()
        content_type = (
            mimetypes.guess_type(file_path.name)[0]
            or "application/octet-stream"
        )

        self.send_response(200)
        self.send_header(
            "Content-Type",
            f"{content_type}; charset=utf-8"
        )
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_POST(self):
        if urlparse(self.path).path != "/api/chat":
            self._send_json({"error": "Recurso não encontrado."}, 404)
            return

        try:
            content_length = min(
                int(self.headers.get("Content-Length", 0)),
                2048,
            )

            payload = json.loads(
                self.rfile.read(content_length) or b"{}"
            )

        except (ValueError, json.JSONDecodeError):
            self._send_json(
                {"error": "Conteúdo JSON inválido."},
                400,
            )
            return

        message = str(payload.get("message", "")).strip()

        if not message:
            self._send_json(
                {"error": "Digite uma mensagem para continuar."},
                400,
            )
        elif len(message) > 500:
            self._send_json(
                {
                    "error":
                    "A mensagem deve ter no máximo 500 caracteres."
                },
                400,
            )
        else:
            self._send_json(chatbot.respond(message))

    def log_message(self, format, *args):
        # Evita registrar o conteúdo das conversas.
        return


if __name__ == "__main__":
    server = ThreadingHTTPServer(
        ("0.0.0.0", 5000),
        ChatHandler,
    )

    print(
        "Assistente Aurora disponível em "
        "http://localhost:5000"
    )

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
        server.server_close()