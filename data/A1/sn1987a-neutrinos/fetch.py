"""Fetch the neutrino events of supernova SN 1987A seen by Kamiokande II and IMB on 23 February 1987, for the
event plot of A1 Chapter 9.

The events were first published by K. Hirata et al., Phys. Rev. Lett. 58, 1490 (1987) (Kamiokande II) and
R. M. Bionta et al., Phys. Rev. Lett. 58, 1494 (1987) (IMB), and in more detail by K. S. Hirata et al.,
Phys. Rev. D 38, 448 (1988) and C. B. Bratton et al., Phys. Rev. D 37, 3361 (1988). The papers are not open, and
their PDFs could not be read (the publisher answered 403 to an automatic request on 2026-12-23). So the event
tables are read from two later papers that copy them and whose LaTeX sources are on arXiv; the script checks that
the two copies agree number for number.

Sources, fetched on 2026-12-23 (each archive checked by SHA-256):
1. D. F. G. Fiorillo, M. Heinlein, H.-T. Janka, G. Raffelt, E. Vitagliano and R. Bollig, "Supernova simulations
   confront SN 1987A neutrinos", Phys. Rev. D 108, 083040 (2023), arXiv:2308.01403v2, file main.tex: the table
   "SN 1987A neutrinos in Kamiokande II" (label tab:KamII-data; from Hirata et al. 1988; times relative to the
   first event at UT 7:35:35 +- 1 min) and the table "SN 1987A neutrinos in IMB" (label tab:IMB-data; from Bratton
   et al. 1988; times relative to the first event at UT 7:35:41.374 +- 50 ms). Columns: event number, time (s),
   number of hit photomultipliers N_hit, energy of the detected positron or electron (MeV) with its error, angle
   to the direction away from the Large Magellanic Cloud (degrees) with its error.
2. T. J. Loredo and D. Q. Lamb, "Bayesian analysis of neutrinos observed from supernova SN 1987A", Phys. Rev. D 65,
   063002 (2002), arXiv:astro-ph/0107260v1, file neut01.tex: the table "Detected event data used in evaluating the
   likelihood function" (label table:data), which gives time, energy and energy error of the same events.

Kamiokande II events 6 and 13 to 16 are "usually attributed to background" (note a of source 1; source 2: "Omitted
as a background event by other investigators"); the column `background` marks them. Events 13 to 16 come from
Loredo and Lamb (source 1, note b) and have no N_hit; their energy errors are a fit by Loredo and Lamb (their note
b), not measured values.

The script reads the .tex files from the gzipped tar archives in memory; it does not unpack them.

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/sn1987a-neutrinos)
"""
import csv
import hashlib
import io
import os
import re
import socket
import tarfile
import time
import urllib.request

SOURCES = {  # key: (arXiv id, sha256 of the source archive, the .tex file in it)
    "fiorillo2023": ("2308.01403v2", "900f6e67ddeeda65e36750926d3b1e9d06d613b1f18ad7fb5c638d05673525d6", "main.tex"),
    "loredo2002": ("astro-ph/0107260v1", "1c0e695670cca725d51f16c19d6606473b6e91457a60e7d4aa2e238b6c3ca225",
                   "neut01.tex"),
}
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "sn1987a-neutrinos")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def get(url: str, name: str, sha: str) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        for attempt in range(5):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                    data = r.read()
                break
            except OSError:
                if attempt == 4:
                    raise
            time.sleep(10 * (attempt + 1))
        with open(path, "wb") as f:
            f.write(data)
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    assert got == sha, f"{name}: SHA-256 {got}, expected {sha}"
    return data


def tex(key: str) -> str:
    arxiv, sha, name = SOURCES[key]
    data = get(f"https://arxiv.org/src/{arxiv}", f"arXiv-{arxiv.replace('/', '_')}.tar.gz", sha)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:*") as t:
        return t.extractfile(name).read().decode("latin-1")


def block(text: str, label: str) -> str:
    i = text.index("\\label{" + label + "}")
    return text[text.rindex("\\begin{table", 0, i):text.index("\\end{table", i)]


def fiorillo() -> list[dict]:
    text = tex("fiorillo2023")
    rows = []
    for label, det, start in (("tab:KamII-data", "Kamiokande II", "UT 7:35:35 $\\pm$1~min"),
                              ("tab:IMB-data", "IMB", "UT 7:35:41.374 $\\pm50$~ms")):
        b = block(text, label)
        assert start in b, (label, start)
        body = b[b.index("\\hline", b.index("[Degree]")) + 6:]
        body = body[:body.index("\\hline")]
        for line in body.strip().splitlines():
            cells = [c.strip() for c in line.strip().rstrip("\\").split("&")]
            assert len(cells) == 5, line
            ev = re.match(r"(?:\\hp)?(\d+)", cells[0])
            t = cells[1].replace("\\hp", "")
            e = re.fullmatch(r"(?:\\hp)?\$([0-9.]+)\\pm([0-9.]+)\$", cells[3])
            a = re.fullmatch(r"(?:\\hp)?\$([0-9]+)\\pm([0-9]+)\$", cells[4])
            assert ev and e and a and re.fullmatch(r"[0-9]+\.[0-9]{3}", t), line
            notes = re.search(r"\$\^\{([a-z,]+)\}\$", cells[0])
            notes = notes[1].split(",") if notes else []
            rows.append(dict(detector=det, event=int(ev[1]), t_s=t, nhit=cells[2], energy_mev=e[1],
                             energy_err=e[2], angle_deg=a[1], angle_err=a[2],
                             background=1 if (det == "Kamiokande II" and "a" in notes) else 0))
    assert [r["event"] for r in rows if r["detector"] == "Kamiokande II"] == list(range(1, 17))
    assert [r["event"] for r in rows if r["detector"] == "IMB"] == list(range(1, 9))
    assert "Usually attributed to background" in block(text, "tab:KamII-data")
    return rows


def loredo() -> dict:
    """(detector, event) -> (t, energy, error) from Table I of Loredo and Lamb (2002)."""
    b = block(tex("loredo2002"), "table:data")
    out = {}
    det = None
    for line in b.splitlines():
        m = re.search(r"\\multicolumn\{5\}\{c\}\{([^}]*)\}", line)
        if m:
            det = m[1]
            continue
        m = re.match(r"\s*(\d+)(?:\\rlap\{\\tablenotemark\[1\]\})?\s*&\s*(?:\$\\equiv\$\s*)?([0-9.]+)\s*&\s*([0-9.]+)"
                     r"\s*&\s*([0-9.]+)", line)
        if m and det:
            out[(det, int(m[1]))] = (float(m[2]), float(m[3]), float(m[4]))
    assert len([k for k in out if k[0] == "Kamiokande II"]) == 16 and len([k for k in out if k[0] == "IMB"]) == 8
    return out


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    rows = fiorillo()
    other = loredo()
    for r in rows:  # the two copies of the tables must agree
        t, e, de = other[(r["detector"], r["event"])]
        assert (t, e, de) == (float(r["t_s"]), float(r["energy_mev"]), float(r["energy_err"])), (r, (t, e, de))
    print(f"the two sources agree on all {len(rows)} events")
    cols = ["detector", "event", "t_s", "nhit", "energy_mev", "energy_err", "angle_deg", "angle_err", "background"]
    with open(os.path.join(EXTRACT, "sn1987a-neutrinos.csv"), "w", newline="") as f:
        f.write("# SN 1987A neutrino events; Hirata et al. 1988 and Bratton et al. 1988, as copied by Fiorillo et al. "
                "2023 (tables) and checked against Loredo and Lamb 2002; t from the first event of each detector\n")
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    for det in ("Kamiokande II", "IMB"):
        ok = [r for r in rows if r["detector"] == det and not r["background"]]
        es = [float(r["energy_mev"]) for r in ok]
        print(f"{det}: {len(ok)} events (background left out) in {max(float(r['t_s']) for r in ok)} s, "
              f"{min(es)} to {max(es)} MeV")
    out = sorted(os.listdir(EXTRACT))
    sums = os.path.join(HERE, "SHA256SUMS")
    new = "".join(f"{hashlib.sha256(open(os.path.join(EXTRACT, p), 'rb').read()).hexdigest()}  extract/{p}\n"
                  for p in out)
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as f:
            f.write(new)


if __name__ == "__main__":
    main()
