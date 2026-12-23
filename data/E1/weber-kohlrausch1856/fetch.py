"""Fetch the source of the weber-kohlrausch1856 data set, check it and write the extract.

W. Weber and R. Kohlrausch, "Ueber die Elektricitaetsmenge, welche bei galvanischen Stroemen durch den Querschnitt
der Kette fliesst", Annalen der Physik und Chemie 99, 10-25 (1856), doi:10.1002/andp.18561750903.

The extract is typed from the English translation by Susan P. Johnson, edited by Laurence Hecht, printed as the
appendix of A. K. T. Assis, "On the first electromagnetic measurement of the velocity of light by Wilhelm Weber and
Rudolf Kohlrausch", in F. Bevilacqua and E. A. Giannetto (eds.), Volta and the History of Electricity (Pavia and
Milano, 2003), pp. 267-286. The author puts the PDF on his page at the University of Campinas. Fetched 2026-12-20.

The paper gives five experiments (printed pages 292 to 294 of the book):
  E      the charge of the Leyden jar that flows through the galvanometer, in the electrostatic unit of the
         millimetre, milligram and second (two equal small charges 1 mm apart repel with the unit of force,
         1 mg mm/s^2);
  s      the first swing of the needle, in divisions of the scale;
  phi    the same swing as an angle in radians;
  tau    the time for which a current of 1 in the magnetic unit must flow through the same coil to give the same
         swing, tau = A phi with A = 0.020915 s;
  E/2tau the charge of one sign that a current of 1 in the magnetic unit carries through a cross-section in 1 s,
         in mm/s. The mean of the five is 155370e6.
In the picture of the time, positive charge flows one way and an equal negative charge the other way, so the whole
charge per second in a unit current is E/tau, twice the printed number: 310740e6 mm/s, or 3.1074e8 m/s.

The script checks that each typed value is in the text of the PDF (with pdftotext, if it is installed), that
tau = A phi to the printed digits, that E/(2 tau) agrees with the printed value to 0.1 percent, and that the mean of
the printed values is 155370e6. Then it writes extract/runs.csv and SHA256SUMS.

Run: python3 -I fetch.py  (standard library only). The PDF goes to a cache outside the repository,
$XDG_CACHE_HOME/physics3/weber-kohlrausch1856.
"""
import csv
import hashlib
import os
import shutil
import subprocess
import urllib.request

URL = "https://www.ifi.unicamp.br/~assis/Weber-Kohlrausch(2003).pdf"
PDF_SHA256 = "6e5c646aaf7d71c973dd7b0f3fd56f6acda7391c544a7110aa9e2db433d0276b"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3",
                   "weber-kohlrausch1856")
A = 0.020915  # s, the constant of the galvanometer, tau = A phi

# run, E, s, phi, tau (s), E/(2 tau) in units of 1e6 mm/s, as printed
ROWS = [
    (1, "36060000", "73.5", "0.0057087", "0.0001194", "151000"),
    (2, "41940000", "80.0", "0.0062136", "0.0001300", "161300"),
    (3, "49700000", "96.5", "0.0074952", "0.0001568", "158500"),
    (4, "44350000", "91.1", "0.0070757", "0.0001480", "149800"),
    (5, "49660000", "97.8", "0.0075962", "0.0001589", "156250"),
]
MEAN = 155370  # 1e6 mm/s, as printed


def fetch():
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "Weber-Kohlrausch(2003).pdf")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    print("pdf sha256", digest)
    if digest != PDF_SHA256:
        print("the PDF differs from the one the values were typed from: check the values by eye")
    return path


def check_text(path):
    if not shutil.which("pdftotext"):
        print("pdftotext not found: the typed values are not checked against the PDF")
        return
    text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True).stdout
    for row in ROWS:
        for value in row[1:]:
            assert value in text, value
    assert "155370" in text and "0.020915" in text
    print("all", 5 * len(ROWS), "typed values are in the text of the PDF")


def check_numbers():
    for run, e, _, phi, tau, ratio in ROWS:
        assert abs(A * float(phi) - float(tau)) < 6e-8, (run, A * float(phi), tau)
        r = float(e) / (2 * float(tau)) / 1e6
        assert abs(r / float(ratio) - 1) < 1e-3, (run, r, ratio)
    assert round(sum(float(r[5]) for r in ROWS) / len(ROWS)) == MEAN
    print("tau = A phi, E/(2 tau) and the mean agree with the printed values")


def main():
    check_text(fetch())
    check_numbers()
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", "runs.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["run", "E_esu_mm_mg", "s_divisions", "phi_rad", "tau_s", "E_over_2tau_1e6_mm_per_s"])
        for row in ROWS:
            w.writerow(row)
    names = ["extract/runs.csv"]
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(PDF_SHA256 + "  Weber-Kohlrausch(2003).pdf\n")  # the source, kept in the cache
        for n in names:
            f.write(hashlib.sha256(open(os.path.join(HERE, n), "rb").read()).hexdigest() + "  " + n + "\n")
    print("wrote", ", ".join(names), "and SHA256SUMS")


if __name__ == "__main__":
    main()
