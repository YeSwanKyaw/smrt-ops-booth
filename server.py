"""SMRT Ops Centre - local booth server.

Runs the game on your own laptop with no internet and no Claude account.
The laptop is the server; the TV's computer connects to it over Wi-Fi.

    python server.py            (port 8000)
    python server.py 8080       (another port)

Uses only the Python standard library.
"""
import json
import os
import socket
import sys
import threading
import time
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 8000

STATE = {}  # booth code -> {"seq": int, "data": latest game state from the workstation}
WALL = {}   # booth code -> time the live wall last checked in
LOCK = threading.Lock()


def booth_of(query):
    b = parse_qs(query).get("booth", ["1"])[0]
    return "".join(c for c in b.lower() if c.isalnum())[:12] or "1"


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def log_message(self, *args):  # keep the console quiet
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_json(self, obj, code=200):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        booth = booth_of(url.query)
        if url.path == "/api/ping":
            return self.send_json({"smrt": True})
        if url.path == "/api/state":
            with LOCK:
                return self.send_json(STATE.get(booth, {"seq": 0}))
        if url.path == "/api/wall":
            with LOCK:
                seen = WALL.get(booth)
            return self.send_json({"age": None if seen is None else time.time() - seen})
        if url.path == "/":
            self.path = "/index.html"
        return super().do_GET()

    def do_POST(self):
        url = urlparse(self.path)
        booth = booth_of(url.query)
        length = int(self.headers.get("Content-Length") or 0)
        if length > 64 * 1024:
            return self.send_json({"error": "too large"}, 413)
        raw = self.rfile.read(length) if length else b"{}"
        if url.path == "/api/state":
            try:
                data = json.loads(raw or b"{}")
            except ValueError:
                return self.send_json({"error": "bad json"}, 400)
            with LOCK:
                seq = STATE.get(booth, {"seq": 0})["seq"] + 1
                STATE[booth] = {"seq": seq, "data": data}
            return self.send_json({"ok": True, "seq": seq})
        if url.path == "/api/wall":
            with LOCK:
                WALL[booth] = time.time()
            return self.send_json({"ok": True})
        return self.send_json({"error": "not found"}, 404)


def lan_addresses():
    found = []
    try:  # the address used to reach the network (no data is actually sent)
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("10.255.255.255", 1))
        found.append(s.getsockname()[0])
        s.close()
    except OSError:
        pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ip = info[4][0]
            if ip not in found and not ip.startswith("127."):
                found.append(ip)
    except OSError:
        pass
    return found


def main():
    try:
        server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    except OSError:
        print(f"Port {PORT} is busy. Try:  python server.py 8080")
        input("Press Enter to close.")
        return
    ips = lan_addresses()
    line = "=" * 64
    print(line)
    print("  SMRT Ops Centre - booth server is running")
    print(line)
    print(f"  LAPTOP (this computer):  http://localhost:{PORT}/#workstation")
    if ips:
        for ip in ips:
            print(f"  TV (other computer):     http://{ip}:{PORT}/#wall")
    else:
        print("  TV: no network found. Join Wi-Fi or a hotspot, then restart.")
    print(f"  TV on this same laptop:  http://localhost:{PORT}/#wall")
    print(line)
    print("  Both devices must be on the same Wi-Fi or hotspot.")
    print("  If Windows asks about the firewall, click Allow.")
    print("  Keep this window open. Press Ctrl+C to stop.")
    print(line)
    try:
        webbrowser.open(f"http://localhost:{PORT}/#workstation")
    except Exception:
        pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")


if __name__ == "__main__":
    main()
