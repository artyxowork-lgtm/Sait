"""Простой сервер для сайта на Railway. На GitHub Pages он не нужен."""
import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.getenv("PORT", "8080"))


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "public, max-age=300")
        super().end_headers()

    def send_head(self):
        # отдаём только сайт, служебные файлы не показываем
        name = self.path.split("?")[0].lstrip("/")
        if name and name not in ("index.html", "favicon.ico"):
            self.path = "/index.html"
        return super().send_head()


if __name__ == "__main__":
    print(f"Сайт запущен на порту {PORT}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), partial(Handler, directory=ROOT)).serve_forever()
