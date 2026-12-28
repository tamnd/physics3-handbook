"""Write the extract of four NIST StRD nonlinear least-squares problems, and check it.

Source: NIST Information Technology Laboratory, Statistical Reference Datasets (StRD), Nonlinear Regression, the
files Eckerle4.dat, Misra1a.dat, Thurber.dat and MGH09.dat under https://www.itl.nist.gov/div898/strd/nls/data/LINKS/
DATA/, read on 2026-12-28. Each file holds the observations (x, y), the model, two sets of starting values and the
certified values of the fit by least squares: the parameters with their standard deviations, the residual sum of
squares, the residual standard deviation and the degrees of freedom. NIST computed the certified values in 128-bit
arithmetic, checked them with two other programs and prints them to 11 significant digits.

Eckerle4 holds 35 observed transmittances of a circular interference filter against the wavelength (K. Eckerle,
NIST, 197?); the file gives no unit, and the range 400 to 500 is that of wavelengths in nanometres. Misra1a holds 14
observations of a study of dental research monomolecular adsorption (D. Misra, NIST, 1978), Thurber 37 observations
of the mobility of electrons in a semiconductor against the log of the density (R. Thurber, NIST, 197?), and MGH09
11 generated values from a problem of Kowalik and Osborne in the test set of More, Garbow and Hillstrom (1981).

The extract keeps the observations in the order of each file and as printed, with the columns x and y, and the
certified values and starting values as printed. The checks evaluate the residual sum of squares at the certified
parameters in 50-digit decimal arithmetic and compare it with the certified sum, and the residual standard deviation
with sqrt(RSS/(n - p)).

Run: python fetch.py             downloads the four files, checks their SHA-256 sums, writes extract/ and SHA256SUMS
     python fetch.py --check     checks the extract against SHA256SUMS and the certified sums; needs no network
     python fetch.py --compare   downloads the files again and compares their numbers with the extract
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
from decimal import Decimal, getcontext

getcontext().prec = 50
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
BASE = "https://www.itl.nist.gov/div898/strd/nls/data/LINKS/DATA/"
READ_ON = "2026-12-28"
NUM = r"-?[0-9]*\.?[0-9]+(?:E[-+]?[0-9]+)?"
PROBLEMS = {
    # name: (SHA-256 of the file as read, number of parameters, number of observations, first data line, model)
    "Eckerle4": ("8ec2133b29a0a7cecbfccd51f7c61ee432f73c460bf5ce7106d672642e57a61e", 3, 35, 61,
                 "y = (b1/b2) * exp[-0.5*((x-b3)/b2)**2] + e"),
    "Misra1a": ("9d3194d537d9a6bbf92eb819504070923a1885d0191f40b6b3aaeedd130b98e2", 2, 14, 61,
                "y = b1*(1-exp[-b2*x]) + e"),
    "Thurber": ("806b8d00a5365eff907561db796fec3af8a26a5f353297d4311fd46ed5b0146f", 7, 37, 61,
                "y = (b1 + b2*x + b3*x**2 + b4*x**3) / (1 + b5*x + b6*x**2 + b7*x**3) + e"),
    "MGH09": ("6419da83fd9ab34615769413dc2a6d35b11372f512a9401628a1565067c51d10", 4, 11, 61,
              "y = b1*(x**2+x*b2) / (x**2+x*b3+b4) + e"),
}
FILES = [f"{n.lower()}.csv" for n in PROBLEMS] + ["certified.json"]


def model(name, b, x):
    """The model of the problem in Decimal arithmetic."""
    if name == "Eckerle4":
        return b[0] / b[1] * (Decimal("-0.5") * ((x - b[2]) / b[1]) ** 2).exp()
    if name == "Misra1a":
        return b[0] * (1 - (-b[1] * x).exp())
    if name == "Thurber":
        return (b[0] + b[1] * x + b[2] * x**2 + b[3] * x**3) / (1 + b[4] * x + b[5] * x**2 + b[6] * x**3)
    if name == "MGH09":
        return b[0] * (x**2 + x * b[1]) / (x**2 + x * b[2] + b[3])
    raise ValueError(name)


def download(name):
    req = urllib.request.Request(BASE + name + ".dat", headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def parse(name, raw):
    """The data, the starting values and the certified values of one file. Fails on an unknown layout."""
    _, p, n, first, _ = PROBLEMS[name]
    text = raw.decode("ascii").replace("\r\n", "\n")
    lines = text.split("\n")
    assert re.search(rf"Dataset Name:\s+{name}\s+\({name}\.dat\)", text), name
    assert re.search(rf"Data\s+\(lines {first} to {first + n - 1}\)", text), name

    def one(pattern):
        m = re.findall(pattern, text, flags=re.M)
        assert len(m) == 1, (name, pattern)
        return m[0]

    params = []
    for j in range(1, p + 1):
        s1, s2, b, sd = one(rf"^\s+b{j} =\s+({NUM})\s+({NUM})\s+({NUM})\s+({NUM})\s*$")
        params.append({"name": f"b{j}", "start1": s1, "start2": s2, "value": b, "sd": sd})
    cert = {
        "parameters": params,
        "residual_sum_of_squares": one(rf"^Residual Sum of Squares:\s+({NUM})\s*$"),
        "residual_standard_deviation": one(rf"^Residual Standard Deviation:\s+({NUM})\s*$"),
        "degrees_of_freedom": int(one(r"^Degrees of Freedom:\s+([0-9]+)\s*$")),
        "observations": int(one(r"^Number of Observations:\s+([0-9]+)\s*$")),
    }
    assert cert["observations"] == n and cert["degrees_of_freedom"] == n - p, name
    head = [i for i, s in enumerate(lines) if re.fullmatch(r"Data:\s+y\s+x\s*", s)]
    assert head == [first - 2], (name, head)
    pairs = []
    for s in lines[first - 1:first - 1 + n]:
        m = re.fullmatch(rf"\s*({NUM})\s+({NUM})\s*", s)
        assert m, (name, s)
        pairs.append((m.group(2), m.group(1)))  # (x, y) as printed; the file prints y first
    assert all(not s.strip() for s in lines[first - 1 + n:]), (name, "text after the data")
    return pairs, cert


def agrees(printed, value):
    """True when value is within one unit of the last printed digit of the printed number. NIST rounds some
    values and cuts others (the residual standard deviation of MGH09 is 6.62792365515...E-03, printed
    6.6279236551E-03), so the check allows one unit."""
    p = Decimal(printed)
    digits = len(printed.split("E")[0].replace("-", "").replace(".", "").lstrip("0"))
    unit = Decimal(1).scaleb(p.adjusted() - digits + 1)
    return abs(value - p) <= unit


def checks(name, pairs, cert):
    b = [Decimal(q["value"]) for q in cert["parameters"]]
    rss = sum((Decimal(y) - model(name, b, Decimal(x))) ** 2 for x, y in pairs)
    # The parameters are rounded to 11 digits; at a minimum that moves the sum only in the second order.
    assert agrees(cert["residual_sum_of_squares"], rss), (name, cert["residual_sum_of_squares"], rss)
    s = (Decimal(cert["residual_sum_of_squares"]) / cert["degrees_of_freedom"]).sqrt()
    assert agrees(cert["residual_standard_deviation"], s), (name, cert["residual_standard_deviation"], s)
    return rss


def table(pairs):
    s = io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(["x", "y"])
    w.writerows(pairs)
    return s.getvalue()


def certified_json(certs):
    d = {
        "source": "NIST/ITL Statistical Reference Datasets, Nonlinear Regression",
        "url": BASE,
        "read_on": READ_ON,
        "notes": [
            "Certified values, starting values and observations as printed in each file.",
            "The standard deviations are those of the unweighted fit, s * sqrt of the diagonal of (J^T J)^-1, with "
            "s the residual standard deviation for n - p degrees of freedom.",
            "Each file prints the pairs as y then x; the CSV files have the columns x, y in the order of the file.",
            "Eckerle4 gives no units; its x runs from 400 to 500, the range of wavelengths in nanometres, and its y "
            "is a transmittance.",
        ],
        "problems": {},
    }
    for name, (sha, p, n, _, formula) in PROBLEMS.items():
        d["problems"][name] = {"file": name + ".dat", "source_sha256_as_read": sha, "model": formula,
                               "parameters": p, **certs[name]}
    return json.dumps(d, indent=1) + "\n"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def write():
    text, certs = {}, {}
    for name in PROBLEMS:
        raw = download(name)
        assert sha(raw) == PROBLEMS[name][0], f"{name}: the file of NIST has changed: read it again"
        pairs, cert = parse(name, raw)
        checks(name, pairs, cert)
        text[f"{name.lower()}.csv"] = table(pairs)
        certs[name] = cert
    text["certified.json"] = certified_json(certs)
    os.makedirs(OUT, exist_ok=True)
    for f in FILES:
        with open(os.path.join(OUT, f), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text[f])
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8", newline="\n") as fh:
        for f in FILES:
            with open(os.path.join(OUT, f), "rb") as g:
                fh.write(f"{sha(g.read())}  extract/{f}\n")
    print("wrote", ", ".join(FILES))


def read_extract():
    with open(os.path.join(OUT, "certified.json"), encoding="utf-8") as fh:
        probs = json.load(fh)["problems"]
    out = {}
    for name in PROBLEMS:
        with open(os.path.join(OUT, f"{name.lower()}.csv"), encoding="utf-8") as fh:
            rows = list(csv.reader(fh))
        assert rows[0] == ["x", "y"] and len(rows) == PROBLEMS[name][2] + 1, name
        keys = ("parameters", "residual_sum_of_squares", "residual_standard_deviation", "degrees_of_freedom",
                "observations")
        out[name] = ([tuple(r) for r in rows[1:]], {k: probs[name][k] for k in keys})
    return out


def check():
    want = {}
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as fh:
        for line in fh:
            s, f = line.split()
            want[f] = s
    for f in FILES:
        with open(os.path.join(OUT, f), "rb") as g:
            assert sha(g.read()) == want[f"extract/{f}"], f"{f}: SHA256SUMS differs"
    for name, (pairs, cert) in read_extract().items():
        rss = checks(name, pairs, cert)
        print(f"{name}: {len(pairs)} observations, RSS at the certified values {rss:.10E}")
    print("ok: the extract matches SHA256SUMS, and the certified parameters give the certified sums")


def compare():
    mine, bad = read_extract(), 0
    for name in PROBLEMS:
        raw = download(name)
        print("ok  " if sha(raw) == PROBLEMS[name][0] else "DIFF", "SHA-256 of", name + ".dat")
        pairs, cert = parse(name, raw)
        ok = (pairs, cert) == mine[name]
        bad += not ok
        print("ok  " if ok else "DIFF", name, "observations and certified values")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    elif "--compare" in sys.argv:
        compare()
    else:
        write()
