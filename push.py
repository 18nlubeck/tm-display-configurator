"""
Tournament Manager Display Configurator Tool - command-line push

Reads the Export tab of the display config sheet (saved as CSV) and pushes
each row's settings to the matching Raspberry Pi. Most people will prefer the
point-and-click app (app.py / TMDisplayConfigurator.exe); this does the same job.

Usage:
    python push.py                 # reads Export.csv in the current folder
    python push.py myfile.csv      # reads a specific CSV
    python push.py --dry-run       # validate and show what WOULD be sent
    python push.py --yes           # skip the "Continue?" question
    python push.py --no-pause      # don't wait for Enter at the end

Requires:  pip install requests
"""
import argparse
import csv
import getpass
import os
import sys
import time

import core


def main():
    ap = argparse.ArgumentParser(description="Push display settings to Tournament Manager remote display Pis.")
    ap.add_argument("csv_file", nargs="?", default="Export.csv")
    ap.add_argument("--dry-run", action="store_true", help="validate only; change nothing")
    ap.add_argument("--yes", action="store_true", help="don't ask for confirmation")
    ap.add_argument("--no-pause", action="store_true", help="don't wait for Enter at the end")
    args = ap.parse_args()

    def finish(code):
        if not args.no_pause:
            input("\nPress Enter to close...")
        sys.exit(code)

    if not os.path.exists(args.csv_file):
        print(f"Can't find '{args.csv_file}'. Download the Export tab as CSV and "
              "save it in this folder (or pass the file path).")
        finish(2)

    with open(args.csv_file, encoding="utf-8-sig", newline="") as f:
        text = f.read()
    try:
        rows = core.parse_csv_text(text)
    except ValueError as e:
        print(f"\n{e}")
        finish(2)
    if not rows:
        print("No rows to push. The CSV has no display rows - in the sheet, check that rows "
              "are Enabled = Yes and Check = OK, and that you exported the Export tab.")
        finish(2)

    # ---- Pre-flight: validate every row before touching any Pi -------------
    jobs, problems = core.prepare_jobs(rows)
    print(f"\nFile: {args.csv_file}")
    print(f"{len(jobs)} display(s) ready, {len(problems)} with problems.")
    for p in problems:
        print(f"  PROBLEM  line {p['line']}: {p['ip']} ({p['name'] or 'no name'}): {p['message']}")

    if args.dry_run:
        print("\nDRY RUN - nothing will be sent. This is what would be pushed:")
        for j in jobs:
            print(f"  {j['ip']} HDMI{j['hdmi']}: {j['payload']}")
        finish(1 if problems else 0)

    if not jobs:
        print("\nNothing valid to push.")
        finish(2)
    if problems:
        print("\nThe rows with problems above will be SKIPPED.")
    if not args.yes:
        answer = input(f"\nPush {len(jobs)} display(s) now? (y/n): ").strip().lower()
        if answer not in ("y", "yes"):
            print("Cancelled. Nothing was sent.")
            finish(0)

    # ---- Tournament Manager password (asked for when the sheet doesn't have one)
    for server in sorted({j["payload"]["server"] for j in jobs if not j["payload"]["pw"]}):
        pw = getpass.getpass(f"\nTournament Manager password for server {server}: ")
        if not pw and input("  No password entered. Push with NO password for this server? (y/n): ").strip().lower() not in ("y", "yes"):
            print("Cancelled. Nothing was sent.")
            finish(0)
        for j in jobs:
            if j["payload"]["server"] == server and not j["payload"]["pw"]:
                j["payload"]["pw"] = pw

    # ---- Push --------------------------------------------------------------
    results = []
    for j in jobs:
        label = f"line {j['line']}: {j['ip']} ({j['name']}) HDMI{j['hdmi']}"
        try:
            core.push(j["ip"], j["idx"], j["payload"])
            print(f"  OK    {label}")
            results.append((j["ip"], j["hdmi"], j["name"], "OK", ""))
        except RuntimeError as e:
            print(f"  FAIL  {label}: {e}")
            results.append((j["ip"], j["hdmi"], j["name"], "FAIL", str(e)))
    for p in problems:
        results.append((p["ip"], p["hdmi"], p["name"], "SKIPPED", p["message"]))

    ok = sum(1 for r in results if r[3] == "OK")
    failed = sum(1 for r in results if r[3] == "FAIL")
    skipped = sum(1 for r in results if r[3] == "SKIPPED")
    print(f"\nSummary: {ok} OK, {failed} failed, {skipped} skipped.")

    # ---- Results log (a record of what was pushed and when) ----------------
    log_path = os.path.splitext(args.csv_file)[0] + "_results.csv"
    try:
        with open(log_path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["Time", "IP", "HDMI", "Name", "Result", "Detail"])
            stamp = time.strftime("%Y-%m-%d %H:%M:%S")
            for r in results:
                w.writerow([stamp, *r])
        print(f"Results saved to {log_path}")
    except OSError as e:
        print(f"(Could not write results file: {e})")

    finish(0 if failed == 0 and skipped == 0 else 1)


if __name__ == "__main__":
    main()
