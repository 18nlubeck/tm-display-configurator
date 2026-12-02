"""
Tournament Manager Display Configurator Tool - point-and-click app.

Starts a small web page on THIS computer only (127.0.0.1) and opens it in your
browser. Add displays (from the sheet's CSV, by searching the network, or by IP),
edit them, check what is on each one, and push the settings.

    python app.py              # normal: opens your browser
    python app.py --no-browser # just print the address
    python app.py --port 9000  # pick another port

On Windows most people use the TMDisplayConfigurator.exe built from this file.
"""
import argparse
import json
import sys
import threading
import traceback
import webbrowser
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import core
from ui_page import PAGE

ALLOWED_HOSTS = {"127.0.0.1", "localhost"}
MAX_BODY = 2_000_000          # bytes; a 50-row CSV is a few KB
MAX_ROWS = 200


def _as_rows(value):
    """Rows arrive as JSON objects; make every value a plain string."""
    if not isinstance(value, list):
        raise ValueError("expected a list of rows")
    return [{str(k): ("" if v is None else str(v)) for k, v in row.items()}
            for row in value[:MAX_ROWS] if isinstance(row, dict)]


# ---------------------------------------------------------------- API actions
def api_info(data, server):
    return {"version": core.__version__, "prefixes": core.local_prefixes()}


def api_parse(data, server):
    try:
        parsed = core.parse_csv_text(str(data.get("text", "")))
    except ValueError as e:
        return {"error": str(e)}
    if not parsed:
        return {"error": "No display rows found in this file. In the sheet, check that rows are "
                         "Enabled = Yes and Check = OK, and that you saved the Export tab."}
    rows = [{c: (row.get(c) or "").strip() if c != "Password" else (row.get(c) or "")
             for c in core.REQUIRED_COLUMNS} for _, row in parsed]
    return {"rows": rows[:MAX_ROWS]}


def api_validate(data, server):
    try:
        rows = _as_rows(data.get("rows", []))
    except ValueError as e:
        return {"error": str(e)}
    return {"results": [{"problem": r["problem"], "payload": r["payload"], "target": r["target"]}
                        for r in core.validate_rows(rows)]}


def _read_one(target):
    ip = str(target.get("ip", "")).strip()
    try:
        hdmi = int(target.get("hdmi", 1))
        core.check_ip(ip)
        if hdmi not in (1, 2):
            raise ValueError(f"HDMI must be 1 or 2 (got '{hdmi}')")
        cfg = core.read_config(ip, hdmi - 1)
        return {"ip": ip, "hdmi": hdmi, "ok": True, "config": cfg,
                "row": core.config_to_row(ip, hdmi - 1, cfg)}
    except (ValueError, TypeError, RuntimeError) as e:
        return {"ip": ip, "hdmi": target.get("hdmi"), "ok": False, "error": str(e)}


def api_read(data, server):
    targets = [t for t in data.get("targets", []) if isinstance(t, dict)][:MAX_ROWS]
    with ThreadPoolExecutor(max_workers=8) as pool:
        return {"results": list(pool.map(_read_one, targets))}


def api_scan(data, server):
    try:
        found = core.scan_network(str(data.get("prefix", "")), int(data.get("start", 1)),
                                  int(data.get("end", 254)), port=int(data.get("port", 80)))
    except (ValueError, TypeError) as e:
        return {"error": str(e)}
    return {"found": found}


def api_push(data, server):
    try:
        row = _as_rows([data.get("row")])[0]
    except (ValueError, IndexError):
        return {"ok": False, "error": "Nothing to push."}
    if not row.get("Password"):
        row["Password"] = str(data.get("password") or "")
    if not row["Password"] and not data.get("no_password"):
        return {"ok": False, "error": "A Tournament Manager password is required for this server."}
    try:
        ip = core.clean(row, "IP")
        core.check_ip(ip)
        idx = core.hdmi_index(row)
        payload = core.build_payload(row)
        return {"ok": True, "config": core.push(ip, idx, payload)}
    except (ValueError, RuntimeError) as e:
        return {"ok": False, "error": str(e)}


def api_quit(data, server):
    threading.Timer(0.3, server.shutdown).start()
    return {"ok": True}


ROUTES = {"/api/info": api_info, "/api/parse": api_parse, "/api/validate": api_validate,
          "/api/read": api_read, "/api/scan": api_scan, "/api/push": api_push, "/api/quit": api_quit}


# ------------------------------------------------------------------- HTTP
class Handler(BaseHTTPRequestHandler):
    server_version = "TMDisplayConfigurator"

    def log_message(self, *args):
        pass

    def _host_ok(self):
        # Blocks DNS-rebinding style tricks: only answer requests addressed to localhost.
        return (self.headers.get("Host") or "").rsplit(":", 1)[0] in ALLOWED_HOSTS

    def _send(self, code, body, ctype):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _json(self, code, obj):
        self._send(code, json.dumps(obj), "application/json; charset=utf-8")

    def do_GET(self):
        if not self._host_ok():
            return self._json(403, {"error": "forbidden"})
        if self.path in ("/", "/index.html"):
            return self._send(200, PAGE.replace("__VERSION__", core.__version__), "text/html; charset=utf-8")
        self._json(404, {"error": "not found"})

    def do_POST(self):
        # Only our own page can call the API: right Host and a custom header
        # (browsers will not send that header cross-site without our permission).
        if not self._host_ok() or self.headers.get("X-TM") != "1":
            return self._json(403, {"error": "forbidden"})
        route = ROUTES.get(self.path)
        if route is None:
            return self._json(404, {"error": "not found"})
        try:
            length = int(self.headers.get("Content-Length") or 0)
            if length > MAX_BODY:
                return self._json(413, {"error": "file too large"})
            data = json.loads(self.rfile.read(length) or b"{}")
            if not isinstance(data, dict):
                raise ValueError("expected an object")
        except ValueError:
            return self._json(400, {"error": "bad request"})
        try:
            self._json(200, route(data, self.server))
        except Exception as e:                       # never let one bad request kill the app
            traceback.print_exc()
            self._json(500, {"error": f"internal error: {e}"})


def make_server(port=8765):
    last = None
    for p in range(port, port + 20):
        try:
            return ThreadingHTTPServer(("127.0.0.1", p), Handler)
        except OSError as e:
            last = e
    raise last


def main(argv=None):
    ap = argparse.ArgumentParser(description="Tournament Manager Display Configurator Tool")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args(argv)

    srv = make_server(args.port)
    url = f"http://127.0.0.1:{srv.server_address[1]}/"
    print(f"Tournament Manager Display Configurator Tool v{core.__version__}")
    print(f"Running at {url}")
    print("Leave this window open while you use the app. Close it (or click Quit in the page) to stop.")
    if not args.no_browser:
        threading.Timer(0.8, webbrowser.open, args=(url,)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        input("\nThe app hit a problem (details above). Press Enter to close...")
        sys.exit(1)
