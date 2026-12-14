"""Shared logic for the Tournament Manager Display Configurator Tool (used by push.py and app.py)."""
import csv
import io
import json
import re
import os
import socket
import sqlite3
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

__version__ = "2.0.0"

# Display type numbers used by the Pi
TYPES = {"audience": "1", "pit": "2", "field": "3"}
TYPE_NAMES = {1: "Audience", 2: "Pit", 3: "Field"}

REQUIRED_COLUMNS = ["IP", "HDMI", "Name", "Type", "FieldSet", "Field", "PitID",
                    "Server", "Password", "Overlay", "KeyColor"]

IP_PATTERN = re.compile(r"^\d{1,3}(\.\d{1,3}){3}(:\d{1,5})?$")  # optional :port
TIMEOUT = 5      # seconds per request
ATTEMPTS = 2     # tries per display when pushing


def clean(row, key):
    return (row.get(key) or "").strip()


def check_ip(ip):
    """Raise ValueError unless ip looks like a valid IPv4 address (optional :port)."""
    if not IP_PATTERN.match(ip):
        raise ValueError(f"'{ip}' is not a valid IP address")
    if any(int(part) > 255 for part in ip.split(":")[0].split(".")):
        raise ValueError(f"'{ip}' is not a valid IP address")


# ---------------------------------------------------------------- CSV -> jobs
def parse_csv_text(text, keep_planned=False):
    """Return [(line_number, row_dict)] for every CSV row that has an IP.
    keep_planned=True (the app) also keeps rows that have a Type but no IP yet: planned displays."""
    reader = csv.DictReader(io.StringIO(text.lstrip("\ufeff"), newline=""))
    missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
    if missing:
        raise ValueError(
            f"The CSV is missing columns: {', '.join(missing)}. "
            "Make sure you exported the 'Export' tab (not another tab) as CSV.")
    return [(n, row) for n, row in enumerate(reader, start=2) if clean(row, "IP") or (keep_planned and clean(row, "Type"))]


def hdmi_index(row):
    raw = clean(row, "HDMI") or "1"
    try:
        n = int(float(raw))
    except ValueError:
        raise ValueError(f"HDMI must be 1 or 2 (got '{raw}')")
    if n not in (1, 2):
        raise ValueError(f"HDMI must be 1 or 2 (got '{raw}')")
    return n - 1


def build_payload(row, plan=False):
    """Turn one CSV row into the JSON body the Pi expects. Raises ValueError.
    plan=True allows a blank Server (the row is not ready to send, but everything else is checked)."""
    t = clean(row, "Type").lower()
    if t not in TYPES:
        raise ValueError("Choose a Type (Audience, Pit or Field)" if not t else f"Type must be Audience, Pit or Field (got '{clean(row, 'Type')}')")
    if not clean(row, "Name"):
        raise ValueError("Display Name is required")
    if not clean(row, "Server") and not plan:
        raise ValueError("Server is required")

    payload = {
        "displayname": clean(row, "Name"),
        "server": clean(row, "Server"),
        "pw": row.get("Password") or "",
        "displaytype": TYPES[t],
    }
    # Only send the ID fields that matter for this display type.
    if t in ("audience", "field"):
        if not clean(row, "FieldSet"):
            raise ValueError("Field Set ID is required for Audience and Field displays")
        payload["fieldsetid"] = clean(row, "FieldSet")
    if t == "field":
        if not clean(row, "Field"):
            raise ValueError("Field ID is required for Field displays")
        payload["fieldid"] = clean(row, "Field")
    if t == "pit":
        if not clean(row, "PitID"):
            raise ValueError("Pit Display ID is required for Pit displays")
        payload["pitdisplayid"] = clean(row, "PitID")

    overlay = clean(row, "Overlay").lower() == "true"
    payload["overlay"] = "true" if overlay else "false"
    if overlay:
        payload["keycolor"] = clean(row, "KeyColor") or "#00ff00"
    return payload


def target_text(type_name, fieldset="", field="", pit=""):
    t = (type_name or "").lower()
    if t == "audience":
        return f"Field Set {fieldset}"
    if t == "pit":
        return f"Pit Display {pit}"
    if t == "field":
        return f"Field Set {fieldset} / Field {field}"
    return ""


def validate_rows(rows, labels=None, plan=False):
    """Check every row (a list of dicts in the Export layout), in order.
    Returns one result per row: {problem, payload, idx, target, missing}. Sends nothing.
    `labels` names each row in the "same output as ..." message (default "row N").
    plan=True is for planning an event before the IP addresses are known: a blank IP or Server is not a
    problem, it is listed in `missing` instead (so the row is simply not ready to send yet)."""
    results, seen, fields_seen = [], {}, {}
    for n, row in enumerate(rows):
        label = labels[n] if labels else f"row {n + 1}"
        ip = clean(row, "IP")
        try:
            missing = []
            if not ip:
                if not plan:
                    raise ValueError("IP address is required")
                missing.append("IP")
            else:
                check_ip(ip)
            idx = hdmi_index(row)
            payload = build_payload(row, plan=plan)
            if plan and not payload["server"]:
                missing.append("Server")
            if payload.get("displaytype") == "3" and payload.get("fieldid"):
                fkey = (payload.get("fieldsetid"), payload.get("fieldid"))
                if fkey in fields_seen:
                    raise ValueError(f"Field {fkey[1]} (Set {fkey[0]}) already has a display ({fields_seen[fkey]}); "
                                     "a field can only have one display")
                fields_seen[fkey] = label
            if ip and (ip, idx) in seen:
                raise ValueError(f"same IP + HDMI output as {seen[(ip, idx)]}; "
                                 "the second would overwrite the first")
            if ip:
                seen[(ip, idx)] = label
            results.append({"problem": None, "payload": payload, "idx": idx, "missing": missing,
                            "target": target_text(clean(row, "Type"), payload.get("fieldsetid", ""),
                                                  payload.get("fieldid", ""),
                                                  payload.get("pitdisplayid", ""))})
        except ValueError as e:
            results.append({"problem": str(e), "payload": None, "idx": None, "target": "", "missing": []})
    return results


def prepare_jobs(rows):
    """For the command-line tool: rows is [(line, row_dict)].
    Returns (jobs, problems); nothing is sent to any Pi."""
    results = validate_rows([r for _, r in rows], labels=[f"line {n}" for n, _ in rows])
    jobs, problems = [], []
    for (line, row), res in zip(rows, results):
        base = {"line": line, "ip": clean(row, "IP"), "name": clean(row, "Name"),
                "type": clean(row, "Type"), "hdmi": clean(row, "HDMI") or "1"}
        if res["problem"]:
            problems.append({**base, "message": res["problem"]})
        else:
            jobs.append({**base, "hdmi": res["idx"] + 1, "idx": res["idx"],
                         "payload": res["payload"], "target": res["target"]})
    return jobs, problems


# ------------------------------------------------------------- talking to Pis
def _friendly(exc):
    if isinstance(exc, requests.exceptions.ConnectionError):
        return "could not connect (wrong IP, Pi off, or not on this network)"
    if isinstance(exc, requests.exceptions.Timeout):
        return "timed out"
    if isinstance(exc, requests.exceptions.HTTPError):
        code = exc.response.status_code if exc.response is not None else "?"
        if code == 404:
            return "not found (HDMI output not available on this Pi?)"
        return f"Pi returned an error: {exc}"
    if isinstance(exc, ValueError):
        return "Pi replied with something unexpected"
    return str(exc)


def _url(ip, idx):
    return f"http://{ip}/api/config/{idx}"


def read_config(ip, idx, attempts=1, timeout=4):
    """GET the current settings of one display output. Raises RuntimeError."""
    last = None
    for attempt in range(attempts):
        try:
            r = requests.get(_url(ip, idx), timeout=timeout)
            r.raise_for_status()
            return r.json()
        except (requests.exceptions.RequestException, ValueError) as e:
            last = _friendly(e)
    raise RuntimeError(last)


def mismatches(payload, current):
    """Keys whose value on the Pi differs from what we sent/want."""
    return [k for k, v in payload.items()
            if str(current.get(k)).lower() != str(v).lower()]


def pw_note(payload, current):
    """None if the password reads back the same. Otherwise a short plain-English note for the person
    running the tool. It describes the difference without ever repeating the password."""
    sent = str(payload.get("pw") or "")
    if "pw" not in payload or str(current.get("pw")).lower() == sent.lower():
        return None
    got = current.get("pw")
    if got is None:
        return "the display does not report its password"
    if isinstance(got, (int, float)) and not isinstance(got, bool):
        return "the display sent it back as a number (leading zeros or long digits can change)"
    got = str(got)
    if got == "":
        return "the display does not report its password"
    if set(got) <= set("*\u2022"):
        return "the display hides the password when read back"
    if len(got) != len(sent):
        return f"the display sent back {len(got)} characters but {len(sent)} were sent"
    return "the display sent back a different value of the same length"


def push(ip, idx, payload, attempts=ATTEMPTS, timeout=TIMEOUT):
    """POST the config, then read it back to confirm it stuck.
    Returns the config read back. Raises RuntimeError with a readable message."""
    import time
    base = f"http://{ip}"
    headers = {
        "Accept": "application/json, text/javascript, */*; q=0.01",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "X-Requested-With": "XMLHttpRequest",
        "Origin": base,
        "Referer": f"{base}/config/hdmi{idx + 1}",
    }
    last = None
    for attempt in range(1, attempts + 1):
        try:
            r = requests.post(_url(ip, idx), data=json.dumps(payload),
                              headers=headers, timeout=timeout)
            r.raise_for_status()
            now = requests.get(_url(ip, idx), timeout=timeout).json()
            # The password is judged separately (pw_note): some displays never send it back in a comparable form.
            bad = [k for k in mismatches(payload, now) if k != "pw"]
            if bad:
                last = f"sent, but these did not match on read-back: {', '.join(bad)}"
            else:
                return now
        except (requests.exceptions.RequestException, ValueError) as e:
            last = _friendly(e)
        if attempt < attempts:
            time.sleep(1)
    raise RuntimeError(last)


def config_to_row(ip, idx, cfg):
    """Convert a Pi's config into one row in the Export tab's column layout."""
    try:
        type_name = TYPE_NAMES.get(int(cfg.get("displaytype")), "")
    except (TypeError, ValueError):
        type_name = ""
    overlay = bool(cfg.get("overlay"))
    row = {
        "IP": ip, "HDMI": idx + 1, "Name": cfg.get("displayname", ""), "Type": type_name,
        "FieldSet": "", "Field": "", "PitID": "",
        "Server": cfg.get("server", ""), "Password": cfg.get("pw", ""),
        "Overlay": "true" if overlay else "false",
        "KeyColor": cfg.get("keycolor", "") if overlay else "",
    }
    if type_name in ("Audience", "Field"):
        row["FieldSet"] = cfg.get("fieldsetid", "")
    if type_name == "Field":
        row["Field"] = cfg.get("fieldid", "")
    if type_name == "Pit":
        row["PitID"] = cfg.get("pitdisplayid", "")
    return row


# ------------------------------------------------------------ finding displays
def local_prefixes():
    """Likely network prefixes of this computer, e.g. ['10.0.0.', '192.168.1.']."""
    ips = []
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.connect(("10.255.255.255", 1))          # UDP: nothing is actually sent
        ips.append(sock.getsockname()[0])
        sock.close()
    except OSError:
        pass
    try:
        ips += socket.gethostbyname_ex(socket.gethostname())[2]
    except OSError:
        pass
    out = []
    for ip in ips:
        if ip.startswith(("127.", "169.254.", "0.")):
            continue
        prefix = ip.rsplit(".", 1)[0] + "."
        if prefix not in out:
            out.append(prefix)
    return out


def _is_private_prefix(parts):
    a, b = parts[0], parts[1]
    return a == 10 or a == 127 or (a == 192 and b == 168) or (a == 172 and 16 <= b <= 31)


def _probe(host, port):
    """Return {ip, outputs:[{hdmi, config, row}]} if host is a remote display, else None."""
    ip = host if port == 80 else f"{host}:{port}"
    try:
        socket.create_connection((host, port), timeout=0.6).close()
    except OSError:
        return None
    outputs = []
    for idx in (0, 1):
        try:
            r = requests.get(_url(ip, idx), timeout=2)
            cfg = r.json() if r.status_code == 200 else None
        except (requests.exceptions.RequestException, ValueError):
            cfg = None
        if not (isinstance(cfg, dict) and {"displayname", "displaytype", "outputname"} <= cfg.keys()):
            break                                  # not a display, or no second output
        outputs.append({"hdmi": idx + 1, "config": cfg, "row": config_to_row(ip, idx, cfg)})
    return {"ip": ip, "outputs": outputs} if outputs else None


def scan_network(prefix, start=1, end=254, port=80, workers=64):
    """Look for remote displays on one local /24 network. Raises ValueError on bad input."""
    parts = prefix.strip().rstrip(".").split(".")
    if len(parts) != 3 or not all(p.isdigit() and int(p) <= 255 for p in parts):
        raise ValueError("Network prefix should look like 10.0.0. (the first three numbers of the IP address)")
    nums = [int(p) for p in parts]
    if not _is_private_prefix(nums):
        raise ValueError("Only private networks (10.x.x.x, 172.16-31.x.x, 192.168.x.x) can be searched")
    if not (1 <= start <= end <= 254):
        raise ValueError("The address range must be within 1 to 254")
    hosts = [f"{nums[0]}.{nums[1]}.{nums[2]}.{n}" for n in range(start, end + 1)]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        found = [f for f in pool.map(lambda h: _probe(h, port), hosts) if f]
    return found


# ------------------------------------------------ the Tournament Manager database
def read_tm_db(path):
    """Read the field sets, fields and pit displays from a Tournament Manager .db file.

    Only those tables are opened, and the file is opened read-only: nothing else in it (teams, scores,
    settings, passwords) is read. Raises ValueError with a plain message if this is not such a file."""
    try:
        uri = Path(path).resolve().as_uri() + "?mode=ro"
        con = sqlite3.connect(uri, uri=True)
    except (sqlite3.Error, OSError) as e:
        raise ValueError(f"Could not open that file: {e}")
    try:
        have = {r[0] for r in con.execute("select name from sqlite_master where type='table'")}
        if not {"field_sets", "fields"} <= have:
            raise ValueError("This does not look like a Tournament Manager file (no field sets were found).")
        divisions = {}
        if "divisions" in have:
            divisions = {r[0]: (r[1] or "") for r in con.execute("select id, name from divisions")}
            enabled = [r[0] for r in con.execute("select id from divisions where enabled = 1")]
        else:
            enabled = []
        sets = [{"id": r[0], "name": r[2] or f"Field Set {r[0]}", "kind": {1: "match", 2: "skills"}.get(r[3], "other"),
                 "division": divisions.get(r[1], "")}
                for r in con.execute("select id, division, name, type from field_sets order by id")]
        fields = [{"id": r[0], "set": r[1], "name": r[2] or f"Field {r[0]}"}
                  for r in con.execute("select id, field_sets_id, name from fields order by id")]
        pits = []
        if "pit_displays" in have:
            pits = [{"id": r[0], "name": r[2] or f"Pit Display {r[0]}", "division": divisions.get(r[1], "")}
                    for r in con.execute("select id, division, name from pit_displays order by id")]
    except sqlite3.Error as e:
        if "not a database" in str(e):
            raise ValueError("This does not look like a Tournament Manager file.")
        raise ValueError(f"Could not read that file ({e}). If Tournament Manager is running, copy the file first "
                         "and choose the copy.")
    finally:
        con.close()
    return {"sets": sets, "fields": fields, "pits": pits, "multi_division": len(enabled) > 1}


def read_tm_db_bytes(data):
    """Same as read_tm_db, for a file that was uploaded (the copy is deleted straight away)."""
    fd, tmp = tempfile.mkstemp(suffix=".db")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        return read_tm_db(tmp)
    finally:
        try:
            os.remove(tmp)
        except OSError:
            pass


# ------------------------------------------------ MAC addresses (advanced)
_MAC = r"([0-9a-fA-F]{2}(?:[:-][0-9a-fA-F]{2}){5})"


def parse_arp(text):
    """{ip: 'aa:bb:cc:dd:ee:ff'} from the output of `arp -a` (Windows/macOS/Linux) or `ip neigh` (Linux).
    Broadcast and multicast entries are left out."""
    out = {}
    for line in text.splitlines():
        ip = re.search(r"\b(\d{1,3}(?:\.\d{1,3}){3})\b", line)
        mac = re.search(_MAC, line)
        if not (ip and mac):
            continue
        m = mac.group(1).lower().replace("-", ":")
        if m == "ff:ff:ff:ff:ff:ff" or m.startswith(("01:00:5e", "33:33")) or m == "00:00:00:00:00:00":
            continue
        out[ip.group(1)] = m
    return out


def arp_table():
    """The computer's current IP -> MAC table (empty if it cannot be read)."""
    commands = [["arp", "-a"]] if os.name == "nt" else [["ip", "neigh"], ["arp", "-an"]]
    flags = 0x08000000 if os.name == "nt" else 0          # no console window flash from the .exe
    for cmd in commands:
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=6, creationflags=flags)
            table = parse_arp(r.stdout or "")
            if table:
                return table
        except (OSError, subprocess.SubprocessError):
            continue
    return {}


def add_macs(found, table=None):
    """Add a 'mac' to each found display. A MAC that appears on more than one IP belongs to a router
    (the displays are on another network), so it is not trusted and left blank."""
    table = arp_table() if table is None else table
    count = {}
    for d in found:
        m = table.get(d["ip"].split(":")[0])
        if m:
            count[m] = count.get(m, 0) + 1
    for d in found:
        m = table.get(d["ip"].split(":")[0], "")
        d["mac"] = m if m and count.get(m) == 1 else ""
    return found
