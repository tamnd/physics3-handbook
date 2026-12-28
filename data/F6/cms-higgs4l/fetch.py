"""Write the extract of the CMS events of four leptons of 2011 and 2012, and check it.

Source: T. McCauley, "Higgs candidate events from CMS 2011 and 2012 open data release selected in the
Higgs-to-four-lepton analysis example", CERN Open Data Portal, record 5200 (2019), doi:10.7483/OPENDATA.CMS.YGG7.333M,
https://opendata.cern.ch/record/5200, under CC0 1.0, read on 2026-12-26. The record holds six CSV files, one for each
final state (four muons, four electrons, two electrons and two muons) and each year (2011 at 7 TeV, 2012 at 8 TeV).
Each line is one event that passed the selection of the analysis example of record 5500: the run and event numbers,
then for each of the four leptons its type (PID), energy, momentum, transverse momentum, pseudorapidity, azimuth and
charge, then the masses of the two lepton pairs, mZ1 and mZ2, and of the four leptons, M. Energies, momenta and
masses are in GeV (a mass as its rest energy m c^2, a momentum as p c). The record says that the events "are not
suitable for a full physics analysis": they are a subset of the information of each event, picked for teaching.

The extract keeps every event and every column as printed, in one file, with two columns in front that name the
final state and the year. The checks count the events, check that no event appears twice, and rebuild M from the
four energies and momenta.

Run: python fetch.py              downloads the six files, checks their SHA-256 sums, writes extract/events.csv and
                                  extract/conditions.json, then SHA256SUMS
     python fetch.py --check      checks the extract against SHA256SUMS and the masses; writes nothing and needs no
                                  network
     python fetch.py --raw DIR    downloads the six files into the empty folder DIR, for the lab of F6 Chapter 1
The script needs only the Python standard library.
"""
import csv
import hashlib
import io
import json
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("events.csv", "conditions.json")
BASE = "https://opendata.cern.ch/record/5200/files/"
READ_ON = "2026-12-26"
# the six files of the record with their SHA-256 sums as read, in the order of the extract
SOURCES = {
    "4mu_2011.csv": "25544c8090e8fe721345cdd56e0af4e169930013d8ded90113aeadea383b5eda",
    "4mu_2012.csv": "0e0fb5a9159e30491b18b6b7888871e394386827f966d502a2e3cc40bf09065d",
    "4e_2011.csv": "53bcf1e51582bf6a49e52167bc5b594b280c623df66258ddc51ec9ea05f6c8c3",
    "4e_2012.csv": "7f5fee3e126a7800dcdd17ed018f46c786ccfeccc9ec82e04c05487be978914e",
    "2e2mu_2011.csv": "e6dc5f2c7fb4a5a3813535c30a868e1b08b342987e6cd880ea94a5ead836acaf",
    "2e2mu_2012.csv": "65c0fb187623c2ab7790fa8c8ebaaaf8bd3bd861a95b0ed706e0e6f628eb99bd",
}
EVENTS = 278
HEADER = ["Run", "Event"] + [f"{q}{i}" for i in range(1, 5) for q in
                             ("PID", "E", "px", "py", "pz", "pt", "eta", "phi", "Q")] + ["mZ1", "mZ2", "M"]


def download(name):
    req = urllib.request.Request(BASE + name, headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
    assert hashlib.sha256(raw).hexdigest() == SOURCES[name], f"{name} has changed: read the record again"
    return raw


def mass(row):
    """The mass of the four leptons, sqrt(E^2 - |p|^2) of their sums, in GeV."""
    e = sum(float(row[f"E{i}"]) for i in range(1, 5))
    p = [sum(float(row[f"{q}{i}"]) for i in range(1, 5)) for q in ("px", "py", "pz")]
    return math.sqrt(e * e - sum(c * c for c in p))


def rows_of(name, raw):
    rows = list(csv.DictReader(io.StringIO(raw.decode("ascii"))))
    assert rows and list(rows[0].keys()) == HEADER, name
    channel, year = name[:-4].split("_")
    return [{"channel": channel, "year": year, **r} for r in rows]


def checks(rows):
    assert len(rows) == EVENTS, len(rows)
    assert len({(r["Run"], r["Event"]) for r in rows}) == EVENTS, "an event appears twice"
    for r in rows:
        assert abs(mass(r) - float(r["M"])) < 0.01, (r["Run"], r["Event"])
    n = sum(1 for r in rows if 70 <= float(r["M"]) < 181)
    assert n == 102, n


def events_csv(rows):
    s = io.StringIO()
    w = csv.DictWriter(s, fieldnames=["channel", "year"] + HEADER, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return s.getvalue()


def conditions_json():
    d = {
        "source": "CMS Collaboration open data, CERN Open Data Portal record 5200, doi:10.7483/OPENDATA.CMS.YGG7.333M",
        "author": "Thomas McCauley",
        "licence": "CC0-1.0",
        "url": "https://opendata.cern.ch/record/5200",
        "read_on": READ_ON,
        "source_sha256_as_read": SOURCES,
        "events": EVENTS,
        "selection": "the Higgs-to-four-lepton analysis example of CMS open data, record 5500",
        "columns": {
            "channel": "the final state: 4mu, 4e or 2e2mu",
            "year": "2011 (7 TeV) or 2012 (8 TeV)",
            "Run, Event": "the run and event numbers of CMS",
            "PIDi": "the type of lepton i: 11 an electron, 13 a muon, negative for the antiparticle",
            "Ei, pxi, pyi, pzi": "the energy and momentum (p c) of lepton i, in GeV",
            "pti, etai, phii": "the transverse momentum (GeV), pseudorapidity and azimuth (rad) of lepton i",
            "Qi": "the charge of lepton i, in units of e",
            "mZ1, mZ2": "the masses of the two pairs of leptons, the one nearer the Z first, in GeV",
            "M": "the mass of the four leptons, in GeV",
        },
        "notes": [
            "The record says that the events are a subset of the information of each event, selected for "
            "education, and are not suitable for a full physics analysis.",
            "About half of the data of Run 1 of the LHC are public, so the excess near 125 GeV is smaller than in "
            "the paper of the discovery.",
        ],
    }
    return json.dumps(d, indent=1) + "\n"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def write():
    rows = []
    for name in SOURCES:
        rows += rows_of(name, download(name))
    checks(rows)
    os.makedirs(OUT, exist_ok=True)
    text = {"events.csv": events_csv(rows), "conditions.json": conditions_json()}
    for name in FILES:
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text[name])
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8", newline="\n") as fh:
        for name in FILES:
            with open(os.path.join(OUT, name), "rb") as g:
                fh.write(f"{sha(g.read())}  extract/{name}\n")
    print(f"wrote {', '.join(FILES)}: {len(rows)} events")


def check():
    want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
    bad = [f for f in FILES if sha(open(os.path.join(OUT, f), "rb").read()) != want.get(f"extract/{f}")]
    with open(os.path.join(OUT, "events.csv"), encoding="utf-8") as fh:
        checks(list(csv.DictReader(fh)))
    print("ok" if not bad else f"changed: {', '.join(bad)}")
    return not bad


def raw(folder):
    assert os.path.isdir(folder) and not os.listdir(folder), "give an empty folder"
    for name in SOURCES:
        with open(os.path.join(folder, name), "wb") as fh:
            fh.write(download(name))
    print(f"wrote the six files of record 5200 in {folder}")


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(0 if check() else 1)
    elif "--raw" in sys.argv:
        raw(sys.argv[sys.argv.index("--raw") + 1])
    else:
        write()
