"""Run from the repo folder:  python -m unittest discover tests -v"""
import json
import os
import sys
import threading
import unittest

import requests

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import app      # noqa: E402
import core     # noqa: E402
from fake_pi import FakePi  # noqa: E402

HEADER = "IP,HDMI,Name,Type,FieldSet,Field,PitID,Server,Password,Overlay,KeyColor\n"


def row(**kw):
    base = {"IP": "10.0.0.5", "HDMI": "1", "Name": "D", "Type": "Pit", "FieldSet": "", "Field": "",
            "PitID": "6", "Server": "10.0.0.20", "Password": "", "Overlay": "false", "KeyColor": ""}
    base.update(kw)
    return base


class PayloadTests(unittest.TestCase):
    def test_pit_sends_only_pit_id(self):
        p = core.build_payload(row())
        self.assertEqual(p["pitdisplayid"], "6")
        self.assertNotIn("fieldsetid", p)
        self.assertNotIn("fieldid", p)
        self.assertNotIn("keycolor", p)

    def test_field_needs_set_and_field(self):
        with self.assertRaises(ValueError):
            core.build_payload(row(Type="Field", FieldSet="3"))
        p = core.build_payload(row(Type="Field", FieldSet="3", Field="5"))
        self.assertEqual((p["fieldsetid"], p["fieldid"]), ("3", "5"))
        self.assertNotIn("pitdisplayid", p)

    def test_audience_and_overlay(self):
        p = core.build_payload(row(Type="Audience", FieldSet="1", Overlay="true", KeyColor="#ff00ff"))
        self.assertEqual(p["displaytype"], "1")
        self.assertEqual((p["overlay"], p["keycolor"]), ("true", "#ff00ff"))

    def test_bad_type(self):
        with self.assertRaises(ValueError):
            core.build_payload(row(Type="Banana"))

    def test_ip_validation(self):
        core.check_ip("10.0.0.1")
        core.check_ip("127.0.0.1:8099")
        for bad in ("10.0.0", "300.1.1.1", "abc", "10.0.0.1:"):
            with self.assertRaises(ValueError):
                core.check_ip(bad)


class JobTests(unittest.TestCase):
    def test_duplicates_and_problems(self):
        text = (HEADER + "10.0.0.5,1,A,Pit,,,6,s,,false,\n"
                         "10.0.0.5,1,B,Pit,,,2,s,,false,\n"      # same output twice
                         "10.0.0.5,2,C,Pit,,,3,s,,false,\n"      # other output is fine
                         "nope,1,D,Pit,,,1,s,,false,\n"
                         ",,,,,,,,,,\n")                          # blank row ignored
        jobs, problems = core.prepare_jobs(core.parse_csv_text(text))
        self.assertEqual([j["name"] for j in jobs], ["A", "C"])
        self.assertEqual(len(problems), 2)
        self.assertIn("overwrite", problems[0]["message"])

    def test_missing_columns(self):
        with self.assertRaises(ValueError):
            core.parse_csv_text("IP,Name\n1.1.1.1,a\n")

    def test_bom_is_ignored(self):
        self.assertEqual(len(core.parse_csv_text("\ufeff" + HEADER + "10.0.0.5,1,A,Pit,,,6,s,,false,\n")), 1)


class PiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pi = FakePi(outputs=1).start()

    @classmethod
    def tearDownClass(cls):
        cls.pi.stop()

    def test_push_merges_and_verifies(self):
        payload = core.build_payload(row(Type="Field", FieldSet="3", Field="5", Name="Merge"))
        now = core.push(self.pi.address, 0, payload)
        self.assertEqual(now["displayname"], "Merge")
        self.assertEqual(now["framerate"], 30)           # untouched setting survives
        self.assertEqual(core.mismatches(payload, now), [])

    def test_password_that_does_not_read_back_is_a_note_not_a_failure(self):
        payload = core.build_payload(row(Name="Masked", Password="s3cret99"))
        self.pi.configs[0]["pw"] = "********"
        # the fake Pi stores what is posted, so make GET lie afterwards
        real_get = core.requests.get
        class Lying:
            def __init__(self, r): self.r = r
            def json(self):
                d = self.r.json(); d["pw"] = "********"; return d
        core.requests.get = lambda *a, **k: Lying(real_get(*a, **k))
        try:
            now = core.push(self.pi.address, 0, payload)          # must not raise
        finally:
            core.requests.get = real_get
        self.assertEqual(now["displayname"], "Masked")
        note = core.pw_note(payload, now)
        self.assertIn("hides the password", note)
        self.assertNotIn("s3cret99", note)
        self.assertIsNone(core.pw_note(payload, {"pw": "S3CRET99"}))     # same password: no note
        self.assertIn("number", core.pw_note({"pw": "00123456"}, {"pw": 123456}))
        self.assertIn("does not report", core.pw_note({"pw": "abc"}, {"pw": ""}))
        self.assertIn("characters", core.pw_note({"pw": "abcdef"}, {"pw": "abc"}))

    def test_read_and_row_export(self):
        core.push(self.pi.address, 0, core.build_payload(row(Name="Pit One", PitID="4")))
        cfg = core.read_config(self.pi.address, 0)
        r = core.config_to_row(self.pi.address, 0, cfg)
        self.assertEqual((r["Name"], r["Type"], r["PitID"], r["FieldSet"]), ("Pit One", "Pit", 4, ""))

    def test_missing_output_and_offline(self):
        with self.assertRaises(RuntimeError) as c:
            core.read_config(self.pi.address, 1)
        self.assertIn("not found", str(c.exception))
        with self.assertRaises(RuntimeError) as c:
            core.read_config("127.0.0.1:1", 0)
        self.assertIn("could not connect", str(c.exception))


class ValidateTests(unittest.TestCase):
    def test_validate_rows_order_and_duplicates(self):
        res = core.validate_rows([row(Name="A"), row(Name="B"), row(HDMI="2", Name="C"), row(IP="")])
        self.assertEqual([bool(r["problem"]) for r in res], [False, True, False, True])
        self.assertIn("row 1", res[1]["problem"])
        self.assertEqual(res[3]["problem"], "IP address is required")
        self.assertEqual(res[0]["target"], "Pit Display 6")

    def test_scan_rejects_bad_input(self):
        for args in (("abc",), ("8.8.8.",), ("10.0.0.", 5, 1), ("10.0.0.", 0, 10)):
            with self.assertRaises(ValueError):
                core.scan_network(*args)


class ScanTests(unittest.TestCase):
    def test_scan_finds_fake_pi_with_both_outputs(self):
        pi = FakePi(outputs=2).start()
        try:
            found = core.scan_network("127.0.0.", 1, 1, port=pi.port)
        finally:
            pi.stop()
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["ip"], f"127.0.0.1:{pi.port}")
        self.assertEqual([o["hdmi"] for o in found[0]["outputs"]], [1, 2])

    def test_scan_ignores_non_displays(self):
        import http.server
        class NotADisplay(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_GET(self):
                self.send_response(200); self.end_headers(); self.wfile.write(b'{"hello": 1}')
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), NotADisplay)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            self.assertEqual(core.scan_network("127.0.0.", 1, 1, port=srv.server_address[1]), [])
        finally:
            srv.shutdown(); srv.server_close()


class AppTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pi = FakePi(outputs=1).start()
        cls.srv = app.make_server(0)
        cls.base = f"http://127.0.0.1:{cls.srv.server_address[1]}"
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()
        cls.pi.stop()

    def post(self, path, body, headers=None):
        h = {"X-TM": "1"} if headers is None else headers
        return requests.post(self.base + path, json=body, headers=h, timeout=15)

    def test_page_served_and_named(self):
        r = requests.get(self.base + "/", timeout=5)
        self.assertEqual(r.status_code, 200)
        self.assertIn("Tournament Manager Display Configurator Tool", r.text)
        self.assertIn(core.__version__, r.text)
        self.assertNotIn("VEX", r.text)
        self.assertIn("/api/events", r.text)

    def test_security_checks(self):
        self.assertEqual(self.post("/api/parse", {"text": ""}, headers={}).status_code, 403)
        r = requests.post(self.base + "/api/parse", json={}, headers={"X-TM": "1", "Host": "evil.example"}, timeout=5)
        self.assertEqual(r.status_code, 403)
        r = requests.get(self.base + "/", headers={"Host": "evil.example"}, timeout=5)
        self.assertEqual(r.status_code, 403)

    def test_parse_validate(self):
        text = HEADER + "10.0.0.5,1,A,Pit,,,6,10.0.0.20,secret,false,\n10.0.0.5,1,B,Pit,,,2,10.0.0.20,,false,\n"
        rows = self.post("/api/parse", {"text": text}).json()["rows"]
        self.assertEqual(rows[0]["Password"], "secret")
        res = self.post("/api/validate", {"rows": rows}).json()["results"]
        self.assertIsNone(res[0]["problem"])
        self.assertIn("overwrite", res[1]["problem"])

    def test_parse_errors(self):
        self.assertIn("missing columns", self.post("/api/parse", {"text": "IP,Name\n1,2\n"}).json()["error"])
        self.assertIn("No display rows", self.post("/api/parse", {"text": HEADER}).json()["error"])

    def test_password_is_required_unless_declared_empty(self):
        r = row(IP=self.pi.address, Name="PW", PitID="3")
        out = self.post("/api/push", {"row": r}).json()
        self.assertFalse(out["ok"])
        self.assertIn("password is required", out["error"])
        self.assertNotIn("PW", [p[1]["displayname"] for p in self.pi.posts])   # nothing was sent to the Pi
        out = self.post("/api/push", {"row": r, "password": "tm-pass"}).json()
        self.assertTrue(out["ok"])
        self.assertEqual(out["config"]["pw"], "tm-pass")
        out = self.post("/api/push", {"row": row(IP=self.pi.address, Name="NoPW", PitID="4"), "no_password": True}).json()
        self.assertTrue(out["ok"])
        self.assertEqual(out["config"]["pw"], "")

    def test_csv_password_is_used_without_prompt(self):
        out = self.post("/api/push", {"row": row(IP=self.pi.address, Name="FromCsv", Password="csvpw")}).json()
        self.assertTrue(out["ok"])
        self.assertEqual(out["config"]["pw"], "csvpw")

    def test_read_scan_and_edit_then_push(self):
        a = self.pi.address
        read = self.post("/api/read", {"targets": [{"ip": a, "hdmi": 1}, {"ip": a, "hdmi": 2}, {"ip": "bogus", "hdmi": 1}]}).json()["results"]
        self.assertTrue(read[0]["ok"])
        self.assertFalse(read[1]["ok"])      # HDMI 2 not plugged in on the fake Pi
        self.assertFalse(read[2]["ok"])
        scan = self.post("/api/scan", {"prefix": "127.0.0.", "start": 1, "end": 1, "port": self.pi.port}).json()
        self.assertEqual(scan["found"][0]["outputs"][0]["row"]["IP"], a)
        # import what was found, edit it (as the user would in the table), push it back
        imported = scan["found"][0]["outputs"][0]["row"]
        imported.update({"Name": "Edited", "Type": "Field", "FieldSet": "2", "Field": "4"})
        out = self.post("/api/push", {"row": imported, "no_password": True}).json()
        self.assertTrue(out["ok"])
        self.assertEqual((out["config"]["displayname"], out["config"]["fieldsetid"], out["config"]["fieldid"]),
                         ("Edited", 2, 4))
        bad = self.post("/api/push", {"row": dict(imported, HDMI="2"), "no_password": True}).json()
        self.assertFalse(bad["ok"])
        self.assertIn("not found", bad["error"])

    def test_scan_errors(self):
        self.assertIn("private networks", self.post("/api/scan", {"prefix": "8.8.8."}).json()["error"])

    def test_info(self):
        self.assertEqual(self.post("/api/info", {}).json()["version"], core.__version__)


class LifecycleTests(unittest.TestCase):
    def setUp(self):
        self.now = [1000.0]
        self.lc = app.Lifecycle(clock=lambda: self.now[0])

    def tick(self, seconds):
        self.now[0] += seconds

    def test_never_opened_quits_after_startup_wait(self):
        self.tick(app.Lifecycle.STARTUP_WAIT - 1)
        self.assertFalse(self.lc.should_exit())
        self.tick(2)
        self.assertTrue(self.lc.should_exit())

    def test_close_quits_after_grace_but_refresh_does_not(self):
        self.lc.connect("a")
        self.assertFalse(self.lc.should_exit())
        self.lc.disconnect("a")
        self.assertFalse(self.lc.should_exit())          # starts the grace period
        self.tick(2)
        self.lc.connect("a2")                            # a refreshed page reconnects
        self.tick(10)
        self.assertFalse(self.lc.should_exit())
        self.lc.disconnect("a2")
        self.assertFalse(self.lc.should_exit())
        self.tick(app.Lifecycle.GRACE + 1)
        self.assertTrue(self.lc.should_exit())

    def test_second_window_keeps_app_alive(self):
        self.lc.connect("a"); self.lc.connect("b")
        self.lc.disconnect("a")
        self.tick(600)
        self.assertFalse(self.lc.should_exit())
        self.lc.disconnect("b")
        self.lc.should_exit()
        self.tick(app.Lifecycle.GRACE)
        self.assertTrue(self.lc.should_exit())


class StartupTests(unittest.TestCase):
    def run_main(self, port, *extra):
        t = threading.Thread(target=app.main, args=(["--no-open", "--port", str(port), *extra],), daemon=True)
        t.start()
        return t

    def wait_up(self, port, version=None, timeout=5):
        import time
        end = time.time() + timeout
        while time.time() < end:
            running = app.find_running(port)
            if running and (version is None or running[1] == version):
                return running
            time.sleep(0.1)
        return None

    def open_window(self, port, sid):
        """What a browser window does: keep one connection open. Closing it = closing the window."""
        import socket
        sock = socket.create_connection(("127.0.0.1", port), timeout=10)
        sock.sendall(f"GET /api/events?sid={sid} HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\n\r\n".encode())
        buf = b""
        while b": open" not in buf:                       # the app has registered this window
            buf += sock.recv(1024)
        return sock

    def post(self, port, path, body=None):
        return requests.post(f"http://127.0.0.1:{port}{path}", json=body or {}, headers={"X-TM": "1"}, timeout=5)

    def test_finding_a_running_copy_is_fast_even_when_closed_ports_are_slow(self):
        """Windows can take ~0.6 s to refuse a connection to an unused port; the 20 probes must overlap."""
        import time

        class SlowSession:
            trust_env = False
            def __enter__(self): return self
            def __exit__(self, *args): pass
            def get(self, url, timeout=None):
                time.sleep(0.6)
                raise requests.exceptions.ConnectTimeout("simulated slow refusal")

        real, app._local = app._local, SlowSession
        try:
            start = time.time()
            self.assertIsNone(app.find_running(9300))
            self.assertLess(time.time() - start, 3.0)
        finally:
            app._local = real

    def test_busy_port_moves_to_next_instead_of_sharing(self):
        a = app.make_server(9330)
        try:
            b = app.make_server(9330)
            try:
                self.assertEqual(b.server_address[1], 9331)
            finally:
                b.server_close()
        finally:
            a.server_close()

    def test_closing_the_window_quits_the_app(self):
        t = self.run_main(9340)
        self.assertTrue(self.wait_up(9340))
        window = self.open_window(9340, "w1")
        window.close()                                    # the window is closed
        t.join(timeout=20)
        self.assertFalse(t.is_alive(), "app should quit after its window closes")
        self.assertIsNone(app.find_running(9340))

    def test_refresh_does_not_quit(self):
        import time
        t = self.run_main(9345)
        self.assertTrue(self.wait_up(9345))
        self.open_window(9345, "w1").close()              # page unloads...
        time.sleep(1.5)
        keep = self.open_window(9345, "w2")               # ...and the reloaded page connects
        time.sleep(app.Lifecycle.GRACE + 2)
        self.assertTrue(t.is_alive())
        self.assertIsNotNone(app.find_running(9345))
        keep.close()
        t.join(timeout=20)
        self.assertFalse(t.is_alive())

    def test_second_launch_reuses_same_version(self):
        t = self.run_main(9350)
        self.assertTrue(self.wait_up(9350))
        keep = self.open_window(9350, "w1")
        second = self.run_main(9350)
        second.join(timeout=5)
        self.assertFalse(second.is_alive(), "a second launch should hand over and exit")
        self.assertTrue(t.is_alive())
        self.post(9350, "/api/quit")
        t.join(timeout=10)
        keep.close()

    def test_second_launch_replaces_older_version(self):
        real = core.__version__
        core.__version__ = "0.0.1"
        try:
            old = self.run_main(9360)
            self.assertTrue(self.wait_up(9360, "0.0.1"))
        finally:
            core.__version__ = real
        new = self.run_main(9360)
        self.assertTrue(self.wait_up(9360, real, timeout=10), "the new version should take over the same port")
        old.join(timeout=10)
        self.assertFalse(old.is_alive())
        self.post(9360, "/api/quit")
        new.join(timeout=10)
        self.assertFalse(new.is_alive())



def make_tm_db(path):
    import sqlite3
    c = sqlite3.connect(path)
    c.executescript("""
    create table divisions(id integer, name text, enabled integer, is_elim integer, match_type integer);
    create table field_sets(id integer primary key, division integer, name text, type integer);
    create table fields(id integer primary key, field_sets_id integer, name text);
    create table pit_displays(id integer primary key, division integer, name text, default_screen integer);
    create table config(id integer, value text);
    insert into config values (1, 'SECRET-NOT-TO-BE-READ');
    insert into divisions values (1, 'Default Division', 1, 0, 0);
    insert into field_sets values (1, 0, 'Match Field Set #1', 1), (2, 0, 'Skills Field Set #1', 2);
    insert into fields values (1, 1, 'Slugger'), (2, 1, 'Sugar Rush'), (3, 2, 'SC Field #1');
    insert into pit_displays values (1, 1, 'Rankings', 0);
    """)
    c.commit(); c.close()


class PlanAndDbTests(unittest.TestCase):
    def test_read_tm_db(self):
        import tempfile, os
        d = tempfile.mkdtemp(); p = os.path.join(d, "x.db"); make_tm_db(p)
        r = core.read_tm_db(p)
        self.assertEqual([s["kind"] for s in r["sets"]], ["match", "skills"])
        self.assertEqual([(f["id"], f["set"], f["name"]) for f in r["fields"]], [(1, 1, "Slugger"), (2, 1, "Sugar Rush"), (3, 2, "SC Field #1")])
        self.assertEqual(r["pits"][0]["name"], "Rankings")
        self.assertNotIn("SECRET", json.dumps(r))
        self.assertEqual(core.read_tm_db_bytes(open(p, "rb").read()), r)

    def test_not_a_tm_file(self):
        with self.assertRaises(ValueError):
            core.read_tm_db_bytes(b"this is not a database")

    def test_plan_mode_allows_missing_ip_and_server(self):
        row = {"IP": "", "HDMI": "1", "Name": "Pit 1", "Type": "Pit", "PitID": "1", "Server": ""}
        self.assertEqual(core.validate_rows([row])[0]["problem"], "IP address is required")
        r = core.validate_rows([row], plan=True)[0]
        self.assertIsNone(r["problem"])
        self.assertEqual(r["missing"], ["IP", "Server"])

    def test_plan_mode_still_checks_other_things(self):
        row = {"IP": "", "HDMI": "1", "Name": "", "Type": "Pit", "PitID": "1", "Server": ""}
        self.assertIsNotNone(core.validate_rows([row], plan=True)[0]["problem"])

    def test_csv_keeps_planned_rows_only_when_asked(self):
        text = "IP,HDMI,Name,Type,FieldSet,Field,PitID,Server,Password,Overlay,KeyColor\n,1,,Pit,,,6,10.0.0.20,,false,\n"
        self.assertEqual(len(core.parse_csv_text(text)), 0)
        self.assertEqual(len(core.parse_csv_text(text, keep_planned=True)), 1)

    def test_field_cannot_be_duplicated_but_audience_and_pit_can(self):
        f = {"IP": "", "HDMI": "1", "Name": "F", "Type": "Field", "FieldSet": "1", "Field": "2", "Server": "s"}
        a = {"IP": "", "HDMI": "1", "Name": "A", "Type": "Audience", "FieldSet": "1", "Server": "s"}
        p = {"IP": "", "HDMI": "1", "Name": "P", "Type": "Pit", "PitID": "1", "Server": "s"}
        r = core.validate_rows([f, dict(f), a, dict(a), p, dict(p)], plan=True)
        self.assertEqual([x["problem"] is None for x in r], [True, False, True, True, True, True])
        self.assertIn("only have one display", r[1]["problem"])

    def test_parse_arp(self):
        win = "  10.0.0.145   d8-3a-dd-12-34-56   dynamic\n  224.0.0.22  01-00-5e-00-00-16  static\n  255.255.255.255 ff-ff-ff-ff-ff-ff static"
        self.assertEqual(core.parse_arp(win), {"10.0.0.145": "d8:3a:dd:12:34:56"})
        self.assertEqual(core.parse_arp("10.0.0.9 dev eth0 lladdr D8:3A:DD:00:00:01 REACHABLE\n10.0.0.8 dev eth0  FAILED"),
                         {"10.0.0.9": "d8:3a:dd:00:00:01"})

    def test_shared_mac_is_not_trusted(self):
        found = [{"ip": "10.0.0.5"}, {"ip": "10.0.0.6"}, {"ip": "10.0.0.7"}]
        core.add_macs(found, {"10.0.0.5": "aa:aa:aa:aa:aa:aa", "10.0.0.6": "aa:aa:aa:aa:aa:aa", "10.0.0.7": "bb:bb:bb:bb:bb:bb"})
        self.assertEqual([f["mac"] for f in found], ["", "", "bb:bb:bb:bb:bb:bb"])


class PlanAppTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import tempfile
        os.environ["TMDC_DATA"] = tempfile.mkdtemp()
        cls.srv = app.make_server(0)
        cls.base = f"http://127.0.0.1:{cls.srv.server_address[1]}"
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown(); cls.srv.server_close()

    def test_tmdb_upload_and_bad_upload(self):
        import tempfile
        p = os.path.join(tempfile.mkdtemp(), "x.db"); make_tm_db(p)
        r = requests.post(self.base + "/api/tmdb", data=open(p, "rb").read(), headers={"X-TM": "1"}, timeout=10).json()
        self.assertEqual(len(r["layout"]["fields"]), 3)
        bad = requests.post(self.base + "/api/tmdb", data=b"junk", headers={"X-TM": "1"}, timeout=10).json()
        self.assertIn("error", bad)
        self.assertEqual(requests.post(self.base + "/api/tmdb", data=b"x", timeout=10).status_code, 403)

    def test_state_roundtrip(self):
        st = {"v": 2, "rows": [{"name": "A"}]}
        self.assertTrue(requests.post(self.base + "/api/state_save", json={"state": st}, headers={"X-TM": "1"}, timeout=5).json()["ok"])
        got = requests.post(self.base + "/api/state_load", json={}, headers={"X-TM": "1"}, timeout=5).json()
        self.assertEqual(got["state"], st)

    def test_validate_plan_flag(self):
        row = {"IP": "", "HDMI": "1", "Name": "P", "Type": "Pit", "PitID": "1", "Server": ""}
        r = requests.post(self.base + "/api/validate", json={"rows": [row], "plan": True}, headers={"X-TM": "1"}, timeout=5).json()
        self.assertIsNone(r["results"][0]["problem"])


if __name__ == "__main__":
    unittest.main()
