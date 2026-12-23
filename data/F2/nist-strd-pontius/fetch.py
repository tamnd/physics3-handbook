"""Write the extract of the NIST StRD linear least-squares data set Pontius, and check it.

Source: NIST Information Technology Laboratory, Statistical Reference Datasets (StRD), Linear Least Squares
Regression, data set Pontius (P. Pontius, NIST, "Load Cell Calibration"), the file
https://www.itl.nist.gov/div898/strd/lls/data/LINKS/DATA/Pontius.dat, read on 2026-12-23. It holds 40 observed pairs
(x, y), the load x and the response y of a load cell in two runs of 20 loads, and the certified results of the fit of
the quadratic y = B0 + B1*x + B2*x**2 by least squares: the three parameters with their standard deviations, the
residual standard deviation, R-squared and the analysis of variance. NIST computed the certified values in 500-digit
arithmetic and prints them rounded to 15 significant digits, so a correct program for the quadratic fit must give them
back to every printed digit (NIST rates Pontius of "lower level of difficulty"). The file states no units.

The file prints each pair as "y x", the response first. The extract keeps the 40 pairs in the order of the file and
as printed, with the columns x and y, and the certified values as printed. The JSON names the three parameters
intercept, linear and quadratic for B0, B1 and B2 of the file. The checks fit the quadratic again in exact rational
arithmetic and compare every certified number.

Run: python fetch.py             downloads the file, checks its SHA-256 sum, writes extract/pontius.csv and
                                 extract/certified.json, then SHA256SUMS
     python fetch.py --check     checks the extract against SHA256SUMS and refits the quadratic; writes nothing and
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
FILES = ("pontius.csv", "certified.json")
URL = "https://www.itl.nist.gov/div898/strd/lls/data/LINKS/DATA/Pontius.dat"
SOURCE_SHA256 = "de60baa5dc66fd804f9316f895bc5aa2b8f791c09d1ecc1ec39f8b199b8c15c7"
READ_ON = "2026-12-23"
NUM = r"-?[0-9]*\.[0-9]+(?:E[-+]?[0-9]+)?"
INT = r"[0-9]+"
NAMES = ("intercept", "linear", "quadratic")


def download():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def parse(raw):
    """The data and the certified values of the file. Fails if the layout is not the one of Pontius.dat."""
    text = raw.decode("ascii").replace("\r\n", "\n")
    lines = text.split("\n")
    assert "Dataset Name:  Pontius" in text
    assert re.search(r"Data\s+\(lines 61 to 100\)", text)
    assert "y = B0 + B1*x + B2*(x**2)" in text

    def one(pattern):
        m = re.findall(pattern, text, flags=re.M)
        assert len(m) == 1, pattern
        return m[0]

    cert = {}
    for k, name in enumerate(NAMES):
        est, sd = one(rf"^\s+B{k}\s+({NUM})\s+({NUM})\s*$")
        cert[name] = est
        cert["u_" + name] = sd
    cert["residual_standard_deviation"] = one(rf"^\s+Standard Deviation\s+({NUM})\s*$")
    cert["R_squared"] = one(rf"^\s+R-Squared\s+({NUM})\s*$")
    reg = one(rf"^Regression\s+([0-9]+)\s+({NUM})\s+({NUM})\s+({NUM})\s*$")
    res = one(rf"^Residual\s+([0-9]+)\s+({NUM})\s+({NUM})\s*$")
    cert["anova"] = {
        "regression": {"degrees_of_freedom": int(reg[0]), "sum_of_squares": reg[1], "mean_square": reg[2],
                       "F_statistic": reg[3]},
        "residual": {"degrees_of_freedom": int(res[0]), "sum_of_squares": res[1], "mean_square": res[2]},
    }
    head = [i for i, s in enumerate(lines) if re.fullmatch(r"Data:\s+y\s+x\s*", s)]
    assert head == [59], head  # line 60 of the file; the data are lines 61 to 100
    pairs = []
    for s in lines[60:100]:
        m = re.fullmatch(rf"\s*({NUM})\s+({INT})\s*", s)
        assert m, s
        pairs.append((m.group(2), m.group(1)))  # (x, y) as printed; the file prints y first
    assert all(not s.strip() for s in lines[100:]), "text after the data"
    assert len(pairs) == 40
    return pairs, cert


def solve(m, v):
    """Solve the linear system m z = v exactly (Gauss-Jordan on Fractions)."""
    n = len(v)
    a = [row[:] + [v[i]] for i, row in enumerate(m)]
    for c in range(n):
        p = next(r for r in range(c, n) if a[r][c] != 0)
        a[c], a[p] = a[p], a[c]
        for r in range(n):
            if r != c and a[r][c] != 0:
                f = a[r][c] / a[c][c]
                a[r] = [x - f * y for x, y in zip(a[r], a[c])]
    return [a[i][n] / a[i][i] for i in range(n)]


def inverse(m):
    n = len(m)
    cols = [solve(m, [Fraction(int(i == j)) for i in range(n)]) for j in range(n)]
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def fit(pairs):
    """The least-squares quadratic in exact rationals: the parameters, their variances, s^2, R^2, the sums."""
    x = [Fraction(a) for a, _ in pairs]
    y = [Fraction(b) for _, b in pairs]
    n = len(x)
    cols = [[Fraction(1)] * n, x, [v * v for v in x]]
    m = [[sum(a * b for a, b in zip(ci, cj)) for cj in cols] for ci in cols]
    v = [sum(a * b for a, b in zip(ci, y)) for ci in cols]
    b = solve(m, v)
    fitted = [b[0] + b[1] * u + b[2] * u * u for u in x]
    rss = sum((a - f) ** 2 for a, f in zip(y, fitted))
    ym = sum(y) / n
    syy = sum((a - ym) ** 2 for a in y)
    s2 = rss / (n - 3)
    inv = inverse(m)
    return dict(n=n, b=b, rss=rss, s2=s2, var=[s2 * inv[i][i] for i in range(3)], ssreg=syy - rss, r2=1 - rss / syy)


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
    tests = []
    for k, name in enumerate(NAMES):
        tests.append((name, cert[name], dec(f["b"][k])))
        tests.append(("u_" + name, cert["u_" + name], dec(f["var"][k]).sqrt()))
    tests += [
        ("residual standard deviation", cert["residual_standard_deviation"], dec(f["s2"]).sqrt()),
        ("R-squared", cert["R_squared"], dec(f["r2"])),
        ("regression sum of squares", a["regression"]["sum_of_squares"], dec(f["ssreg"])),
        ("regression mean square", a["regression"]["mean_square"], dec(f["ssreg"] / 2)),
        ("residual sum of squares", a["residual"]["sum_of_squares"], dec(f["rss"])),
        ("residual mean square", a["residual"]["mean_square"], dec(f["s2"])),
        ("F statistic", a["regression"]["F_statistic"], dec(f["ssreg"] / 2 / f["s2"])),
    ]
    for name, printed, exact in tests:
        assert agrees(printed, exact), (name, printed, exact)
    assert a["residual"]["degrees_of_freedom"] == f["n"] - 3 and a["regression"]["degrees_of_freedom"] == 2
    return f


def pontius_csv(pairs):
    s = io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(["x", "y"])
    w.writerows(pairs)
    return s.getvalue()


def certified_json(cert):
    d = {
        "source": "NIST/ITL Statistical Reference Datasets, Linear Least Squares Regression, data set Pontius",
        "reference": "P. Pontius, NIST, Load Cell Calibration",
        "url": URL,
        "read_on": READ_ON,
        "source_sha256_as_read": SOURCE_SHA256,
        "model": "y = intercept + linear*x + quadratic*x**2 + e (B0, B1, B2 of the file)",
        "observations": 40,
        "difficulty": "lower (NIST)",
        "certified": cert,
        "notes": [
            "Certified values as printed in the file, rounded by NIST to 15 significant digits.",
            "The standard deviations of the parameters are the usual ones of the unweighted fit, s times the square "
            "root of the diagonal of the inverse of the matrix of the normal equations, with s the residual "
            "standard deviation for 37 degrees of freedom.",
            "The file prints each pair as y then x; pontius.csv has the columns x, y in the order of the file.",
            "The file states no units for the load x or the response y.",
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
    text = {"pontius.csv": pontius_csv(pairs), "certified.json": certified_json(cert)}
    for name in FILES:
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text[name])
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8", newline="\n") as fh:
        for name in FILES:
            with open(os.path.join(OUT, name), "rb") as g:
                fh.write(f"{sha(g.read())}  extract/{name}\n")
    print("wrote", ", ".join(FILES))


def read_extract():
    with open(os.path.join(OUT, "pontius.csv"), encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    assert rows[0] == ["x", "y"] and len(rows) == 41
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
    print("ok  " if ok else "DIFF", "the 40 pairs")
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
