"""Local lab interface. Uses the same interpreter as main.py."""
from stages import analyse
import json
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from main import ROOT, InputError, run


class Handler(BaseHTTPRequestHandler):
    def respond(self, text, kind="text/plain"):
        data = text.encode()
        self.send_response(200)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self.respond((ROOT / "index.html").read_text(encoding="utf8"), "text/html")
        elif self.path == "/examples":
            samples = {p.stem: p.read_text(encoding="utf8") for p in sorted((ROOT / "examples").glob("*.ppl"))}
            self.respond(json.dumps(samples), "application/json")
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/run" or self.headers.get("Content-Type") != "application/json":
            return self.send_error(400)
        try:
            length = int(self.headers.get("Content-Length", "-1"))
            if not 0 < length <= 65536:
                return self.send_error(413)
            source = json.loads(self.rfile.read(length))
            if not isinstance(source, str):
                return self.send_error(400)
            self.respond(json.dumps(analyse(source)), "application/json")
        except ValueError as error:
            self.respond(str(error))


if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        url = f"http://127.0.0.1:{server.server_port}/"
        print("Open", url, "• Ctrl+C to stop", flush=True)
        webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
