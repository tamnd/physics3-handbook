"""Fetch the record of the bailey-1977 data set, check it and write the extract.

J. Bailey, K. Borer, F. Combley, H. Drumm, F. Krienen, F. Lange, E. Picasso, W. von Ruden, F. J. M. Farley,
J. H. Field, W. Flegel and P. M. Hattersley, "Measurements of relativistic time dilatation for positive and negative
muons in a circular orbit", Nature 268, 301-305 (1977), doi:10.1038/268301a0.

The values are typed from the abstract of the paper, as Nature prints it:
  the muons circle in the storage ring of CERN at gamma = 29.33;
  their mean life in the ring is 64.419 +- 0.058 us for positive muons and 64.368 +- 0.029 us for negative muons;
  this agrees with the mean life at rest and time dilation to a fractional error of 2e-3 at 95 percent confidence;
  if special relativity holds, the mean life of the negative muon at rest is 2.1948 +- 0.0010 us.
The publisher does not serve the page to scripts, so the script fetches the record of the paper from INSPIRE, which
is free to reuse, and checks the title, the authors, the volume and the pages. The record has no abstract, so the
typed values are checked by eye against the abstract.

The script also checks the arithmetic: gamma times the mean life at rest, 29.33 x 2.197 us = 64.44 us (the mean life
2.197 us of the muon from navas2024), and 64.368/29.33 = 2.1946 us against 2.1948 +- 0.0010 us. Then it writes
extract/lifetimes.csv and SHA256SUMS.

Run: python3 -I fetch.py  (standard library only). The record goes to a cache outside the repository,
$XDG_CACHE_HOME/physics3/bailey-1977.
"""
import csv
import hashlib
import json
import os
import urllib.request

URL = ("https://inspirehep.net/api/literature?q=doi:10.1038/268301a0"
       "&fields=titles,authors.full_name,publication_info,dois")
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "bailey-1977")
TITLE = "Measurements of Relativistic Time Dilatation for Positive and Negative Muons in a Circular Orbit"
AUTHORS = ["Bailey", "Borer", "Combley", "Drumm", "Krienen", "Lange", "Picasso", "Von Ruden", "Farley", "Field",
           "Flegel", "Hattersley"]
GAMMA = "29.33"
TAU_REST = 2.197                  # us, the muon at rest (navas2024)

# sign of the muon, mean life in the ring (us), its error (us), as printed in the abstract
ROWS = [
    ("+", "64.419", "0.058"),
    ("-", "64.368", "0.029"),
]
TAU0_MINUS = ("2.1948", "0.0010")  # us, the mean life at rest of the negative muon that the paper infers


def fetch():
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "inspire.json")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)",
                                                   "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    print("record sha256", hashlib.sha256(open(path, "rb").read()).hexdigest())
    return path


def check_record(path):
    hits = json.load(open(path, encoding="utf-8"))["hits"]["hits"]
    assert len(hits) == 1, len(hits)
    meta = hits[0]["metadata"]
    assert meta["titles"][0]["title"] == TITLE, meta["titles"]
    names = [a["full_name"].split(",")[0] for a in meta["authors"]]
    assert names == AUTHORS, names
    pub = [p for p in meta["publication_info"] if p.get("journal_title") == "Nature"][0]
    assert (pub["journal_volume"], pub["page_start"], pub["page_end"], pub["year"]) == ("268", "301", "305", 1977)
    print("the title, the twelve authors, the volume and the pages agree with the record of INSPIRE")


def check_numbers():
    pred = float(GAMMA) * TAU_REST
    assert round(pred, 2) == 64.44
    for sign, tau, err in ROWS:
        assert abs(float(tau) - pred) / pred < 2e-3, sign
    tau0 = float(ROWS[1][1]) / float(GAMMA)
    assert abs(tau0 - float(TAU0_MINUS[0])) < float(TAU0_MINUS[1]), tau0
    print("gamma tau = 64.44 us, both mean lives within 2e-3 of it, and 64.368/29.33 = 2.1946 us")


def main():
    check_record(fetch())
    check_numbers()
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", "lifetimes.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["sign", "gamma", "tau_us", "tau_err_us"])
        for sign, tau, err in ROWS:
            w.writerow([sign, GAMMA, tau, err])
    names = ["extract/lifetimes.csv"]
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for n in names:
            f.write(hashlib.sha256(open(os.path.join(HERE, n), "rb").read()).hexdigest() + "  " + n + "\n")
    print("wrote", ", ".join(names), "and SHA256SUMS")


if __name__ == "__main__":
    main()
