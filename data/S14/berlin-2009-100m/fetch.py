"""Fetch the results of the men's 100 m final of Berlin 2009 and write the extract that S14 uses.

Source: R. Graubner and E. Nixdorf, Biomechanical Analysis of the Sprint and Hurdles Events at the 2009 IAAF World
Championships in Athletics, New Studies in Athletics 26:1/2 (2011) 19-53. The IAAF published the issue at
https://worldathletics.org/news/news/iaaf-new-studies-in-athletics-issue-122011- ; the script reads a copy of the
article at the URL below. This is the same copy as data/M1/berlin-2009-100m reads.

The script downloads the PDF to a cache outside the repository ($XDG_CACHE_HOME/physics3/berlin-2009-100m), checks
its SHA-256, converts it to text with pdftotext (poppler-utils, -layout), and reads two tables:

- Table 3: the place, the official mark (to 0.01 s) and the reaction time (to 0.001 s) of each finalist;
- Table A: the 10 m split times of the three medallists from the laser systems.

The text of the article (Note on Measurement Accuracy) gives an uncertainty of 0.01 s to 0.02 s for each split
time. The extract uses 0.02 s for the splits.

Run: python fetch.py  (needs pdftotext). It prints the checks and writes extract/finalists.csv and
extract/splits_10m.csv, then SHA256SUMS.
"""
import hashlib
import os
import re
import subprocess
import urllib.request

URL = "http://www.meathathletics.ie/devathletes/pdf/Biomechanics%20of%20Sprints.pdf"
SHA = "1f1b7e4e9cf38fd57de354e68d683411d886358bdb0d96172779ae6704d5da24"
NAME = "graubner-nixdorf-2011.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "berlin-2009-100m")
OUT = os.path.join(HERE, "extract")
U_SPLIT = 0.02  # s, the uncertainty of each split time
NUM = r"(\d+\.\d+)"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def get():
    path = os.path.join(RAW, NAME)
    if not os.path.exists(path):
        with urllib.request.urlopen(URL, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    assert sha(path) == SHA, "the PDF changed: check the tables by hand before you update SHA"
    return path


def section(text, start, end):
    """The text from the line that holds start to the first line after it that holds end."""
    i = text.index(start)
    return text[i:text.index(end, i + len(start))]


def table3(text):
    s = section(text, "Table 3:", "Figure 2:")
    rows = re.findall(r"^\s*(\d)\s+([A-Z][a-z]+ [A-Z][a-z]+) \((\w{3})\)\s+" + NUM + r"[^\d]+" + NUM + r"\s+(\d)\s*$",
                      s, re.M)
    assert len(rows) == 8, rows
    return [(int(p), n, c, float(m), float(r)) for p, n, c, m, r, _ in rows]


def table_a(text):
    s = section(text, "Table A:", "Table B:")
    rows = re.findall(r"^\s*([A-Z][a-z]+)\s+" + r"\s+".join([NUM] * 10) + r"\s*$", s, re.M)
    assert len(rows) == 3, rows
    return {r[0]: [float(x) for x in r[1:]] for r in rows}


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    pdf = get()
    text = subprocess.run(["pdftotext", "-layout", pdf, "-"], check=True, capture_output=True, text=True).stdout
    final = table3(text)
    t10 = table_a(text)
    mark = {n.split()[-1]: m for _, n, _, m, _ in final}
    rt = {n.split()[-1]: r for _, n, _, _, r in final}
    # Checks: the places run 1 to 8 with the marks in order; the 100 m split of Table A is the official mark; the
    # splits grow; every reaction time is between 0.1 s and 0.2 s.
    assert [f[0] for f in final] == list(range(1, 9))
    assert all(final[k][3] <= final[k + 1][3] for k in range(7))
    assert all(0.1 < f[4] < 0.2 for f in final)
    for a, row in t10.items():
        assert abs(row[-1] - mark[a]) < 1e-9, a
        assert all(row[k] < row[k + 1] for k in range(9)), a
        print(f"{a:8s} RT {rt[a]:.3f} s  t10 {row[0]:.2f} s  t100 {row[-1]:.2f} s")
    with open(os.path.join(OUT, "finalists.csv"), "w") as f:
        f.write("place,athlete,country,mark_s,reaction_s\n")
        for p, n, c, m, r in final:
            f.write(f"{p},{n},{c},{m:.2f},{r:.3f}\n")
    with open(os.path.join(OUT, "splits_10m.csv"), "w") as f:
        f.write("athlete,reaction_s," + ",".join(f"t{d}_s" for d in range(10, 101, 10)) + "\n")
        for _, n, _, _, _ in final:
            a = n.split()[-1]
            if a in t10:
                f.write(f"{a},{rt[a]:.3f}," + ",".join(f"{x:.2f}" for x in t10[a]) + "\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{SHA}  raw/{NAME}\n")
        for nm in ("finalists.csv", "splits_10m.csv"):
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
