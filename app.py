#!/usr/bin/env python3
import argparse
import http.server
import json
import os
import signal
import socket
import socketserver
import sys
import threading
from datetime import datetime

REQUESTS_TOTAL = 0
START_TIME = datetime.utcnow()


class Handler(http.server.BaseHTTPRequestHandler):
    server_version = "WebApp/1.0"

    def _send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_HEAD(self):
        if self.path in ("/", "/healthz", "/readyz"):
            self.send_response(200)
            self.end_headers()
        else:
            self.send_error(404)

    def do_GET(self):
        global REQUESTS_TOTAL
        REQUESTS_TOTAL += 1

        if self.path == "/":
            payload = {
                "message": "Hello from webapp",
                "host": socket.gethostname(),
                "time": datetime.utcnow().isoformat() + "Z",
                "path": self.path,
            }
            self._send_json(200, payload)

        elif self.path == "/healthz":
            self._send_json(200, {"status": "ok"})

        elif self.path == "/readyz":
            self._send_json(200, {"ready": True})

        elif self.path == "/version":
            self._send_json(200, {"version": "1.0.0"})

        elif self.path == "/info":
            payload = {
                "host": socket.gethostname(),
                "service": "webapp",
                "time": datetime.utcnow().isoformat() + "Z",
            }
            self._send_json(200, payload)

        elif self.path == "/metrics":
            uptime = (datetime.utcnow() - START_TIME).total_seconds()
            payload = {
                "requests_total": REQUESTS_TOTAL,
                "uptime_seconds": int(uptime),
                "host": socket.gethostname(),
            }
            self._send_json(200, payload)

        else:
            self.send_error(404, "Not Found")

    # Quieter access log
    def log_message(self, fmt, *args):
        sys.stdout.write(
            "%s - - [%s] %s\n"
            % (
                self.address_string(),
                datetime.utcnow().isoformat() + "Z",
                fmt % args,
            )
        )


class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    parser = argparse.ArgumentParser(description="Simple HTTP webapp")
    parser.add_argument("--host", default=os.getenv("HOST", "0.0.0.0"))
    parser.add_argument("--port", type=int, default=int(os.getenv("PORT", "8080")))
    args = parser.parse_args()

    with ThreadedTCPServer((args.host, args.port), Handler) as httpd:
        stop_event = threading.Event()

        def handle_signal(signum, frame):
            sys.stdout.write("Received signal %s, shutting down...\n" % signum)
            stop_event.set()
            threading.Thread(target=httpd.shutdown, daemon=True).start()

        signal.signal(signal.SIGTERM, handle_signal)
        signal.signal(signal.SIGINT, handle_signal)

        sys.stdout.write(f"Starting webapp on {args.host}:{args.port}\n")
        sys.stdout.flush()
        try:
            httpd.serve_forever()
        finally:
            sys.stdout.write("Server stopped.\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
