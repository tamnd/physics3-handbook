"""Fetch the readings of Michelson and Morley (1887) and check the copy in extract/.

Source: A. A. Michelson and E. W. Morley, On the Relative Motion of the Earth and the Luminiferous Ether, American
Journal of Science, 3rd series, 34 (203), 333-345 (1887), DOI 10.2475/ajs.s3-34.203.333. The table of readings is on
page 340. We read it in the transcription on Wikisource, page 8 of the scan, at the fixed revision 14935290, and
checked the digits against a scan of the journal. Fetched on 2026-12-24.

The table has six sets of readings: near noon on 8, 9 and 11 July and near six in the evening on 8, 9 and 12 July
1887. Each set gives the mean of six turns of the stone at the marks 16, 1, 2, ..., 16 round the trough, 17 readings,
in divisions of the micrometer screw. One division is 0.02 of a wavelength. extract/readings.csv holds the readings in
long form: the session (noon or evening), the date, the place of the mark in the turn (0 to 16), the mark and the
reading. The script downloads the page, checks its SHA-256, parses the table and checks that it equals the extract.
It then checks the printed rows "Mean", "Mean in w. l." and "Final mean" against the readings.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/michelson-morley-1887.
"""
import csv
import hashlib
import os
import re
import urllib.request

URL = ("https://en.wikisource.org/w/index.php?title=Page:On_the_Relative_Motion_of_the_Earth_and_the_Luminiferous_"
       "Ether.djvu/8&oldid=14935290&action=raw")
SHA256 = "3f0807591286ef10faf4cf2ebd93a6156da616ff5ac12a5afd6bf8efa9facd9b"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "michelson-morley-1887")
OUT = os.path.join(HERE, "extract", "readings.csv")
MARKS = [16] + list(range(1, 17))


def get(url: str, name: str) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        return f.read()


def cells(line: str) -> list:
    return [c.strip() for c in line.lstrip("|").split("||")]


def parse(text: str) -> dict:
    """Return {session: {"sets": {date: [17 readings]}, "mean": [...], "wl": [...], "final": [...]}}."""
    out, session = {}, None
    for line in text.splitlines():
        if "Noon Observations" in line:
            session = "noon"
        elif "P. M. Observations" in line:
            session = "evening"
        elif session and line.startswith("|") and "||" in line:
            row = cells(line)
            head, vals = row[0], [v for v in row[1:] if v and v != "&nbsp;"]
            part = out.setdefault(session, {"sets": {}})
            if head.startswith("July"):
                part["sets"]["1887-07-%02d" % int(head.split()[1])] = [float(v) for v in vals]
            elif head == "Mean":
                part["mean"] = [float(v) for v in vals]
            elif head == "Mean in w. l.":
                part["wl"] = [float(v) for v in vals]
            elif head.startswith("Final mean"):
                part["final"] = [float(v) for v in vals]
    return out


def main():
    os.makedirs(RAW, exist_ok=True)
    data = get(URL, "page8.wiki")
    assert hashlib.sha256(data).hexdigest() == SHA256, "the Wikisource page differs from the pinned revision"
    table = parse(data.decode("utf-8"))
    rows = []
    for session in ("noon", "evening"):
        part = table[session]
        assert len(part["sets"]) == 3 and all(len(v) == 17 for v in part["sets"].values())
        for date, vals in part["sets"].items():
            rows += [[session, date, str(k), str(MARKS[k]), "%.1f" % v] for k, v in enumerate(vals)]
        # The printed mean of the three sets, to 0.1 division.
        for k in range(17):
            m = sum(v[k] for v in part["sets"].values()) / 3
            assert abs(m - part["mean"][k]) <= 0.051, (session, k, m, part["mean"][k])
        # The mean in wavelengths is 0.02 times the mean in divisions.
        assert all(abs(0.02 * a - b) < 1e-9 for a, b in zip(part["mean"], part["wl"]))
        # The final mean folds the second half of the turn onto the first.
        wl = part["wl"]
        assert all(abs((wl[k] + wl[k + 8]) / 2 - part["final"][k]) <= 0.0005 + 1e-9 for k in range(9))
    with open(OUT, newline="") as f:
        got = list(csv.reader(f))
    assert got[0] == ["session", "date", "place", "mark", "reading"], "unexpected header in extract/readings.csv"
    assert got[1:] == rows, "extract/readings.csv differs from the table"
    print("ok: 6 sets of 17 readings, printed means reproduced, sha256", SHA256)


if __name__ == "__main__":
    main()
