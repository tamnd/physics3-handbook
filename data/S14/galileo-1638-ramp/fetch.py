"""Fetch the scan of Two New Sciences (Crew and de Salvio, 1914) and check the extract that S14 uses.

Source: Galileo Galilei, Dialogues Concerning Two New Sciences, translated by Henry Crew and Alfonso de Salvio
(Macmillan, New York, 1914), the Third Day, "Naturally accelerated motion", pages 174 to 179. The book is in the
public domain. The scan is the copy of the University of Toronto on the Internet Archive, item
dialoguesconcern00galiuoft; its PDF has a text layer from OCR.

The numbers of the extract were typed once by hand from the scan, on 22 December 2026:

- extract/odd_numbers.csv: Corollary I of Theorem II (page 175): in equal intervals of time from the start, the
  distances are as the odd numbers 1, 3, 5, 7, so the distances from the start are as 1, 4, 9, 16, the squares of
  the times (Theorem II, page 174, and page 177);
- extract/inclined_plane.csv: the experiment with the board (pages 178 and 179): a board about 12 cubits long and
  half a cubit wide, one end raised one or two cubits, a ball rolled over a quarter of the length in half the time,
  two timings never more than a tenth of a pulse beat apart, the trial repeated "a full hundred times";
- extract/pages.csv: the printed page and the page of the PDF of each passage.

The script downloads the PDF to a cache outside the repository ($XDG_CACHE_HOME/physics3/galileo-1638-ramp), checks
its SHA-256, converts each page of the list to text with pdftotext (poppler-utils), and checks that the words of
each passage are on that page of the PDF, and that the printed page number heads the page (all but one page, as the
OCR misreads 177). It prints the page of each passage.

Run: python fetch.py  (needs pdftotext). It prints the checks and writes SHA256SUMS.
"""
import csv
import hashlib
import os
import re
import subprocess
import urllib.request

URL = "https://archive.org/download/dialoguesconcern00galiuoft/dialoguesconcern00galiuoft.pdf"
SHA = "aa505592518249579b88878757c8419a5ebed3fdc18a86ab8baacfecb098b564"
NAME = "dialoguesconcern00galiuoft.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "galileo-1638-ramp")
OUT = os.path.join(HERE, "extract")
EXTRACT = ("odd_numbers.csv", "inclined_plane.csv", "pages.csv")

# The words to find on each printed page (the OCR reads the digit 1 of "1, 3, 5, 7" as the letter I).
WORDS = {
    174: [r"squares\s+of\s+the\s+time", r"THEOREM\s+II,\s+PROPOSITION\s+II"],
    175: [r"COROLLARY\s+I\b", r"series\s+of\s+odd\s+numbers,\s+[1I],\s+3,\s+5,\s+7"],
    177: [r"in\s+double\s+time\s+will\s+be\s+quadruple", r"in\s+triple\s+time,\s+the\s+space\s+is\s+nine\s+times"],
    178: [r"about\s+12\s+cubits", r"half\s+a\s+cubit\s+wide", r"bronze\s+ball"],
    179: [r"one\s+or\s+two\s+cubits", r"one-tenth\s+of\s+a\s+pulse-beat", r"one-quarter\s+the\s+length",
          r"one-half\s+of\s+the\s+former", r"full\s+hundred\s+times",
          r"spaces\s+traversed\s+were\s+to\s+each\s+other\s+as\s+the\s+squares", r"all\s+inclinations"],
}


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def get():
    path = os.path.join(RAW, NAME)
    if not os.path.exists(path):
        with urllib.request.urlopen(URL, timeout=600) as r, open(path, "wb") as f:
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
    # The scan has 34 pages before page 1 of the text. The OCR misreads some page numbers (177 as "17?"), so the
    # printed number must be in the head of most of the pages, not of all.
    assert {n - printed for printed, n in pages.items()} == {34}
    seen = 0
    for printed, n in sorted(pages.items()):
        text = page_text(pdf, n)
        head = " ".join(text.split()[:8])
        seen += bool(re.search(rf"\b{printed}\b", head))
        for w in WORDS[printed]:
            assert re.search(w, text), (printed, w)
        print(f"page {printed} (page {n} of the PDF, head: {head[:40]}): {len(WORDS[printed])} passages found")
    assert seen >= len(pages) - 1, seen
    odd = table("odd_numbers.csv")
    total = 0
    for r in odd:
        k, d = int(r["interval"]), int(r["distance_in_interval"])
        total += d
        assert d == 2 * k - 1 and int(r["total_distance"]) == total == k * k == int(r["time_squared"]), r
    plane = {r["quantity"]: float(r["value"]) for r in table("inclined_plane.csv")}
    assert plane["fraction_of_length_rolled"] == plane["fraction_of_time_taken"] ** 2
    print("odd numbers", [int(r["distance_in_interval"]) for r in odd], "totals", [int(r["total_distance"]) for r in odd])
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{SHA}  raw/{NAME}\n")
        for nm in EXTRACT:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
