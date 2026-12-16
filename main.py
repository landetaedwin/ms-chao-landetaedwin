import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

# En OpenShift se usa el 8000; en local se puede cambiar para correr ambos servicios.
PORT = int(os.environ.get("PORT", "8000"))


class ChaoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/live":
            self.responder(200, "ok")
        elif path == "/chao":
            self.responder(200, "chao")
        else:
            self.responder(404, "no encontrado")

    def responder(self, status, message):
        body = message.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print(f"ms-chao escuchando en el puerto {PORT}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), ChaoHandler).serve_forever()
