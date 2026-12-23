"""Write the extract of the NIST StRD linear least-squares data set Norris, and check it.

Source: NIST Information Technology Laboratory, Statistical Reference Datasets (StRD), Linear Least Squares
Regression, data set Norris (J. Norris, NIST, "Calibration of Ozone Monitors"), the file
https://www.itl.nist.gov/div898/strd/lls/data/LINKS/DATA/Norris.dat, read on 2026-12-22. It holds 36 observed pairs
(x, y) and the certified results of the fit of the straight line y = B0 + B1*x + e by least squares: the two
parameters with their standard deviations, the residual standard deviation, R-squared and the analysis of variance.
NIST computed the certified values in 500-digit arithmetic and prints them rounded to 15 significant digits, so a
correct program for the straight-line fit must give them back to every printed digit (NIST rates Norris of "lower
level of difficulty").

The file prints each pair as "y x", the response first. The extract keeps the 36 pairs in the order of the file and
as printed, with the columns x and y, and the certified values as printed. The checks fit the line again in exact
rational arithmetic and compare every certified number.

Run: python fetch.py             downloads the file, checks its SHA-256 sum, writes extract/norris.csv and
                                 extract/certified.json, then SHA256SUMS
     python fetch.py --check     checks the extract against SHA256SUMS and refits the line; writes nothing and
                                 needs no network
     python fetch.py --compare   downloads the file again and compares its numbers with the extract
The script needs only the Python standard library.
"""
import csv
import hashlib
import io
import json
import os
import re
import sys
import urllib.request
from fractions import Fraction
from decimal import Decimal, getcontext

getcontext().prec = 50
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("norris.csv", "certified.json")
URL = "https://www.itl.nist.gov/div898/strd/lls/data/LINKS/DATA/Norris.dat"
SOURCE_SHA256 = "5ab6906c68a9c4b2eb1661c0cd7d2a09f5a469a6d4e05b6b691f190f5f7b944f"
READ_ON = "2026-12-22"
NUM = r"-?[0-9]+\.[0-9]+(?:E[-+]?[0-9]+)?"


def download():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def parse(raw):
    """The data and the certified values of the file. Fails if the layout is not the one of Norris.dat."""
    text = raw.decode("ascii").replace("\r\n", "\n")
    lines = text.split("\n")
    assert "Dataset Name:  Norris (Norris.dat)" in text
    assert re.search(r"Data\s+\(lines 61 to 96\)", text)

    def one(pattern):
        m = re.findall(pattern, text, flags=re.M)
        assert len(m) == 1, pattern
        return m[0]

    b0, sb0 = one(rf"^\s+B0\s+({NUM})\s+({NUM})\s*$")
    b1, sb1 = one(rf"^\s+B1\s+({NUM})\s+({NUM})\s*$")
    cert = {
        "B0": b0, "u_B0": sb0, "B1": b1, "u_B1": sb1,
        "residual_standard_deviation": one(rf"^\s+Standard Deviation\s+({NUM})\s*$"),
        "R_squared": one(rf"^\s+R-Squared\s+({NUM})\s*$"),
    }
    reg = one(rf"^Regression\s+([0-9]+)\s+({NUM})\s+({NUM})\s+({NUM})\s*$")
    res = one(rf"^Residual\s+([0-9]+)\s+({NUM})\s+({NUM})\s*$")
    cert["anova"] = {
        "regression": {"degrees_of_freedom": int(reg[0]), "sum_of_squares": reg[1], "mean_square": reg[2],
                       "F_statistic": reg[3]},
        "residual": {"degrees_of_freedom": int(res[0]), "sum_of_squares": res[1], "mean_square": res[2]},
    }
    head = [i for i, s in enumerate(lines) if re.fullmatch(r"Data:\s+y\s+x\s*", s)]
    assert head == [59], head  # line 60 of the file; the data are lines 61 to 96
    pairs = []
    for s in lines[60:96]:
        m = re.fullmatch(rf"\s*({NUM})\s+({NUM})\s*", s)
        assert m, s
        pairs.append((m.group(2), m.group(1)))  # (x, y) as printed; the file prints y first
    assert all(not s.strip() for s in lines[96:]), "text after the data"
    assert len(pairs) == 36
    return pairs, cert


def fit(pairs):
    """The least-squares line in exact rationals: B0, B1, their variances and covariance, s^2, R^2, the sums."""
    x = [Fraction(a) for a, _ in pairs]
    y = [Fraction(b) for _, b in pairs]
    n = len(x)
    xm, ym = sum(x) / n, sum(y) / n
    sxx = sum((v - xm) ** 2 for v in x)
    sxy = sum((u - xm) * (v - ym) for u, v in zip(x, y))
    syy = sum((v - ym) ** 2 for v in y)
    b1 = sxy / sxx
    b0 = ym - b1 * xm
    rss = sum((v - b0 - b1 * u) ** 2 for u, v in zip(x, y))
    s2 = rss / (n - 2)
    return dict(n=n, xm=xm, ym=ym, sxx=sxx, b0=b0, b1=b1, rss=rss, s2=s2, var_b1=s2 / sxx,
                var_b0=s2 * (Fraction(1, n) + xm * xm / sxx), cov=-xm * s2 / sxx, ssreg=sxy * sxy / sxx,
                r2=1 - rss / syy)


def dec(q):
    return Decimal(q.numerator) / Decimal(q.denominator)


def sig(d, k):
    """Decimal d rounded to k significant digits."""
    return d.quantize(Decimal(1).scaleb(d.adjusted() - k + 1)) if d else d


def agrees(printed, exact):
    """True when the exact value rounds to the printed number at the printed number of significant digits."""
    p = Decimal(printed)
    digits = len(printed.split("E")[0].replace("-", "").replace(".", "").lstrip("0"))
    return sig(exact, digits) == sig(p, digits)


def checks(pairs, cert):
    f = fit(pairs)
    a = cert["anova"]
    tests = [
        ("B0", cert["B0"], dec(f["b0"])),
        ("B1", cert["B1"], dec(f["b1"])),
        ("u_B0", cert["u_B0"], dec(f["var_b0"]).sqrt()),
        ("u_B1", cert["u_B1"], dec(f["var_b1"]).sqrt()),
        ("residual standard deviation", cert["residual_standard_deviation"], dec(f["s2"]).sqrt()),
        ("R-squared", cert["R_squared"], dec(f["r2"])),
        ("regression sum of squares", a["regression"]["sum_of_squares"], dec(f["ssreg"])),
        ("residual sum of squares", a["residual"]["sum_of_squares"], dec(f["rss"])),
        ("residual mean square", a["residual"]["mean_square"], dec(f["s2"])),
        ("F statistic", a["regression"]["F_statistic"], dec(f["ssreg"] / f["s2"])),
    ]
    for name, printed, exact in tests:
        assert agrees(printed, exact), (name, printed, exact)
    assert a["residual"]["degrees_of_freedom"] == f["n"] - 2 and a["regression"]["degrees_of_freedom"] == 1
    return f


def norris_csv(pairs):
    s = io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(["x", "y"])
    w.writerows(pairs)
    return s.getvalue()


def certified_json(cert):
    d = {
        "source": "NIST/ITL Statistical Reference Datasets, Linear Least Squares Regression, data set Norris",
        "reference": "J. Norris, NIST, Calibration of Ozone Monitors",
        "url": URL,
        "read_on": READ_ON,
        "source_sha256_as_read": SOURCE_SHA256,
        "model": "y = B0 + B1*x + e",
        "observations": 36,
        "difficulty": "lower (NIST)",
        "certified": cert,
        "notes": [
            "Certified values as printed in the file, rounded by NIST to 15 significant digits.",
            "The standard deviations of B0 and B1 are the usual ones of the unweighted fit, s*sqrt(1/n + "
            "xbar^2/Sxx) and s/sqrt(Sxx), with s the residual standard deviation for 34 degrees of freedom.",
            "The file prints each pair as y then x; norris.csv has the columns x, y in the order of the file.",
        ],
    }
    return json.dumps(d, indent=1) + "\n"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def write():
    raw = download()
    assert sha(raw) == SOURCE_SHA256, "the file of NIST has changed: read it again and update SOURCE_SHA256"
    pairs, cert = parse(raw)
    checks(pairs, cert)
    os.makedirs(OUT, exist_ok=True)
    text = {"norris.csv": norris_csv(pairs), "certified.json": certified_json(cert)}
    for name in FILES:
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text[name])
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8", newline="\n") as fh:
        for name in FILES:
            with open(os.path.join(OUT, name), "rb") as g:
                fh.write(f"{sha(g.read())}  extract/{name}\n")
    print("wrote", ", ".join(FILES))


def read_extract():
    with open(os.path.join(OUT, "norris.csv"), encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    assert rows[0] == ["x", "y"] and len(rows) == 37
    with open(os.path.join(OUT, "certified.json"), encoding="utf-8") as fh:
        cert = json.load(fh)["certified"]
    return [tuple(r) for r in rows[1:]], cert


def check():
    want = {}
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as fh:
        for line in fh:
            s, name = line.split()
            want[name] = s
    for name in FILES:
        with open(os.path.join(OUT, name), "rb") as g:
            assert sha(g.read()) == want[f"extract/{name}"], f"{name}: SHA256SUMS differs"
    pairs, cert = read_extract()
    checks(pairs, cert)
    print("ok: the extract matches SHA256SUMS, and the exact refit gives every certified value")


def compare():
    raw = download()
    print("ok  " if sha(raw) == SOURCE_SHA256 else "DIFF", "SHA-256 of", URL)
    pairs, cert = parse(raw)
    mine, mycert = read_extract()
    bad = 0
    ok = pairs == mine
    bad += not ok
    print("ok  " if ok else "DIFF", "the 36 pairs")
    ok = cert == mycert
    bad += not ok
    print("ok  " if ok else "DIFF", "the certified values")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    elif "--compare" in sys.argv:
        compare()
    else:
        write()
