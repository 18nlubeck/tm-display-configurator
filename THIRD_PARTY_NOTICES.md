# Third-party software

The Windows app (`TMDisplayConfigurator.exe`) is built with PyInstaller and bundles the Python runtime and the
libraries below. Each keeps its own license; the project's own code is MIT (see `LICENSE`).
This list is provided for convenience and is not legal advice.

| Component | License | Where to read it |
|---|---|---|
| Python | PSF License | https://docs.python.org/3/license.html |
| requests | Apache-2.0 | https://github.com/psf/requests |
| urllib3 | MIT | https://github.com/urllib3/urllib3 |
| idna | BSD-3-Clause | https://github.com/kjd/idna |
| charset-normalizer | MIT | https://github.com/jawah/charset_normalizer |
| certifi | MPL-2.0 | https://github.com/certifi/python-certifi |
| PyInstaller (build tool) | GPL-2.0-or-later with a bootloader exception that allows distributing the built app under other licenses | https://github.com/pyinstaller/pyinstaller |

Only `requests` is a direct dependency (see `requirements.txt`); the others are installed with it.
Check each project's page for the current license text.

"Tournament Manager", "VEX" and related names belong to their owners. This project is not affiliated with or
endorsed by VEX Robotics, the REC Foundation or the Global Robotics and Science Foundation, and uses the names
only to describe what it works with.
