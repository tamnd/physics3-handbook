"""Fetch the dimuon events of CMS from the CERN Open Data portal, check them and write the extract.

Source: the file Dimuon_DoubleMu.csv of the record "Datasets derived from the Run2011A SingleElectron, SingleMu,
DoubleElectron, and DoubleMu primary datasets", CMS Collaboration, CERN Open Data Portal, record 545 (2017),
https://opendata.cern.ch/record/545, prepared by T. McCauley for education. The record is under CC0-1.0.

The file holds 100 000 events of the DoubleMu primary data set of 2011 (run period Run2011A, protons on protons at
7 TeV). CERN selected an event if it had two muons, both with |eta| < 2.4, at least one of them a global muon, of
opposite charge, with an invariant mass between 0.3 GeV and 300 GeV. The DoubleMu data set itself contains only
events that a trigger on two muons kept. So the file is not a fair sample of what the collisions make: the heights
of its peaks are not production rates.

Each row gives the run, the event, and for each muon the type (G global, T tracker), the energy E and the momentum
px, py, pz in GeV, pt, eta, phi and the charge Q, and at the end the invariant mass M of the pair in GeV.

The extract has two files.
  extract/masses.csv: M of all 100 000 events, to 4 significant figures, in the order of the file.
  extract/events.csv: the run and the event number, E, px, py, pz and Q of both muons and M, as the file prints
  them, for the FIRST 4000 events of the file, which were not chosen in any other way.
The script checks the SHA-256 of the file, recomputes M = sqrt((E1 + E2)^2 - |p1 + p2|^2) for the 4000 events and
prints the largest difference from the column M, and counts the events in the windows of the J/psi (2.9 to 3.3 GeV),
of the Upsilon states (9.2 to 10.6 GeV) and of the Z (80 to 100 GeV), in masses.csv and in events.csv.

Run: python3 -I fetch.py  (standard library only). The file of 13.9 MB goes to a cache outside the repository,
$XDG_CACHE_HOME/physics3/cms-dimuons.
"""
import csv
import hashlib
import math
import os
import urllib.request

URL = "https://opendata.cern.ch/record/545/files/Dimuon_DoubleMu.csv"
RAW_SHA = "58caa45c580f8bcf4b457281c8525a56de0e0b8eb0e0b29e86a9b655a8e64d35"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "cms-dimuons")
N_EVENTS = 4000
WINDOWS = [("J/psi", 2.9, 3.3), ("Upsilon", 9.2, 10.6), ("Z", 80.0, 100.0)]
KEEP = ["Run", "Event", "E1", "px1", "py1", "pz1", "Q1", "E2", "px2", "py2", "pz2", "Q2", "M"]


def fetch() -> list[dict]:
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "Dimuon_DoubleMu.csv")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=600) as r, open(path, "wb") as f:
            f.write(r.read())
    data = open(path, "rb").read()
    assert hashlib.sha256(data).hexdigest() == RAW_SHA, "Dimuon_DoubleMu.csv is not the file of record 545"
    return list(csv.DictReader(data.decode("ascii").splitlines()))


def mass(r: dict) -> float:
    e = float(r["E1"]) + float(r["E2"])
    px = float(r["px1"]) + float(r["px2"])
    py = float(r["py1"]) + float(r["py2"])
    pz = float(r["pz1"]) + float(r["pz2"])
    return math.sqrt(max(e * e - px * px - py * py - pz * pz, 0.0))


def main():
    rows = fetch()
    assert len(rows) == 100000
    assert all(r["Q1"] != r["Q2"] for r in rows), "every pair has opposite charges"
    m = [float(r["M"]) for r in rows]
    assert 0.3 <= min(m) and max(m) <= 300.0
    m4 = [float(f"{x:.4g}") for x in m]
    for name, lo, hi in WINDOWS:
        n_all = sum(lo <= x < hi for x in m4)
        n_first = sum(lo <= x < hi for x in m[:N_EVENTS])
        assert n_first > 100, name
        print(f"{name}: {lo} to {hi} GeV holds {n_all} of the masses.csv and {n_first} of the events.csv")
    diffs = [(abs(mass(r) - float(r["M"])), float(r["M"]), mass(r)) for r in rows[:N_EVENTS]]
    worst = max(diffs)
    assert worst[0] < 0.02, "the column M and the momenta disagree"
    print(f"largest |M computed - M column| in the first {N_EVENTS}: {worst[0]:.4f} GeV at M = {worst[1]} GeV")
    for cut in (0.001, 0.005, 0.01):
        print(f"  differences above {cut} GeV: {sum(d[0] > cut for d in diffs)}")
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", "masses.csv"), "w", newline="") as f:
        f.write("M_GeV\n")
        for x in m4:
            f.write(f"{x:g}\n")
    with open(os.path.join(HERE, "extract", "events.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(KEEP)
        for r in rows[:N_EVENTS]:
            w.writerow([r[k] for k in KEEP])
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for name in ("events.csv", "masses.csv"):
            h = hashlib.sha256(open(os.path.join(HERE, "extract", name), "rb").read()).hexdigest()
            f.write(f"{h}  extract/{name}\n")


if __name__ == "__main__":
    main()
