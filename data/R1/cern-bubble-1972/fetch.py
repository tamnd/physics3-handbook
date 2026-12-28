"""Fetch the worksheet of the cern-bubble-1972 data set, check it and write the extract.

J. Woithe, R. Schmidt and F. Naumann, "Student worksheet & solutions: Bubble chamber pictures", CERN S'Cool LAB
(2018), https://repository.cern/records/b2ayh-vjz35, under the licence CC BY 4.0. The photographs in it are
copyright CERN and stay out of the repository.

The values are typed from the worksheet:
  the introduction, "Where do the bubble chamber pictures come from?": the pictures were taken in the 2 m bubble
  chamber of CERN on 10 August 1972, with beam protons of 24 GeV/c from the proton synchrotron, a field of 1.7 T out
  of the page, a chamber 2 m long and 60 cm high, and 1150 litres of liquid hydrogen at 26 K;
  the solutions of Activity 3, parts e), f) and g): the radius of the upper blue track (the electron) on the print,
  3.5 mm, the length of the longest visible tracks on the print, 12.5 cm, for the 2 m of the chamber, the real
  radius, about 0.056 m, the momentum, 1.5e-20 kg m/s or 28 MeV/c, and the radius of a beam track, 47 m.

The script downloads the PDF, checks its size and its checksums, and looks for the typed values in the text of the
PDF when the command pdftotext is there. It checks the arithmetic of the solutions: 0.0035 m x 2/0.125 = 0.056 m;
p = e r B = 1.52e-20 kg m/s, which is 28.5 MeV/c with c = 2.998e8 m/s and 28.6 MeV/c with the rounded c = 3e8 m/s of
the worksheet, printed as 28; and r = p/(e B) = 47.1 m for the beam, printed as 47. Then it writes
extract/worksheet.csv and SHA256SUMS.

Run: python3 -I fetch.py  (standard library only). The PDF goes to a cache outside the repository,
$XDG_CACHE_HOME/physics3/cern-bubble-1972.
"""
import csv
import hashlib
import os
import shutil
import subprocess
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "cern-bubble-1972")
NAME = "20180811_JW_Student_worksheet_solutions_Bubble_ chamber_pictures.pdf"
URL = ("https://repository.cern/records/b2ayh-vjz35/files/"
       "20180811_JW_Student_worksheet_solutions_Bubble_%20chamber_pictures.pdf?download=1")
MD5 = "22a42e6cf01f856ebc8920d3c76b1e82"
SHA256 = "f1dfbd529e4f8053a0a7422d6479e84157f2a70542d320552072fd5c1c319ac2"

E = 1.602176634e-19        # C
C = 299792458.0            # m/s

# quantity, value, unit, where in the worksheet
ROWS = [
    ("date", "1972-08-10", "", "introduction"),
    ("chamber_length", 2, "m", "introduction"),
    ("chamber_height", 0.6, "m", "introduction"),
    ("liquid_hydrogen", 1150, "l", "introduction"),
    ("temperature", 26, "K", "introduction"),
    ("field", 1.7, "T", "introduction"),
    ("beam_momentum", 24, "GeV/c", "introduction"),
    ("electron_radius_print", 3.5, "mm", "solutions, Activity 3 e)"),
    ("track_length_print", 12.5, "cm", "solutions, Activity 3 e)"),
    ("electron_radius", 0.056, "m", "solutions, Activity 3 e)"),
    ("electron_momentum_si", 1.5e-20, "kg m/s", "solutions, Activity 3 f)"),
    ("electron_momentum", 28, "MeV/c", "solutions, Activity 3 f)"),
    ("beam_radius", 47, "m", "solutions, Activity 3 g)"),
]
TEXTS = ["10 August 1972", "24 GeV/c", "1.7 Tesla", "1150 litres", "26 K", "60 cm high", "3.5", "12.5", "0.056",
         "1.5", "28", "47"]


def fetch():
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, NAME)
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    data = open(path, "rb").read()
    assert hashlib.md5(data).hexdigest() == MD5, "the md5 of the PDF differs from that of the record"
    assert hashlib.sha256(data).hexdigest() == SHA256, "the sha256 of the PDF differs"
    print("the PDF has", len(data), "bytes, and its md5 and sha256 agree")
    return path


def check_text(path):
    if shutil.which("pdftotext") is None:
        print("no pdftotext: the typed values are checked by eye against the PDF")
        return
    text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, check=True).stdout
    for t in TEXTS:
        assert t in text, t
    print("the text of the PDF holds the typed values:", ", ".join(TEXTS))


def check_numbers():
    v = {r[0]: r[1] for r in ROWS}
    r_real = v["electron_radius_print"] / 1000 * v["chamber_length"] / (v["track_length_print"] / 100)
    assert round(r_real, 3) == v["electron_radius"], r_real
    p_si = E * v["electron_radius"] * v["field"]
    assert abs(round(p_si * 1e20, 1) - v["electron_momentum_si"] * 1e20) < 1e-9, p_si
    p_mev = p_si * C / E / 1e6
    p_mev_ws = 1.6e-19 * v["electron_radius"] * v["field"] * 3e8 / 1.6e-19 / 1e6
    assert round(p_mev, 1) == 28.5 and round(p_mev_ws, 1) == 28.6 and int(p_mev_ws) == v["electron_momentum"]
    r_beam = v["beam_momentum"] * 1e9 / (C * v["field"])
    r_beam_ws = v["beam_momentum"] * 1e9 / (3e8 * v["field"])
    assert round(r_beam, 1) == 47.1 and round(r_beam_ws) == v["beam_radius"], (r_beam, r_beam_ws)
    print(f"r = {r_real:.3f} m, p = {p_si:.3g} kg m/s = {p_mev:.1f} MeV/c ({p_mev_ws:.1f} with c = 3e8 m/s), "
          f"beam r = {r_beam:.2f} m")


def main():
    path = fetch()
    check_text(path)
    check_numbers()
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", "worksheet.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["quantity", "value", "unit", "where"])
        w.writerows(ROWS)
    names = ["extract/worksheet.csv"]
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for n in names:
            f.write(hashlib.sha256(open(os.path.join(HERE, n), "rb").read()).hexdigest() + "  " + n + "\n")
    print("wrote", ", ".join(names), "and SHA256SUMS")


if __name__ == "__main__":
    main()
