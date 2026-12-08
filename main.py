"""Serves the browser Snake game (snake.html) over HTTP.

Uses only the Python standard library, so no requirements are needed.
"""
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler

HERE = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get("PORT", "4001"))


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=HERE, **kwargs)

    def do_GET(self):
        # Serve the game at "/" so the health check gets HTTP 200.
        if self.path in ("/", "/index.html", "/health"):
            self.path = "/snake.html"
        super().do_GET()


if __name__ == "__main__":
    print(f"Snake running on http://0.0.0.0:{PORT}", flush=True)
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
