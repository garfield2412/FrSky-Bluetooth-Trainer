"""Opt-in release lookup without authentication or automatic installation."""
import json
import re
import sys
from pathlib import Path
from urllib.request import Request, urlopen

APP_VERSION = (Path(__file__).with_name("app-version.txt").read_text(encoding="utf-8").strip()
               if getattr(sys, "frozen", False) else "0.1.5")
RELEASES_URL = "https://api.github.com/repos/garfield2412/FrSky-Bluetooth-Trainer/releases"
PROJECT_URL = "https://github.com/garfield2412/FrSky-Bluetooth-Trainer"


def version_number(tag):
    match = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)", tag)
    return tuple(map(int, match.groups())) if match else None


def check_release(include_prereleases=False):
    current = version_number(APP_VERSION)
    candidates = []
    for page in range(1, 11):
        request = Request(f"{RELEASES_URL}?per_page=100&page={page}", headers={
            "Accept": "application/vnd.github+json", "User-Agent": "FrSky-Bluetooth-Trainer",
        })
        with urlopen(request, timeout=10) as response:
            releases = json.load(response)
        if not isinstance(releases, list):
            raise ValueError("Invalid release response")
        for release in releases:
            version = version_number(release.get("tag_name", ""))
            url = release.get("html_url", "")
            if (version and version > current and not release.get("draft")
                    and (include_prereleases or not release.get("prerelease"))
                    and url.startswith(PROJECT_URL + "/releases/tag/")):
                candidates.append((version, release))
        if len(releases) < 100:
            break
    return max(candidates, key=lambda item: item[0])[1] if candidates else None
