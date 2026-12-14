"""
Tournament Manager Display Configurator Tool - point-and-click app.

Starts a small web page on THIS computer only (127.0.0.1) and opens it in its own
window. Add displays (from the sheet's CSV, by searching the network, or by IP),
edit them, check what is on each one, and push the settings.

    python app.py                  # opens its own window; closing the window quits the app
    python app.py --tab            # use a normal browser tab instead of an app window
    python app.py --no-open        # don't open anything, just print the address
    python app.py --keep-running   # don't quit when the window closes (stop with Ctrl+C)
    python app.py --port 9000      # pick another port

On Windows most people use the TMDisplayConfigurator.exe built from this file.
"""
import argparse
import json
import logging
import os
import select
import shutil
import subprocess
import sys
import threading
import time
import webbrowser
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import requests

import core
from ui_page import PAGE

APP_ID = "tm-display-configurator"
APP_TITLE = "Tournament Manager Display Configurator Tool"
ALLOWED_HOSTS = {"127.0.0.1", "localhost"}
MAX_BODY = 2_000_000          # bytes; a 50-row CSV is a few KB
MAX_ROWS = 200
MAX_DB = 400_000_000         # bytes; a Tournament Manager file with logos can be tens of MB
MAX_STATE = 1_000_000


# ----------------------------------------------------- logging and messages
def data_dir():
    base = os.environ.get("TMDC_DATA") or os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), ".config")
    folder = base if os.environ.get("TMDC_DATA") else os.path.join(base, "TMDisplayConfigurator")
    os.makedirs(folder, exist_ok=True)
    return folder


def log_path():
    return os.path.join(data_dir(), "app.log")


def state_path():
    return os.path.join(data_dir(), "plan.json")


def setup_logging():
    try:
        logging.basicConfig(filename=log_path(), level=logging.INFO,
                            format="%(asctime)s %(levelname)s %(message)s")
    except OSError:
        pass


def say(message):
    logging.info(message)
    print(message)                  # harmless when there is no console (windowed .exe)


def show_error(message):
    """Tell the person something went wrong, even when there is no console window."""
    logging.error(message)
    if sys.platform.startswith("win"):
        try:
            import ctypes
            ctypes.windll.user32.MessageBoxW(0, message, APP_TITLE, 0x10)
            return
        except Exception:
            pass
    print(message)


# ------------------------------------------------ quitting when the window closes
class Lifecycle:
    """Quits the app when its window is closed.

    Each open page keeps one connection to /api/events. When the window closes the browser drops that
    connection, and the app notices within a second (no script has to run inside the closing page).
    After the last connection has been gone for GRACE seconds the app exits; a refresh reconnects
    straight away, so it is not treated as closing. If no page ever connects it exits after STARTUP_WAIT."""
    GRACE = 5
    STARTUP_WAIT = 120

    def __init__(self, clock=time.time):
        self.clock = clock
        self.open = {}
        self.started = clock()
        self.had_session = False
        self.empty_since = None
        self.stopping = False
        self.lock = threading.Lock()

    def connect(self, sid):
        with self.lock:
            self.open[sid] = self.open.get(sid, 0) + 1
            self.had_session = True
            self.empty_since = None

    def disconnect(self, sid):
        with self.lock:
            self.open[sid] = self.open.get(sid, 1) - 1
            if self.open[sid] <= 0:
                self.open.pop(sid, None)

    def should_exit(self):
        with self.lock:
            now = self.clock()
            if self.open:
                self.empty_since = None
                return False
            if not self.had_session:
                return now - self.started > self.STARTUP_WAIT
            if self.empty_since is None:
                self.empty_since = now
            return now - self.empty_since >= self.GRACE


# ------------------------------------------------- opening the window / one copy only
def find_app_browser():
    """An installed Chrome/Edge, which can show the page as a plain app window (no tabs or address bar)."""
    candidates = []
    if sys.platform.startswith("win"):
        for key in ("ProgramFiles(x86)", "ProgramFiles", "LocalAppData"):
            root = os.environ.get(key)
            if root:
                candidates += [os.path.join(root, "Microsoft", "Edge", "Application", "msedge.exe"),
                               os.path.join(root, "Google", "Chrome", "Application", "chrome.exe")]
    elif sys.platform == "darwin":
        candidates = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                      "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
    else:
        candidates = [shutil.which(n) for n in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge")]
    return next((c for c in candidates if c and os.path.exists(c)), None)


def open_window(url, as_tab=False):
    exe = None if as_tab else find_app_browser()
    if exe:
        try:
            subprocess.Popen([exe, f"--app={url}", "--window-size=1400,900"],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
        except OSError:
            logging.exception("could not start %s", exe)
    return webbrowser.open(url)


def _local():
    s = requests.Session()
    s.trust_env = False             # never send localhost traffic through a system proxy
    return s


def _ping(port):
    with _local() as s:
        try:
            info = s.get(f"http://127.0.0.1:{port}/api/ping", timeout=0.6).json()
            if info.get("app") == APP_ID:
                return port, info.get("version")
        except (requests.exceptions.RequestException, ValueError, AttributeError):
            pass
    return None


def find_running(port):
    """(port, version) of a Configurator that is already running, else None.

    All 20 candidate ports are probed at the same time. On Windows a connection to an unused local port
    can take half a second or more to be refused, so probing them one by one would delay every start by
    many seconds."""
    ports = range(port, port + 20)
    with ThreadPoolExecutor(max_workers=len(ports)) as pool:
        for hit in pool.map(_ping, ports):                 # results come back in port order
            if hit:
                return hit
    return None


def stop_running(port):
    """Ask a running Configurator to quit, and wait (briefly) until it has."""
    base = f"http://127.0.0.1:{port}"
    with _local() as s:
        try:
            s.post(base + "/api/quit", json={}, headers={"X-TM": "1"}, timeout=2)
        except requests.exceptions.RequestException:
            pass
        for _ in range(40):
            time.sleep(0.1)
            try:
                s.get(base + "/api/ping", timeout=0.3)
            except requests.exceptions.RequestException:
                return True
    return False


# ---------------------------------------------------------------- API actions
def _as_rows(value):
    """Rows arrive as JSON objects; make every value a plain string."""
    if not isinstance(value, list):
        raise ValueError("expected a list of rows")
    return [{str(k): ("" if v is None else str(v)) for k, v in row.items()}
            for row in value[:MAX_ROWS] if isinstance(row, dict)]


def api_info(data, server):
    return {"version": core.__version__, "prefixes": core.local_prefixes()}


def api_parse(data, server):
    try:
        parsed = core.parse_csv_text(str(data.get("text", "")), keep_planned=True)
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
    return {"results": [{"problem": r["problem"], "payload": r["payload"], "target": r["target"], "missing": r["missing"]}
                        for r in core.validate_rows(rows, plan=bool(data.get("plan")))]}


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
    if data.get("macs"):
        core.add_macs(found)
    return {"found": found}


def api_state_load(data, server):
    """The table from last time (never contains passwords)."""
    try:
        with open(state_path(), encoding="utf-8") as f:
            return {"state": json.load(f)}
    except (OSError, ValueError):
        return {"state": None}


def api_state_save(data, server):
    state = data.get("state")
    if not isinstance(state, dict):
        return {"ok": False, "error": "nothing to save"}
    text = json.dumps(state)
    if len(text) > MAX_STATE:
        return {"ok": False, "error": "the table is too large to save"}
    tmp = state_path() + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(text)
        os.replace(tmp, state_path())                  # never leaves a half-written file behind
    except OSError as e:
        return {"ok": False, "error": f"could not save: {e}"}
    return {"ok": True}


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
        config = core.push(ip, idx, payload)
        return {"ok": True, "config": config, "note": core.pw_note(payload, config)}
    except (ValueError, RuntimeError) as e:
        return {"ok": False, "error": str(e)}


def api_quit(data, server):
    server.lifecycle.stopping = True
    threading.Timer(0.3, server.shutdown).start()
    return {"ok": True}


ROUTES = {"/api/info": api_info, "/api/parse": api_parse, "/api/validate": api_validate,
          "/api/read": api_read, "/api/scan": api_scan, "/api/push": api_push, "/api/quit": api_quit,
          "/api/state_load": api_state_load, "/api/state_save": api_state_save}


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

    def _events(self):
        """Stays open for as long as the page is open. When the window closes, this connection drops."""
        sid = (parse_qs(urlparse(self.path).query).get("sid") or ["?"])[0][:64]
        lifecycle = self.server.lifecycle
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        lifecycle.connect(sid)
        try:
            while not lifecycle.stopping:
                self.wfile.write(b": open\n\n")
                self.wfile.flush()
                if select.select([self.connection], [], [], 1.0)[0] and not self.connection.recv(1024):
                    break                                  # the browser closed its end: the window is gone
        except OSError:                                    # connection reset: the window was closed
            pass
        finally:
            lifecycle.disconnect(sid)

    def do_GET(self):
        if not self._host_ok():
            return self._json(403, {"error": "forbidden"})
        if self.path.startswith("/api/events"):
            return self._events()
        if self.path == "/api/ping":                       # lets a second launch recognise this app
            return self._json(200, {"app": APP_ID, "version": self.server.version})
        if self.path in ("/", "/index.html"):
            return self._send(200, PAGE.replace("__VERSION__", core.__version__), "text/html; charset=utf-8")
        self._json(404, {"error": "not found"})

    def _tmdb(self):
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            length = 0
        if length <= 0 or length > MAX_DB:
            return self._json(413, {"error": "That file is empty or too large to be a Tournament Manager file."})
        try:
            data = self.rfile.read(length)
            self._json(200, {"layout": core.read_tm_db_bytes(data)})
        except ValueError as e:
            self._json(200, {"error": str(e)})
        except Exception as e:
            logging.exception("error reading Tournament Manager file")
            self._json(500, {"error": f"internal error: {e}"})

    def do_POST(self):
        # Only our own page can call the API: right Host and a custom header
        # (browsers will not send that header cross-site without our permission).
        if not self._host_ok() or self.headers.get("X-TM") != "1":
            return self._json(403, {"error": "forbidden"})
        if self.path == "/api/tmdb":                      # a Tournament Manager file, sent as raw bytes
            return self._tmdb()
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
            logging.exception("error handling %s", self.path)
            self._json(500, {"error": f"internal error: {e}"})


class Server(ThreadingHTTPServer):
    # On Windows, SO_REUSEADDR lets a second program share a busy port (the browser may then reach the
    # OLD copy). Turn it off there so a busy port is reported and the next one is used instead.
    allow_reuse_address = os.name != "nt"
    daemon_threads = True


def make_server(port=8765, patience=0.0):
    """Bind to the first free port from `port`. `patience` = seconds to keep retrying `port` itself."""
    srv, last = None, None
    deadline = time.time() + patience
    while srv is None:
        try:
            srv = Server(("127.0.0.1", port), Handler)
        except OSError as e:
            last = e
            if time.time() >= deadline:
                break
            time.sleep(0.1)
    for p in range(port + 1, port + 20):
        if srv is not None:
            break
        try:
            srv = Server(("127.0.0.1", p), Handler)
        except OSError as e:
            last = e
    if srv is None:
        raise last
    srv.lifecycle = Lifecycle()
    srv.version = core.__version__
    return srv


def main(argv=None):
    ap = argparse.ArgumentParser(description=APP_TITLE)
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-open", action="store_true", help="don't open a window")
    ap.add_argument("--tab", action="store_true", help="use a normal browser tab instead of an app window")
    ap.add_argument("--keep-running", action="store_true", help="don't quit when the window is closed")
    args = ap.parse_args(argv)
    setup_logging()

    replacing = False
    running = find_running(args.port)
    if running:
        port, version = running
        url = f"http://127.0.0.1:{port}/"
        if version == core.__version__:
            say(f"{APP_TITLE} is already running at {url}")
            if not args.no_open and not open_window(url, args.tab):
                show_error(f"The app is running. Open this address in your browser:\n{url}")
            return
        say(f"Replacing the older copy (v{version}) with v{core.__version__}")
        replacing = stop_running(port)

    srv = make_server(args.port, patience=3.0 if replacing else 0.0)
    url = f"http://127.0.0.1:{srv.server_address[1]}/"
    say(f"{APP_TITLE} v{core.__version__}")
    say(f"Running at {url}")
    say("Press Ctrl+C to stop." if args.keep_running else "Closing the window quits the app.")
    if not args.no_open:
        def _open():
            if not open_window(url, args.tab):
                show_error(f"The app is running, but no browser could be opened.\nOpen this address yourself:\n{url}")
        threading.Timer(0.6, _open).start()
    if not args.keep_running:
        def _watch():
            while True:
                time.sleep(1)
                if srv.lifecycle.should_exit():
                    say("Window closed - quitting.")
                    srv.lifecycle.stopping = True
                    srv.shutdown()
                    return
        threading.Thread(target=_watch, daemon=True).start()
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
        logging.exception("fatal error")
        show_error(f"The app hit a problem and has to close.\n\nDetails were saved to:\n{log_path()}")
        sys.exit(1)
