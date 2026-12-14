# Tournament Manager Display Configurator Tool

Set up all your **Tournament Manager (TM) remote displays** (the Raspberry Pis) from one place. Fill in a sheet or
let the app find your displays on the network, edit them in a table, and push the settings to every display
in one click, instead of opening each Pi's web page by hand.

> **Unofficial community tool.** Not affiliated with or endorsed by VEX Robotics, the REC Foundation or the Global Robotics and Science Foundation.
> It uses the settings page the display Pis already expose on your local network, and was built by observing
> that page, so a future display software update could change how it works.
> Always try it on a spare display before event day.

![The app](docs/app-pushed.png)

## What you get

| Piece | What it does |
|---|---|
| **The app** (`TMDisplayConfigurator.exe`, Windows) | Plan the whole event from the Tournament Manager `.db` file with no IPs, then fill the IPs in by searching the network. Automatic names, an editable table, and a table that is saved between runs. Check what is on each one, edit anything, sort the table, and send the settings. No install and no Python needed. |
| **Sheet template** (`templates/TM_Display_Configurator_Template.xlsx`) | Optional. Plan many displays in advance: pick names from dropdowns and the sheet fills in the Field Set / Field / Pit IDs and checks every row. IP and Display Name can be left blank; the app fills them in. Works in Google Sheets and Excel. |
| **`push.py`** | The same push from the command line, for people who prefer that. |

## Quick start (event staff)

1. **Download** `TMDisplayConfigurator.exe` (and the sheet template if you want it) from the [latest release](../../releases/latest).
2. **Run `TMDisplayConfigurator.exe`.** The app opens in its own window (using Edge or Chrome, which Windows already has).
   **Closing that window quits the app.** Starting it again while it is open opens another window on the same running app.
3. **Before the event: plan it (section 1).** Choose your Tournament Manager `.db` file (or drop it on the box). Only the field sets,
   fields and pit displays are read; nothing else in the file is read, changed or kept. Click **Create rows**: you get one row per
   field, audience display and pit display, already named and with the right Field Set / Field / Pit IDs. No IP addresses are needed
   yet. The table is saved automatically, so you can close the app and come back. (No `.db`? Type a field number in the **Shows**
   column; for a field in a set other than 1 type `set/field`, e.g. `2/4`.)
4. **Automatic names.** Names follow the display type and field (edit the patterns in section 1, or untick *Name displays
   automatically*). Typing in a **Name** cell overrides that one row; the **↺** beside it brings the automatic name back.
5. **Enter the Tournament Manager server and password** in the yellow box at the top of section 2 (kept in memory only,
   never saved or put in downloads). The **Send** button stays off until each server has a password or is ticked
   *This server has no password*. Displays never report their password, so it is sent but not checked.
6. **At the event: fill in the IPs (section 3).** With the displays powered on, click **Search**, then:
   - **Fill IPs in order** gives the found displays (lowest IP first) to the rows that have no IP, top to bottom; or
   - pick a row for each found display with **Put on row...** (unplug one display to see which one disappears); or
   - **Match by name**, if the displays already carry the same names; or
   - do nothing: displays you have assigned before are recognised by their **MAC address** and filled in automatically.
   Other ways to add a display: **By IP address** (type `145` to use the prefix) or **From a CSV** (the sheet's Export tab).
   In the table, type an IP (or just its last number) and press **Enter** to jump to the next row; an HDMI 2 row right under an
   HDMI 1 row copies the IP. **Clear IPs** empties the column for the next event but keeps everything else.
   Tick **Show advanced columns** (above the table) to see HDMI, Overlay, MAC and Server; HDMI, Overlay and Server also appear by themselves when a row uses them. **Network prefix** (same bar) is what a bare last number such as `12` expands to. Audience and Pit rows can be duplicated with the ⧉ button; a field can only have one display.
7. **Review and edit** in the table. Every cell can be changed; cells that don't apply to the chosen Type are greyed out.
   Click a column heading to sort. The **✕** at the left of a row removes it. The Status column says what will happen:

   | Status | Meaning |
   |---|---|
   | Needs IP | Planned, waiting for an IP; not sent until it has one |
   | Not checked yet | Valid, but the display hasn't been read yet |
   | Matches the display | The display already has these settings |
   | Will change: ... | Lists what differs from the display |
   | Fix: ... | The row has a problem; it can't be sent until fixed |
   | Can't reach: / Failed: ... | The display didn't answer, or the settings didn't stick |
   | Done - verified | Sent, then read back and confirmed |

8. **Check displays** reads the ticked rows and shows what would change. It changes nothing.
9. **Send settings** writes the table's values to the ticked displays. Rows end as *Done - verified* or say what went wrong.
   **Download results** (it appears after a send) saves a record of what happened.

**Which file do I run?** Only `TMDisplayConfigurator.exe`; that is the one on the release page.
`TMDisplayConfigurator-debug.exe` is the same app with a black console window that prints what it is doing. It only appears under a
build's **Actions > (the run) > Artifacts**, never on the release page. Use it only if the normal one won't start: run it, and copy
what the console says into an issue.

**If something goes wrong:** the app also writes a log to `%LOCALAPPDATA%\TMDisplayConfigurator\app.log`.

**Windows warning:** the app is not code-signed, so Windows SmartScreen may say *"Windows protected your PC"*.
Click **More info > Run anyway**. Some antivirus tools also flag apps built this way; the source is in this repo and
the release is built publicly by GitHub Actions from that source.

### Using the sheet

1. **Lookup tab** (once per event): your TM server IP(s), field sets, fields and pit displays. The server password is optional.
2. **Displays tab:** set the **Subnet Prefix** (cell C2), then one row per display output. Type just the last octet of each
   Pi's IP (e.g. `145`), pick the Type, then pick from the dropdowns: the Field Set (Audience and Field displays), the Field
   (its list shows only the chosen Field Set's fields), the Pit Display (Pit displays) and the Server. Every row you want sent must show **OK**
   in the Check column; the banner at the top counts rows that will be sent or skipped.
3. **Save the Export tab as CSV**, then drop it on the app.
   - *Google Sheets:* open the **Export** tab, then File > Download > Comma Separated Values (.csv).
   - *Excel:* save your `.xlsx` first, open the **Export** tab, then File > Save As > CSV (Comma delimited).

![The sheet](docs/sheet-displays.png)

### Display types

| Type | Uses | Ignores |
|---|---|---|
| Audience | Field Set ID | Field ID, Pit Display ID |
| Pit | Pit Display ID | Field Set ID, Field ID |
| Field | Field Set ID and Field ID | Pit Display ID |

Key Color is only used when Overlay is on.

## Safety features

- Every row is checked **before** anything is sent; bad rows are explained and can't be pushed.
- Two rows aimed at the same Pi output are refused (the second would overwrite the first).
- Two enabled Field displays with the same Field Set and Field are flagged in the sheet.
- After each send the app reads the settings back from the Pi and only reports success if they match (the password is the one exception, because displays never report it).
- Only settings the tool controls are sent; other Pi settings (frame rate, sounds, etc.) are left alone.
- The table is locked while a check or send is running, so results can't land on the wrong row.
- The app listens on your own computer only (`127.0.0.1`) and rejects requests from other web pages.
- Only one copy runs at a time: starting it again reuses the running copy, or replaces an older version.
- The table is saved automatically on this computer (never the passwords), so closing the window loses nothing.
- The Tournament Manager `.db` is opened read-only, only four tables are read, and the upload is deleted straight away.
- Send is switched off, with a red warning, until every ticked server has a password (or is marked as having none).
- Network search only probes private address ranges (10.x, 172.16-31.x, 192.168.x) on one /24 at a time.

## Status and known limits

- Developed and tested against a single display (HDMI 1) plus a built-in simulated Pi.
- **Not yet tested on hardware:** network search on a real network, the second HDMI output, many displays at once,
  and overlay on a live display. Reports and fixes are welcome.
- Search assumes a standard /24 network (e.g. `10.0.0.1` to `10.0.0.254`) and displays answering on port 80.
- Tournament Manager and display software versions used during testing have not been recorded yet. Add yours in an issue or pull request.
- Sending overwrites what is on the Pi. If you force-push displays from Tournament Manager afterward, TM's
  settings replace the ones you pushed.

## Run from source (Python 3.9 or newer; tested on 3.12)

```
pip install -r requirements.txt
python app.py                 # the app (opens its own window; closing it quits)
python app.py --tab           # use a normal browser tab instead of an app window
python app.py --keep-running --no-open   # server only: stays up until Ctrl+C
python push.py --dry-run      # command-line check of Export.csv, sends nothing
python push.py                # command-line push (asks for the TM password if the CSV has none)
```

### Try it without any hardware

```
python tests/fake_pi.py --outputs 2        # a pretend display on 127.0.0.1:8099
```

Add `127.0.0.1:8099` by IP in the app, or use it as a Pi's IP in a CSV.

### Tests

```
python -m unittest discover tests -v
```

## Building and releasing (maintainers)

The Windows app is built by GitHub Actions (`.github/workflows/build.yml`) on a Windows runner.

- **Test build:** Actions tab > *Test and build Windows app* > *Run workflow*. The `.exe` files appear under that run's Artifacts.
- **Release:** Releases > *Draft a new release* > *Choose a tag* > type a new tag such as `v1.1.0` > *Create new tag* > Publish.
  The tag starts the workflow, which runs the tests, builds `TMDisplayConfigurator.exe`, and adds it and the sheet template
  to that release (allow a few minutes).
- Bump `__version__` in `core.py` before tagging.

## Project layout

```
app.py             local web app (server)
ui_page.py         the app's web page
core.py            shared logic: checks, talking to the Pis, network search
push.py            command-line version
templates/         sheet template and an example CSV
tests/             tests and the simulated Pi
assets/            app icon
docs/              screenshots
```

## How a Pi is configured

Each display output is updated with `POST http://<pi-ip>/api/config/<n>` (n = 0 for HDMI 1, 1 for HDMI 2) with a
JSON body such as `{"displayname":"Pit 6","server":"10.0.0.20","pw":"...","displaytype":"2","pitdisplayid":"6","overlay":"false"}`,
and read back with `GET` on the same address. Display type numbers: Audience = 1, Pit = 2, Field = 3.
Network search looks for `GET /api/config/0` answering with a display's settings.

## License

MIT, copyright Nicholas Lubeck. See [LICENSE](LICENSE). Third-party components: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
