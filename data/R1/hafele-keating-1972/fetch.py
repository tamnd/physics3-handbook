"""Fetch the records of the hafele-keating-1972 data set, check them and write the extract.

J. C. Hafele and R. E. Keating, "Around-the-World Atomic Clocks: Predicted Relativistic Time Gains", Science 177,
166-168 (1972), doi:10.1126/science.177.4044.166, and "Around-the-World Atomic Clocks: Observed Relativistic Time
Gains", Science 177, 168-170 (1972), doi:10.1126/science.177.4044.168.

The values are typed from the two papers:
  Table 1 of the first paper, the predicted time gained by the flown clocks, in ns, for gravity, for speed (the
  kinematic term) and their sum, east and west, each with its error;
  Table 1 of the second paper, the time gained by each of the four caesium clocks, by serial number, east and west,
  in ns, and the mean with its standard deviation as printed, -59 +- 10 and 273 +- 7.
The publisher does not serve the pages to scripts, so the script fetches the records of the two papers from Crossref,
whose metadata are free to reuse, and checks the titles, the authors, the volume and the pages. The typed values are
checked by eye against the tables.

The script also checks the arithmetic: the predicted sums -40 = 144 - 184 and 275 = 179 + 96, their errors as the
root of the sum of squares, 23 and 21 ns, and the means of the four clocks, -59.25 and 273.25 ns, which round to the
printed -59 and 273. Then it writes extract/clocks.csv, extract/predicted.csv and SHA256SUMS.

Run: python3 -I fetch.py  (standard library only). The records go to a cache outside the repository,
$XDG_CACHE_HOME/physics3/hafele-keating-1972.
"""
import csv
import hashlib
import json
import math
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3",
                   "hafele-keating-1972")
PAPERS = [
    ("10.1126/science.177.4044.166", "Around-the-World Atomic Clocks: Predicted Relativistic Time Gains", "166-168"),
    ("10.1126/science.177.4044.168", "Around-the-World Atomic Clocks: Observed Relativistic Time Gains", "168-170"),
]
AUTHORS = ["Hafele", "Keating"]

# part, east (ns), error east, west (ns), error west: Table 1 of the first paper
PREDICTED = [
    ("gravity", 144, 14, 179, 18),
    ("speed", -184, 18, 96, 10),
    ("sum", -40, 23, 275, 21),
]
# serial number of the clock, east (ns), west (ns): Table 1 of the second paper
CLOCKS = [
    ("120", -57, 277),
    ("361", -74, 284),
    ("408", -55, 266),
    ("447", -51, 266),
]
MEAN = ((-59, 10), (273, 7))       # the mean and the standard deviation as printed, east and west


def fetch(doi):
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, doi.split("/")[-1] + ".json")
    if not os.path.exists(path):
        req = urllib.request.Request("https://api.crossref.org/works/" + doi,
                                     headers={"User-Agent": "Mozilla/5.0 (data check)", "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    print(doi, "record sha256", hashlib.sha256(open(path, "rb").read()).hexdigest())
    return path


def check_record(path, title, pages):
    meta = json.load(open(path, encoding="utf-8"))["message"]
    assert meta["title"][0] == title, meta["title"]
    assert [a["family"] for a in meta["author"]] == AUTHORS, meta["author"]
    assert (meta["volume"], meta["issue"], meta["page"]) == ("177", "4044", pages), meta["page"]
    assert meta["issued"]["date-parts"][0][0] == 1972
    print("the title, the authors, the volume and the pages agree with the record of Crossref:", pages)


def check_numbers():
    g, s, t = PREDICTED
    for i in (1, 3):
        assert g[i] + s[i] == t[i], (g, s, t)
        assert round(math.hypot(g[i + 1], s[i + 1])) == t[i + 1], (g, s, t)
    for j, (m, _) in zip((1, 2), MEAN):
        mean = sum(c[j] for c in CLOCKS) / len(CLOCKS)
        assert round(mean) == m, mean
    print("the predicted sums -40 and 275 ns with errors 23 and 21 ns, and the means -59.25 and 273.25 ns")


def main():
    for doi, title, pages in PAPERS:
        check_record(fetch(doi), title, pages)
    check_numbers()
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", "predicted.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["part", "east_ns", "east_err_ns", "west_ns", "west_err_ns"])
        w.writerows(PREDICTED)
    with open(os.path.join(HERE, "extract", "clocks.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["clock", "east_ns", "west_ns"])
        w.writerows(CLOCKS)
    names = ["extract/clocks.csv", "extract/predicted.csv"]
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for n in names:
            f.write(hashlib.sha256(open(os.path.join(HERE, n), "rb").read()).hexdigest() + "  " + n + "\n")
    print("wrote", ", ".join(names), "and SHA256SUMS")


if __name__ == "__main__":
    main()
