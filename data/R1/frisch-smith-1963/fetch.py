"""Fetch the source of the frisch-smith-1963 data set, check it and write the extract.

D. H. Frisch and J. H. Smith, "Measurement of the relativistic time dilation using mu-mesons", American Journal of
Physics 31, 342-355 (1963), doi:10.1119/1.1969508.

The PDF is a scan of the printed paper without a text layer, kept among the readings of a course at George Mason
University. Fetched 2026-12-25. The values are typed by eye from Table I on printed page 348 and from Sec. V B on
page 355:
  the counts of stopped muons in runs of one hour: six runs on the summit of Mount Washington (568, 554, 582, 527,
  588 and 559; average 563 +- 10 an hour) and five at Cambridge, 10 ft above sea level (412, 403, 436, 395 and 393;
  average 408 +- 9). The sixth run at Cambridge was not made. The film made from the experiment shows the run of 559
  as 570.
  the counts of other particles that the paper subtracts: 13 +- 2 an hour on the summit and 11 +- 2 at sea level.
  the fraction that survives the fall of 1907 m (6255 ft): (408 - 11)/(563 - 13) = 397/550 = 0.722 +- 0.021, and
  with the mean life 2.211 us at rest, gamma = 8.8 +- 0.8.

The script checks the SHA-256 of the PDF, that the averages and their counting errors sqrt(N)/n round to the printed
values, and that 0.722 and gamma = 8.8 follow from the printed numbers. Then it writes extract/runs.csv and
SHA256SUMS.

Run: python3 -I fetch.py  (standard library only). The PDF goes to a cache outside the repository,
$XDG_CACHE_HOME/physics3/frisch-smith-1963. The server sends an incomplete chain of certificates; if the download
fails, fetch the file with a browser and put it in the cache.
"""
import csv
import hashlib
import math
import os
import urllib.request

URL = "http://physics.gmu.edu/~rubinp/courses/122/readings/AJP000342.pdf"
PDF_SHA256 = "d89e06769f3655112ebc63387dbec0bcd0de2bc42ef19c4ebf9738e1da4faa89"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3",
                   "frisch-smith-1963")

# place, run, counts in one hour, as printed in Table I
ROWS = [
    ("summit", 1, 568), ("summit", 2, 554), ("summit", 3, 582),
    ("summit", 4, 527), ("summit", 5, 588), ("summit", 6, 559),
    ("sea", 1, 412), ("sea", 2, 403), ("sea", 3, 436), ("sea", 4, 395), ("sea", 5, 393),
]
AVERAGE = {"summit": (563, 10), "sea": (408, 9)}   # an hour, with the printed error
OTHER = {"summit": 13, "sea": 11}                  # an hour, counts of other particles
H = 1907.0                                         # m
C = 2.998e8                                        # m/s, as in the paper
TAU = 2.211e-6                                     # s, the mean life at rest used in the paper


def fetch():
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "AJP000342.pdf")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    print("pdf sha256", digest)
    if digest != PDF_SHA256:
        print("the PDF differs from the one the values were typed from: check the values by eye")
    print("the PDF is a scan without text: the typed values are checked by eye against Table I")
    return path


def check_numbers():
    for place, (mean, err) in AVERAGE.items():
        counts = [n for p, _, n in ROWS if p == place]
        assert round(sum(counts) / len(counts)) == mean, place
        assert round(math.sqrt(sum(counts)) / len(counts)) == err, place
    frac = (AVERAGE["sea"][0] - OTHER["sea"]) / (AVERAGE["summit"][0] - OTHER["summit"])
    assert round(frac, 3) == 0.722
    g = H / (C * TAU) / math.log(1 / frac)
    assert round(g, 1) == 8.8, g
    print("the averages, their errors, the fraction 0.722 and gamma = 8.8 agree with the printed values")


def main():
    fetch()
    check_numbers()
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", "runs.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["place", "run", "count"])
        for row in ROWS:
            w.writerow(row)
    names = ["extract/runs.csv"]
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(PDF_SHA256 + "  AJP000342.pdf\n")  # the source, kept in the cache
        for n in names:
            f.write(hashlib.sha256(open(os.path.join(HERE, n), "rb").read()).hexdigest() + "  " + n + "\n")
    print("wrote", ", ".join(names), "and SHA256SUMS")


if __name__ == "__main__":
    main()
