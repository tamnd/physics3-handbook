"""Write the extract of the 16 measurements of the Newtonian constant of gravitation G that CODATA uses, and check it.

Source: the input data for G of the CODATA adjustments of 2018 and 2022. The 2022 report is P. J. Mohr, D. B. Newell,
B. N. Taylor and E. Tiesinga, "CODATA recommended values of the fundamental physical constants: 2022", Reviews of
Modern Physics 97, 025002 (2025), doi:10.1103/RevModPhys.97.025002, printed also as J. Phys. Chem. Ref. Data 54,
033105 (2025), doi:10.1063/5.0279860; its Table XXX lists the 16 values. The 2018 report is E. Tiesinga, P. J. Mohr,
D. B. Newell and B. N. Taylor, "CODATA recommended values of the fundamental physical constants: 2018", Reviews of
Modern Physics 93, 025010 (2021), doi:10.1103/RevModPhys.93.025010; its Table XXIX lists the same 16 values.

No value of G was added after 2018, so the 2022 table repeats the 2018 one, and CODATA 2022 keeps the 2018 expansion
factor 3.9 and the 2018 recommended value G = 6.674 30(15) x 10^-11 m^3 kg^-1 s^-2. G is tied to no other constant,
so CODATA finds it in an adjustment of its own, which is the weighted mean of the 16 values with three correlation
coefficients. The values disagree: before the expansion the normalized residuals of BIPM-14 and JILA-18 are 7.75 and
-6.80. CODATA multiplies every uncertainty by 3.9, which brings every residual to 2 or less.

The values below were typed from Table XXX of the 2022 report in its J. Phys. Chem. Ref. Data printing, which NIST
serves as a PDF, and read again in Table XXIX of the 2018 report (Rev. Mod. Phys. PDF served by NIST) and in Table 30
of the arXiv HTML of the 2022 report; the three agree digit for digit. SOURCES keeps the SHA-256 sum of each file as it
was read on 2026-12-22. `--compare` downloads the HTML versions again (the arXiv paper, the 2018 paper on PubMed
Central, in its J. Phys. Chem. Ref. Data 50, 033105 (2021) printing, and the NIST page of G) and compares the
numbers on them with the table; it does not read the PDFs.

The extract gives each value as printed, in units of 10^-11 m^3 kg^-1 s^-2, its standard uncertainty, the relative
standard uncertainty as the table prints it, and the normalized residual r_i = (G_i - G_mean)/u_i of each value
before and after the expansion, against the weighted mean computed here. The checks recompute the weighted mean with
the three correlation coefficients and compare it, its uncertainty times 3.9, the chi-square after expansion and the
two largest residuals with the numbers that CODATA prints.

Run: python fetch.py             writes extract/g.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check     checks the extract against SHA256SUMS and the table, and writes nothing
     python fetch.py --compare   downloads the HTML sources again and compares their numbers with the table
The script needs only the Python standard library.
"""
import csv
import hashlib
import html
import io
import json
import os
import re
import sys
import time
import urllib.request
from decimal import Decimal, getcontext

getcontext().prec = 40
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("g.csv", "conditions.json")
READ_ON = "2026-12-22"
UNIT = "10^-11 m^3 kg^-1 s^-2"

# The labs, as the list of abbreviations of the 2022 report (Sec. XVII) names them
LABS = {
    "NIST": "National Institute of Standards and Technology, Gaithersburg, Maryland and Boulder, Colorado, USA",
    "TR&D": "Tribotech Research and Development Company, Moscow, Russian Federation",
    "LANL": "Los Alamos National Laboratory, Los Alamos, New Mexico, USA",
    "UWash": "University of Washington, Seattle, Washington, USA",
    "BIPM": "International Bureau of Weights and Measures, Sèvres, France",
    "UWup": "University of Wuppertal, Wuppertal, Germany",
    "MSL": "Measurement Standards Laboratory, Lower Hutt, New Zealand",
    "HUST": "Huazhong University of Science and Technology, Wuhan, People's Republic of China",
    "UZur": "University of Zurich, Zurich, Switzerland",
    "LENS": "European Laboratory for Non-Linear Spectroscopy, University of Florence, Italy",
    "UCI": "University of California at Irvine, Irvine, California, USA",
    "JILA": "JILA, University of Colorado and NIST, Boulder, Colorado, USA",
}

# Table XXX of the 2022 report (= Table XXIX of the 2018 report), in its order:
# (identification, source as printed, method as printed, G as printed in 10^-11 m^3 kg^-1 s^-2, u_r as printed).
# HUST_T-18 and HUST_A-18 stand for HUST with a subscript T or A.
TABLE = [
    ("NIST-82", "Luther and Towler (1982)", "Fiber torsion balance, dynamic mode", "6.672 48(43)", "6.4e-5"),
    ("TR&D-96", "Karagioz and Izmailov (1996)", "Fiber torsion balance, dynamic mode", "6.672 9(5)", "7.5e-5"),
    ("LANL-97", "Bagley and Luther (1997)", "Fiber torsion balance, dynamic mode", "6.673 98(70)", "1.0e-4"),
    ("UWash-00", "Gundlach and Merkowitz (2000) and Gundlach and Merkowitz (2002)",
     "Fiber torsion balance, dynamic compensation", "6.674 255(92)", "1.4e-5"),
    ("BIPM-01", "Quinn et al. (2001)", "Strip torsion balance, compensation mode, static deflection",
     "6.675 59(27)", "4.0e-5"),
    ("UWup-02", "Kleinevoß (2002) and Kleinevoß et al. (2002)", "Suspended body, displacement",
     "6.674 22(98)", "1.5e-4"),
    ("MSL-03", "Armstrong and Fitzgerald (2003)", "Strip torsion balance, compensation mode", "6.673 87(27)", "4.0e-5"),
    ("HUST-05", "Hu et al. (2005)", "Fiber torsion balance, dynamic mode", "6.672 22(87)", "1.3e-4"),
    ("UZur-06", "Schlamminger et al. (2006)", "Stationary body, weight change", "6.674 25(12)", "1.9e-5"),
    ("HUST-09", "Luo et al. (2009) and Tu et al. (2010)", "Fiber torsion balance, dynamic mode",
     "6.673 49(18)", "2.7e-5"),
    ("BIPM-14", "Quinn et al. (2013; 2014)", "Strip torsion balance, compensation mode, static deflection",
     "6.675 54(16)", "2.4e-5"),
    ("LENS-14", "Prevedelli et al. (2014) and Rosi et al. (2014)", "Double atom interferometer, gravity gradiometer",
     "6.671 91(99)", "1.5e-4"),
    ("UCI-14", "Newman et al. (2014)", "Cryogenic torsion balance, dynamic mode", "6.674 35(13)", "1.9e-5"),
    ("HUST_T-18", "Li et al. (2018)", "Fiber torsion balance, dynamic mode", "6.674 184(78)", "1.2e-5"),
    ("HUST_A-18", "Li et al. (2018)", "Fiber torsion balance, dynamic compensation", "6.674 484(77)", "1.2e-5"),
    ("JILA-18", "Parks and Faller (2019)", "Suspended body, displacement", "6.672 60(25)", "3.7e-5"),
]

# The caption of the table: the data are uncorrelated except for these three pairs
CORRELATIONS = [("NIST-82", "LANL-97", "0.351"), ("HUST-05", "HUST-09", "0.134"), ("HUST-09", "HUST_T-18", "0.068")]

# What CODATA prints about the adjustment of G (2022 report Sec. XV A, p. 033105-40 of the JPCRD printing;
# 2018 report Sec. II and Sec. XIX, Eq. (201), pp. 025010-4 and 025010-42)
CODATA = {
    "recommended_2022": "6.674 30(15)",
    "recommended_2018": "6.674 30(15)",
    "u_r_printed": "2.2e-5",
    "expansion_factor_2022": "3.9",
    "expansion_factor_2018": "3.9",
    "chi2_after_expansion": "12.9",
    "p_after_expansion": "0.61",
    "birge_ratio_after_expansion": "0.93",
    "degrees_of_freedom": 15,
    "largest_residuals_before_expansion": {"BIPM-14": "7.75", "JILA-18": "-6.80"},
}

# The files read on READ_ON and their SHA-256 sums. The arXiv and PMC pages and the NIST page can change; the PDFs
# are the ones the numbers were typed from.
SOURCES = {
    "https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf":
        "4d7e7f34b98ab2fc4df68b38247f818f6fc8bdf7f25f91abcdfbc329e22d2f32",
    "https://physics.nist.gov/cuu/pdf/RevModPhys.93.025010.pdf":
        "93594ab15c90902aed487229aeb7a4d7a6585dfc6bb0e70028bb374d7f61a288",
    "https://arxiv.org/html/2409.03787v1":
        "a01eecca4b6b2a96907cda85f8012fdac4941e15ce8c4be31f4344e2deb01433",
    "https://pmc.ncbi.nlm.nih.gov/articles/PMC9888147/":
        "efdd047a426587eba3901a060532323df0981f763c0cb35c07a9f38e341697f8",
    "https://physics.nist.gov/cgi-bin/cuu/Value?bg":
        "cf817d1b62a360876e30126d7da69df47318e408846258014db687bfc87bd102",
}
ARXIV, PMC, NIST_G = list(SOURCES)[2:]


def parse_concise(text):
    """'6.674 255(92)' -> (value, standard uncertainty) as Decimals."""
    m = re.fullmatch(r"([0-9 .]+)\(([0-9]+)\)", text)
    if not m:
        raise ValueError(text)
    digits = m.group(1).replace(" ", "")
    decimals = len(digits.split(".")[1])
    return Decimal(digits), Decimal(m.group(2)).scaleb(-decimals)


def solve(a, b):
    """Solve a x = b by Gauss-Jordan elimination with partial pivoting, in Decimal."""
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(m[r][c]))
        m[c], m[p] = m[p], m[c]
        for r in range(n):
            if r != c and m[r][c] != 0:
                f = m[r][c] / m[c][c]
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    return [m[i][n] / m[i][i] for i in range(n)]


def adjustment():
    """The weighted mean of the 16 values with the three correlations, as CODATA's separate adjustment of G."""
    ids = [t[0] for t in TABLE]
    x, u = zip(*(parse_concise(t[3]) for t in TABLE))
    n = len(x)
    v = [[u[i] * u[i] if i == j else Decimal(0) for j in range(n)] for i in range(n)]
    for a, b, r in CORRELATIONS:
        i, j = ids.index(a), ids.index(b)
        v[i][j] = v[j][i] = Decimal(r) * u[i] * u[j]
    w = solve(v, [Decimal(1)] * n)  # V^-1 1
    s = sum(w)
    mean = sum(wi * xi for wi, xi in zip(w, x)) / s
    d = [xi - mean for xi in x]
    chi2 = sum(di * wi for di, wi in zip(d, solve(v, d)))
    k = Decimal(CODATA["expansion_factor_2022"])
    return dict(ids=ids, x=x, u=u, mean=mean, u_mean=(1 / s).sqrt(), chi2=chi2, k=k,
                residual=[di / ui for di, ui in zip(d, u)])


def g_csv() -> str:
    a = adjustment()
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["id", "lab", "year", "source", "method", "G_printed", "G", "u", "u_r_printed",
                "residual_before_expansion", "residual_after_expansion"])
    for i, (ident, source, method, concise, ur) in enumerate(TABLE):
        lab = LABS[ident.split("-")[0].split("_")[0]]
        yy = int(ident.split("-")[1])
        w.writerow([ident, lab, 1900 + yy if yy > 50 else 2000 + yy, source, method, concise, a["x"][i], a["u"][i],
                    ur, f"{a['residual'][i]:.2f}", f"{a['residual'][i] / a['k']:.2f}"])
    return f.getvalue()


def conditions() -> str:
    a = adjustment()
    d = {
        "source": "Input data for the Newtonian constant of gravitation G of the CODATA 2018 and 2022 adjustments",
        "papers": {
            "2022": "P. J. Mohr, D. B. Newell, B. N. Taylor, E. Tiesinga, Rev. Mod. Phys. 97, 025002 (2025), "
                    "doi:10.1103/RevModPhys.97.025002; also J. Phys. Chem. Ref. Data 54, 033105 (2025), "
                    "doi:10.1063/5.0279860",
            "2018": "E. Tiesinga, P. J. Mohr, D. B. Newell, B. N. Taylor, Rev. Mod. Phys. 93, 025010 (2021), "
                    "doi:10.1103/RevModPhys.93.025010",
        },
        "tables": {
            "values": "Table XXX of the 2022 report (JPCRD printing, p. 033105-41; Table 30 in arXiv:2409.03787v1); "
                      "Table XXIX of the 2018 report (Rev. Mod. Phys., p. 025010-43). Same 16 values in both.",
            "correlations": "caption of the same tables",
            "adjustment": "2022 report Sec. XV A (JPCRD p. 033105-40); 2018 report Sec. II (p. 025010-4) and "
                          "Sec. XIX, Eq. (201) (p. 025010-42)",
            "recommended_value": "2022 report, tables of recommended values; NIST page Value?bg ('Source: 2022 "
                                 "CODATA recommended values')",
        },
        "read_on": READ_ON,
        "unit": UNIT,
        "id_note": "HUST_T-18 and HUST_A-18 are HUST with a subscript T or A in the tables. The two digits of an "
                   "identification are the year of publication; the column year expands them.",
        "correlations": [{"pair": [p, q], "r": r} for p, q, r in CORRELATIONS],
        "codata_printed": CODATA,
        "computed_here": {
            "weighted_mean": f"{a['mean']:.6f}",
            "u_before_expansion": f"{a['u_mean']:.6f}",
            "u_after_expansion": f"{a['u_mean'] * a['k']:.6f}",
            "chi2_before_expansion": f"{a['chi2']:.1f}",
            "chi2_after_expansion": f"{a['chi2'] / a['k'] ** 2:.1f}",
            "birge_ratio_before_expansion": f"{(a['chi2'] / 15).sqrt():.2f}",
        },
        "source_sha256_as_read": SOURCES,
        "notes": [
            "CODATA 2022 adds no value of G: Sec. XIV says there is no new relevant input datum, and the 16 values, "
            "the factor 3.9 and the recommended value are those of 2018.",
            "The factor 3.9 multiplies the uncertainty of every one of the 16 values (and so every covariance by "
            "3.9^2), so the weighted mean does not move and its uncertainty grows 3.9 times.",
            "u_r as printed for UZur-06 is 1.9e-5, but 0.000 12/6.674 25 = 1.8e-5; the extract keeps the printed "
            "number.",
            "The residuals are (G_i - mean)/u_i with the uncorrected u_i, against the mean computed here.",
        ],
    }
    return json.dumps(d, indent=1, ensure_ascii=False) + "\n"


def contents():
    return {"g.csv": g_csv(), "conditions.json": conditions()}


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def checks():
    assert len(TABLE) == 16 and len({t[0] for t in TABLE}) == 16
    for ident, _, _, concise, ur in TABLE:
        v, u = parse_concise(concise)
        # the printed u_r is u/G to two digits; UZur-06 prints 1.9e-5 for 1.80e-5
        assert float(f"{u / v:.1e}") == float(ur) or ident == "UZur-06", (ident, u / v)
    a = adjustment()
    rec, u_rec = parse_concise(CODATA["recommended_2022"])
    assert CODATA["recommended_2018"] == CODATA["recommended_2022"]
    assert abs(a["mean"] - rec) <= Decimal("0.000005"), a["mean"]  # agrees to the printed digits
    assert abs(a["u_mean"] * a["k"] - u_rec) <= Decimal("0.000005"), a["u_mean"] * a["k"]
    assert abs(a["chi2"] / a["k"] ** 2 - Decimal(CODATA["chi2_after_expansion"])) < Decimal("0.05"), a["chi2"]
    for ident, r in CODATA["largest_residuals_before_expansion"].items():
        assert abs(a["residual"][a["ids"].index(ident)] - Decimal(r)) < Decimal("0.05"), ident
    # after the expansion no residual is larger than 2 in size, and before it these two are the largest
    assert max(abs(r) for r in a["residual"]) / a["k"] <= 2
    big = sorted(range(16), key=lambda i: -abs(a["residual"][i]))[:2]
    assert {a["ids"][i] for i in big} == set(CODATA["largest_residuals_before_expansion"])


def write():
    checks()
    os.makedirs(OUT, exist_ok=True)
    for name, text in contents().items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8", newline="\n") as f:
        for name in FILES:
            f.write(f"{sha(os.path.join(OUT, name))}  extract/{name}\n")
    print(g_csv(), end="")


def check():
    checks()
    want = {}
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for line in f:
            s, name = line.split()
            want[name] = s
    text = contents()
    for name in FILES:
        path = os.path.join(OUT, name)
        assert sha(path) == want[f"extract/{name}"], f"{name}: SHA256SUMS differs"
        with open(path, encoding="utf-8") as f:
            assert f.read() == text[name], f"{name}: differs from the table in fetch.py"
    print("ok: the extract matches SHA256SUMS and the table")


def compact(raw):
    """The text of an HTML page with tags, MathML annotations and all spaces removed."""
    raw = re.sub(r"<(script|style|annotation)[^>]*>.*?</\1>", "", raw, flags=re.S)
    text = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    text = text.replace("\u2212", "-").replace("\u00d7", "x")
    return re.sub(r"[\s\u200b\u2061\u2062\u2063]+", "", text)


def page(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read().decode("utf-8", "replace")
    time.sleep(2)
    return compact(raw)


def ur_compact(ur):
    m, e = ur.split("e")
    return f"{m}x10{int(e)}"


def compare():
    bad = 0
    for label, url in (("arXiv 2022", ARXIV), ("PMC 2018", PMC)):
        text = page(url)
        for ident, _, _, concise, ur in TABLE:
            want = [concise.replace(" ", ""), ur_compact(ur)]
            hits = [text[m.start():m.start() + 160] for m in re.finditer(re.escape(ident.replace("_", "")), text)]
            ok = any(all(w in h for w in want) for h in hits)
            bad += not ok
            print("ok  " if ok else "DIFF", label, ident, concise, ur)
        for p, q, r in CORRELATIONS:
            want = f"({p.replace('_', '')},{q.replace('_', '')})={r}"
            ok = want in text
            bad += not ok
            print("ok  " if ok else "DIFF", "correlation", p, q, r)
        ok = "3.9" in text and "expansionfactor" in text
        bad += not ok
        print("ok  " if ok else "DIFF", "factor 3.9 mentioned")
    text = page(NIST_G)
    ok = "6.67430" in text and "0.00015" in text and "2022CODATA" in text
    bad += not ok
    print("ok  " if ok else "DIFF", "NIST Value?bg 6.674 30(15), 2022 CODATA")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    elif "--compare" in sys.argv:
        compare()
    else:
        write()
