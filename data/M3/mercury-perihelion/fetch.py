"""Write the extract of the parts of the turn of Mercury's perihelion of Clemence (1947), and check it.

Source, open access under CC BY 4.0:
  B. Berche and E. Medina, "The advance of Mercury's perihelion", arXiv:2402.04643v1 (2024), Table 2, which gives the
  values of G. M. Clemence, "The Relativity Effect in Planetary Motions", Rev. Mod. Phys. 19, 361-364 (1947),
  doi:10.1103/RevModPhys.19.361, and the value of the general relativity effect of A. M. Nobili and C. M. Will,
  Nature 320, 39-41 (1986), doi:10.1038/320039a0.

The paper gives the values in a table, not as a data file. The values below were typed from Table 2 (page 8 of the
PDF). The script can download the preprint and check it against the pinned SHA-256 sum below, so that a reader can see
the numbers in the source. It keeps the download in a cache outside the repository: $MERCURY_CACHE, or
~/.cache/physics3/mercury-perihelion.

Run: python fetch.py              writes extract/clemence1947.csv and extract/derived.json, then SHA256SUMS
     python fetch.py --download   also downloads the preprint to the cache and checks its SHA-256
     python fetch.py --check      checks the extract against SHA256SUMS and the values here, and writes nothing
The script needs only the Python standard library.
"""
import csv
import hashlib
import io
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("clemence1947.csv", "derived.json")
CACHE = os.environ.get("MERCURY_CACHE") or os.path.join(os.path.expanduser("~"), ".cache", "physics3",
                                                        "mercury-perihelion")
PDFS = {
    "2402.04643v1.pdf": ("https://arxiv.org/pdf/2402.04643v1",
                         "84eaf50541ed720c668f5457189ff6c768281d8600e425a0fe5756cdd11e8506"),
}

CL = "Clemence 1947, via Berche and Medina 2024, Table 2"
NW = "Nobili and Will 1986, via Berche and Medina 2024, Table 2"
# part, kind, value (arcseconds a century), uncertainty, source
ROWS = [
    ("venus", "planet", 277.856, 0.68, CL),
    ("earth", "planet", 90.038, 0.08, CL),
    ("mars", "planet", 2.536, 0.00, CL),
    ("jupiter", "planet", 153.584, 0.00, CL),
    ("saturn", "planet", 7.302, 0.01, CL),
    ("uranus", "planet", 0.141, 0.00, CL),
    ("neptune", "planet", 0.042, 0.00, CL),
    ("sun_asphericity", "sun", 0.010, 0.02, CL),
    ("general_precession", "frame", 5025.645, 0.50, CL),
    ("sum", "total", 5557.18, 0.85, CL),
    ("observed", "observed", 5599.74, 0.41, CL),
    ("remaining", "difference", 42.56, 0.94, CL),
    ("relativity", "theory", 43.03, 0.03, CL),
    ("relativity_corrected", "theory", 42.98, "", NW),
]
PARTS = [r for r in ROWS if r[1] in ("planet", "sun", "frame")]


def derived() -> dict:
    v = {r[0]: r[2] for r in ROWS}
    planets = sum(r[2] for r in ROWS if r[1] == "planet")
    total = sum(r[2] for r in PARTS)
    return {
        "planets_arcsec_per_century": round(planets, 3),
        "planets_and_sun_arcsec_per_century": round(planets + v["sun_asphericity"], 3),
        "sum_of_parts_arcsec_per_century": round(total, 3),
        "printed_sum_arcsec_per_century": v["sum"],
        "printed_sum_minus_sum_of_parts": round(v["sum"] - total, 3),
        "observed_minus_printed_sum": round(v["observed"] - v["sum"], 2),
        "observed_minus_sum_of_parts": round(v["observed"] - total, 3),
        "note": "the printed sum is 0.026 larger than the sum of the printed parts; the remaining difference "
                "42.56 is the observed advance minus the printed sum",
    }


def table() -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["part", "kind", "arcsec_per_century", "uncertainty", "source"])
    w.writerows(ROWS)
    return buf.getvalue()


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def download():
    os.makedirs(CACHE, exist_ok=True)
    for name, (url, want) in PDFS.items():
        path = os.path.join(CACHE, name)
        if not os.path.exists(path):
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
            with urllib.request.urlopen(req, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        got = sha(path)
        if got != want:
            sys.exit(f"{name}: sha256 {got} differs from the pinned {want}")
        print(f"{name}: ok, in {CACHE}")


def checks():
    d = derived()
    assert abs(d["planets_arcsec_per_century"] - 531.499) < 1e-9
    assert abs(d["sum_of_parts_arcsec_per_century"] - 5557.154) < 1e-9
    assert abs(d["observed_minus_printed_sum"] - 42.56) < 1e-9


if __name__ == "__main__":
    checks()
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "clemence1947.csv")).read() == table(), "the extract differs from the values"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    if "--download" in sys.argv:
        download()
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "clemence1947.csv"), "w").write(table())
    with open(os.path.join(OUT, "derived.json"), "w") as f:
        json.dump(derived(), f, indent=1)
        f.write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(json.dumps(derived(), indent=1))
