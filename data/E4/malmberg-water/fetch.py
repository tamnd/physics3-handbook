"""Fetch the paper on the dielectric constant of water from 0 to 100 C and write the extract.

Source: C. G. Malmberg and A. A. Maryott, "Dielectric constant of water from 0 to 100 C", Journal of Research of the
National Bureau of Standards 56 (1956) 1-8, Research Paper 2641, doi 10.6028/jres.056.001. A work of the United States
government, in the public domain. Fetched on 2026-12-29.

The authors measured the static dielectric constant (relative permittivity) of water with a capacitance-conductance
bridge at frequencies below 100 kc/s, at 5-degree intervals from 0.1 C to 99 C, to better than 0.1 percent. The data
fit their equation (5)

    eps = 87.740 - 0.40008 t + 9.398e-4 t^2 - 1.410e-6 t^3,

with t the temperature in degrees Celsius, to a largest deviation of 0.01 unit. Equation (5) on page 5 prints the
linear coefficient as 0.4008, but the abstract prints 0.40008, and only 0.40008 gives the values of Table 2 (55.720 at
100 C, against 55.648 with 0.4008) and the slope 0.4001 at 0 C: 0.4008 is a misprint. The paper also gives the
alternative relation (6)

    log10 eps = 1.94315 - 0.0019720 t,

which fits the data to 0.02 unit. The paper puts the over-all accuracy of the tabulated values at 0.05 unit or better.

Processing: Table 2 (page 6) is typed below from the PDF. The PDF is a scan with an OCR text layer; the script checks
that each typed row appears in that text (pdftotext, if it is installed) once the spaces are removed and three OCR
misreadings, listed in OCR_FIXES and checked by eye against the page image, are corrected. It then writes
  extract/water.csv  the rows of Table 2: t (C); eps from eq (5); eps eq (5) minus eps observed; eps observed, which is
                     the difference of the two (the rows 0 and 100 C were not measured, so have no observed value);
                     -d eps/dt (per C); -(1/eps) d eps/dt (in units of 1e-3 per C); empty where the table is blank;
  extract/fit.csv    the coefficients of eq (5) (eps as a cubic in t) and of eq (6) (log10 eps as a line in t).
It checks the fits against the table and prints the largest difference in each case. The column of differences in
Table 2 is at most 0.009, within the 0.01 unit the paper states. Eq (5) with the coefficients as printed gives the eq (5)
column only to 0.0021 (at 99 C; the table was evidently computed with more digits or by hand), so it gives the
observed values to 0.0101 rather than 0.01; the script asks for 0.0025 on the eq (5) column, 0.0125 on the observed
values, and for the slope columns one unit in their last digit beyond rounding. Eq (6) gives the observed values to
0.02 unit, as the paper says. All are well inside the stated accuracy of 0.05 unit.
The PDF goes to a cache outside the repository ($XDG_CACHE_HOME/physics3/malmberg-water).

Run: python fetch.py  (standard library only). It prints the checks and writes the extract, then SHA256SUMS (of the
extract only).
"""
import csv
import hashlib
import os
import re
import shutil
import subprocess
import urllib.request

URL = "https://nvlpubs.nist.gov/nistpubs/jres/56/jresv56n1p1_A1b.pdf"
PDF_SHA256 = "c3e1038e0b635fd802352ee00c2f310b36f659a00efcbeff029e341a77b97ccb"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "malmberg-water")
OUT = os.path.join(HERE, "extract")

# Table 2, as printed: t (C), eps eq (5), eps eq (5) - eps obs, -d eps/dt, -(1/eps) d eps/dt (1e-3 per C);
# "" where the table has a dash
TABLE2 = [
    ("0", "87.740", "", "0.4001", "4.560"),
    ("0.1", "87.700", "+0.004", "", ""),
    ("5", "85.763", "-.001", ".3908", "4.557"),
    ("10", "83.832", "-.002", ".3817", "4.553"),
    ("15", "81.946", "-.004", ".3729", "4.550"),
    ("20", "80.103", "+.003", ".3642", "4.547"),
    ("25", "78.304", "+.003", ".3557", "4.543"),
    ("30", "76.546", "+.006", ".3475", "4.539"),
    ("35", "74.828", "-.004", ".3395", "4.537"),
    ("40", "73.151", "+.002", ".3317", "4.534"),
    ("45", "71.512", "+.004", ".3241", "4.532"),
    ("50", "69.910", "-.007", ".3167", "4.530"),
    ("55", "68.345", ".000", ".3095", "4.529"),
    ("60", "66.815", "-.005", ".3025", "4.528"),
    ("65", "65.319", "+.002", ".2958", "4.528"),
    ("70", "63.857", "-.002", ".2892", "4.529"),
    ("75", "62.427", "+.009", ".2829", "4.531"),
    ("80", "61.027", "+.008", ".2768", "4.535"),
    ("85", "59.659", "+.001", ".2709", "4.541"),
    ("90", "58.319", "+.005", ".2652", "4.547"),
    ("95", "57.007", "-.001", ".2597", "4.555"),
    ("99", "55.977", "-.008", "", ""),
    ("100", "55.720", "", ".2544", "4.566"),
]
# Misreadings of the OCR text layer of Table 2 (spaces removed), checked against the page image
OCR_FIXES = [("8;;59.659", "8559.659"), (".27094.54J", ".27094.541"), (".347.04.539", ".34754.539")]
# Eq (5): eps = sum of a_n t^n; eq (6): log10 eps = b0 + b1 t
EQ5 = [("0", "87.740"), ("1", "-0.40008"), ("2", "9.398e-4"), ("3", "-1.410e-6")]
EQ6 = [("0", "1.94315"), ("1", "-0.0019720")]
A = [float(c) for _, c in EQ5]
B = [float(c) for _, c in EQ6]


def eps5(t):
    return sum(a * t ** n for n, a in enumerate(A))


def deps5(t):
    return sum(n * a * t ** (n - 1) for n, a in enumerate(A) if n)


def eps6(t):
    return 10 ** (B[0] + B[1] * t)


def num(s):
    return float(s) if s else None


def fetch():
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "jresv56n1p1_A1b.pdf")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    print("pdf sha256", h, "(as fetched on 2026-12-29)" if h == PDF_SHA256 else "(differs from 2026-12-29)")
    return path


def check_text(path):
    if not shutil.which("pdftotext"):
        print("pdftotext not found: the typed rows are not checked against the PDF")
        return
    text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True).stdout
    lines = [re.sub(r"-{3,}", "", re.sub(r"\s+", "", line)) for line in text.splitlines()]
    for bad, good in OCR_FIXES:
        assert sum(bad in line for line in lines) == 1, bad
        lines = [line.replace(bad, good) for line in lines]
    for row in TABLE2:
        want = "".join(row)
        assert any(line.startswith(want) for line in lines), (row, want)
    # the abstract has eq (5) with 0.40008 (the text of eq (5) on page 5 is not in the OCR layer); eq (6) reads
    # "].94315" for 1.94315
    for s in ["87.740-0.40008", "9.398(10-4)", "1.410(10-6)", ".94315-0.0019720t"]:
        assert any(s in line for line in lines), s
    print("the", len(TABLE2), "rows of Table 2 and the coefficients match the text of the PDF")


def main():
    check_text(fetch())
    rows = [(num(t), num(e), num(d), num(s), num(c)) for t, e, d, s, c in TABLE2]
    d_eq5 = max(abs(eps5(t) - e) for t, e, _, _, _ in rows)
    d_slope = max(abs(-deps5(t) - s) for t, _, _, s, _ in rows if s is not None)
    d_coef = max(abs(-deps5(t) / eps5(t) * 1e3 - c) for t, _, _, _, c in rows if c is not None)
    obs = [(t, e - d) for t, e, d, _, _ in rows if d is not None]
    d_obs = max(abs(eps5(t) - o) for t, o in obs)
    d_obs6 = max(abs(eps6(t) - o) for t, o in obs)
    print("eq (5): eps = " + " + ".join(f"({c}) t^{n}" for n, c in EQ5))
    print("eq (6): log10 eps = " + " + ".join(f"({c}) t^{n}" for n, c in EQ6))
    print(f"largest difference, eq (5) and its column in Table 2:     {d_eq5:.4f}  (table to 0.001)")
    print(f"largest difference, eq (5) and -d eps/dt:                 {d_slope:.5f} (rounding 0.00005)")
    print(f"largest difference, eq (5) and -(1/eps) d eps/dt (1e-3):  {d_coef:.4f}  (rounding 0.0005)")
    print(f"largest difference, eq (5) and the {len(obs)} observed values:    {d_obs:.4f}  (paper: 0.01)")
    print(f"largest difference, eq (6) and the {len(obs)} observed values:    {d_obs6:.4f}  (paper: 0.02)")
    d_col = max(abs(d) for _, _, d, _, _ in rows if d is not None)
    print(f"largest entry of the column eps eq (5) - eps obs:         {d_col:.4f}  (paper: 0.01)")
    assert d_col <= 0.01 + 1e-9 and d_obs6 <= 0.02 + 1e-9
    assert d_eq5 <= 0.0025 and d_obs <= 0.0125 and d_slope <= 0.00015 and d_coef <= 0.0015
    for t in (0, 20, 25, 50, 100):
        e = next(float(r[1]) for r in TABLE2 if float(r[0]) == t)
        print(f"t = {t:3d} C: eps {e:.3f} in Table 2, {eps5(t):.4f} from eq (5)")
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "water.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["t_C", "eps_eq5", "eps_eq5_minus_obs", "eps_obs", "minus_deps_dt_per_C",
                    "minus_dlneps_dt_1e-3_per_C"])
        for (t, e, d, s, c), raw in zip(rows, TABLE2):
            w.writerow([raw[0], raw[1], f"{d:.3f}" if d is not None else "",
                        f"{e - d:.3f}" if d is not None else "", f"{s:.4f}" if s is not None else "", raw[4]])
    with open(os.path.join(OUT, "fit.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["equation", "quantity", "power_of_t", "coefficient"])
        for n, c in EQ5:
            w.writerow(["5", "eps", n, c])
        for n, c in EQ6:
            w.writerow(["6", "log10_eps", n, c])
    names = ["extract/fit.csv", "extract/water.csv"]
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for n in names:
            f.write(hashlib.sha256(open(os.path.join(HERE, n), "rb").read()).hexdigest() + "  " + n + "\n")
    print("wrote", ", ".join(names), "and SHA256SUMS")


if __name__ == "__main__":
    main()
