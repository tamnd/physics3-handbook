"""Fetch the scan of Two New Sciences (Crew and de Salvio, 1914) and check the range table that S15 uses.

Source: Galileo Galilei, Dialogues Concerning Two New Sciences, translated by Henry Crew and Alfonso de Salvio
(Macmillan, New York, 1914), the Fourth Day, "The motion of projectiles", pages 275 to 285. The book is in the
public domain. The scan is the copy of the University of Toronto on the Internet Archive, item
dialoguesconcern00galiuoft; its PDF has a text layer from OCR.

The numbers of the extract were typed by hand from page images of the scan (pdftoppm at 300 dpi) on 23 December 2026,
because the OCR text of the two pages of the table is out of order:

- extract/range_table.csv: the table "Amplitudes of semi-parabolas described with the same initial speed" (pages 284
  and 285; page [304] of the National Edition). Each row gives an angle of elevation, the other angle with the same
  amplitude (90 degrees minus the first), and the amplitude, on a scale where 45 degrees gives 10000 (page 282);
- extract/pages.csv: the printed page and the page of the PDF of each passage: the greatest amplitude at 45 degrees
  (page 275), equal amplitudes for angles that differ from 45 degrees by equal amounts (page 276), the scale of 10000
  (page 282) and the worked case at 50 degrees (page 283).

The script downloads the PDF to a cache outside the repository ($XDG_CACHE_HOME/physics3/galileo-1638-range-table),
checks its SHA-256, converts each page of the list to text with pdftotext (poppler-utils), and checks that the words
of each passage are on that page of the PDF and that the printed page number heads the page (all but one page, as the
OCR misreads 285). On the two pages of the table it counts the amplitudes of the extract that the OCR also reads as
whole numbers. Then it checks the extract: the angles run from 45 to 89 degrees, each pair adds to 90 degrees, the
amplitudes fall as the angle grows, and each amplitude is within 3 of 10000 sin(2 theta), rounded.

Run: python fetch.py  (needs pdftotext). It prints the checks and writes SHA256SUMS.
"""
import csv
import hashlib
import math
import os
import re
import subprocess
import urllib.request

URL = "https://archive.org/download/dialoguesconcern00galiuoft/dialoguesconcern00galiuoft.pdf"
SHA = "aa505592518249579b88878757c8419a5ebed3fdc18a86ab8baacfecb098b564"
NAME = "dialoguesconcern00galiuoft.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3",
                   "galileo-1638-range-table")
OUT = os.path.join(HERE, "extract")
EXTRACT = ("range_table.csv", "pages.csv")
USER_AGENT = "Mozilla/5.0 (data check)"

# The words to find on each printed page.
WORDS = {
    275: [r"COROLLARY", r"maximum\s+range", r"elevation\s+is\s+45"],
    276: [r"sixth\s+point\s+of\s+the\s+quad", r"exceed\s+or\s+fall\s+short\s+of\s+45.\s+by\s+equal\s+amounts\s+have\s+equal",
          r"THEOREM.\s+PROPOSITION\s+VIII"],
    282: [r"assume\s+10000\s+as\s+the", r"greatest\s+amplitude", r"table\s+of\s+tangents"],
    283: [r"tangent\s+is\s+11918", r"value\s+9848", r"19696\s+and\s+20000", r"elevation\s+is\s+40"],
    284: [r"Amplitudes\s+of\s+semi-parabolas", r"described\s+with\s+the\s+same\s+in-", r"Elevation"],
    285: [r"Amplitudes\s+of\s+semi-parabolas", r"FOURTH\s+DAY", r"Elevation"],
}


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def get():
    path = os.path.join(RAW, NAME)
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=600) as r, open(path, "wb") as f:
            f.write(r.read())
    assert sha(path) == SHA, "the PDF changed: check the pages by hand before you update SHA"
    return path


def page_text(pdf, n):
    return subprocess.run(["pdftotext", "-layout", "-f", str(n), "-l", str(n), pdf, "-"], check=True,
                          capture_output=True, text=True).stdout


def table(name):
    with open(os.path.join(OUT, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    pdf = get()
    pages = {int(r["printed_page"]): int(r["pdf_page"]) for r in table("pages.csv")}
    assert sorted(pages) == sorted(WORDS)
    # The scan has 34 pages before page 1 of the text.
    assert {n - printed for printed, n in pages.items()} == {34}
    rows = table("range_table.csv")
    seen, texts = 0, {}
    for printed, n in sorted(pages.items()):
        text = page_text(pdf, n)
        texts[printed] = text
        head = " ".join(text.split()[:8])
        seen += bool(re.search(rf"\b{printed}\b", head))
        for w in WORDS[printed]:
            assert re.search(w, text), (printed, w)
        print(f"page {printed} (page {n} of the PDF, head: {head[:40]}): {len(WORDS[printed])} passages found")
    assert seen >= len(pages) - 1, seen
    # The amplitudes of the extract that the OCR of their page also reads as whole numbers.
    found = 0
    for r in rows:
        a = r["amplitude"]
        found += bool(re.search(rf"(?<![\d.]){a}(?![\d.])", texts[int(r["printed_page"])]))
    print(f"OCR of pages 284 and 285: {found} of {len(rows)} amplitudes read as whole numbers")
    assert found >= 25, found
    # The extract itself.
    th = [int(r["elevation_deg"]) for r in rows]
    amp = [int(r["amplitude"]) for r in rows]
    assert th == list(range(45, 90)), th
    assert all(int(r["elevation_deg"]) + int(r["other_elevation_deg"]) == 90 for r in rows)
    assert all(int(r["printed_page"]) == (284 if t < 70 else 285) for t, r in zip(th, rows, strict=True))
    assert amp[0] == 10000 and all(a > b for a, b in zip(amp, amp[1:]))
    diff = [a - round(10000 * math.sin(math.radians(2 * t))) for t, a in zip(th, amp, strict=True)]
    assert max(abs(d) for d in diff) <= 3, diff
    print(f"against 10000 sin 2 theta: {diff.count(0)} of {len(rows)} the same, largest difference "
          f"{max(diff, key=abs)} at {th[diff.index(max(diff, key=abs))]} degrees")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{SHA}  raw/{NAME}\n")
        for nm in EXTRACT:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
