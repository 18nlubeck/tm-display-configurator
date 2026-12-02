"""A fake remote-display Pi for testing without hardware.

    python tests/fake_pi.py                 # one HDMI output on 127.0.0.1:8099
    python tests/fake_pi.py --outputs 2     # pretend HDMI 2 is plugged in

Then use 127.0.0.1:8099 as the IP in your CSV (or on the Read tab).
It behaves like the real display: POST merges the fields you send, GET returns
everything, and an unplugged output answers 404 "Not Found".
"""
import argparse
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DEFAULT = {"displayname": "Display", "displaytype": 1, "displaynum": 0, "outputname": "HDMI1",
           "server": "10.0.0.20", "pw": "", "fieldsetid": 1, "fieldid": 1, "pitdisplayid": 1,
           "preview": False, "framerate": 30, "overlay": False, "keycolor": "#00ff00",
           "kiosk": True, "sounds": True, "checkversion": False, "nobackup": True,
           "onlyoverlay": False, "onlyfullscreen": False, "forceoverlay": False}
NUMERIC = ("displaytype", "fieldsetid", "fieldid", "pitdisplayid")


class FakePi:
    def __init__(self, port=0, outputs=1, host="127.0.0.1"):
        self.configs = [dict(DEFAULT, displaynum=i, outputname=f"HDMI{i + 1}") for i in range(outputs)]
        self.posts = []
        configs, posts = self.configs, self.posts

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def _idx(self):
                try:
                    i = int(self.path.rstrip("/").rsplit("/", 1)[1])
                    return i if 0 <= i < len(configs) else None
                except (ValueError, IndexError):
                    return None

            def _send(self, code, body):
                self.send_response(code)
                self.end_headers()
                self.wfile.write(body.encode())

            def do_GET(self):
                i = self._idx()
                if i is None:
                    self._send(404, "Not Found")
                else:
                    self._send(200, json.dumps(configs[i]))

            def do_POST(self):
                i = self._idx()
                if i is None:
                    return self._send(404, "Not Found")
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                posts.append((i, body))
                for k, v in body.items():
                    if k in NUMERIC:
                        v = int(v)
                    elif k == "overlay":
                        v = (v == "true")
                    configs[i][k] = v
                self._send(200, "{}")

        self.server = ThreadingHTTPServer((host, port), Handler)
        self.port = self.server.server_address[1]
        self.address = f"{host}:{self.port}"

    def start(self):
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        return self

    def stop(self):
        self.server.shutdown()
        self.server.server_close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8099)
    ap.add_argument("--outputs", type=int, default=1, choices=(1, 2))
    a = ap.parse_args()
    pi = FakePi(a.port, a.outputs)
    print(f"Fake Pi with {a.outputs} output(s) listening on {pi.address}  (Ctrl+C to stop)")
    try:
        pi.server.serve_forever()
    except KeyboardInterrupt:
        pass
