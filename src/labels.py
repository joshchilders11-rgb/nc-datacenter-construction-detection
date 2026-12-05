"""Readable names for sites, used in every figure and in the README in place of site codes.

The names are in data/display_names.csv, shortened by hand from the `name` column of the
site table. County and state come from the site table. A random parcel is named after the
control it was drawn near. A code with no display name is an error, never a guess.
"""
import csv
import re
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
NAMES = PROJECT / "data" / "display_names.csv"


PLAIN = re.compile(r"[A-Za-z0-9 ,.'&()/-]+")   # names are shown in map popups: plain name characters only


def load_names(path=NAMES):
    with open(path, newline="") as f:
        names = {r["site_id"]: r["display_name"] for r in csv.DictReader(f)}
    for sid, name in names.items():
        if not PLAIN.fullmatch(name):
            raise ValueError(f"display name for {sid} has characters outside letters, digits and simple punctuation: {name!r}")
    return names


class Labels:
    def __init__(self, rows, names=None):
        self.names = load_names() if names is None else names
        self.place = {r["site_id"]: (r["county"], r["state"]) for r in rows if r["site_id"] in self.names}
        codes = sorted(self.names, key=len, reverse=True)
        # a code, optionally a random-parcel suffix; not part of a path, file name or longer word
        self._pat = re.compile(r"(?<![\w/.`-])(" + "|".join(map(re.escape, codes)) + r")(_r\d+)?(?![\w`/-]|\.\w)")

    def _split(self, sid):
        m = re.fullmatch(r"(.+)_r(\d+)", sid)
        if m and m.group(1) in self.names:
            return m.group(1), int(m.group(2))
        if sid not in self.names:
            raise KeyError(f"no display name for site code {sid!r}")
        return sid, None

    def short(self, sid):
        base, n = self._split(sid)
        return self.names[base] if n is None else f"random parcel {n} near {self.names[base]}"

    def full(self, sid):
        base, _ = self._split(sid)
        county, state = self.place[base]
        return f"{self.short(sid)} ({county} County{'' if state == 'NC' else ', ' + state})"

    def humanize(self, text):
        """Replace site codes in prose with names; the county is given on first mention."""
        seen = set()

        def sub(m):
            sid = m.group(1) + (m.group(2) or "")
            if sid in seen:
                return self.short(sid)
            seen.add(sid)
            return self.full(sid)
        return self._pat.sub(sub, text)

    def codes_left(self, text):
        return [m.group(0) for m in self._pat.finditer(text)]


def for_site_table():
    from run_series import load_sites
    return Labels(load_sites())
