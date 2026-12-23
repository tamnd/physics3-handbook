"""Write the extract of Table 1 of Patterson (1956), the isotopic composition of lead in five meteorites, and check it.

Source: C. Patterson, "Age of meteorites and the earth", Geochimica et Cosmochimica Acta 10, 230-237 (1956),
doi:10.1016/0016-7037(56)90036-9. Table 1 (page 231), "The isotopic compositions of lead in meteorites", gives the
ratios of lead-206, lead-207 and lead-208 to lead-204 in three stony meteorites and two iron meteorites. The errors
stated with the table are about 2 percent for the stones and about 1 percent for the irons. The text (page 235) gives
the lead of ocean sediments, 19.0 and 15.8, and the decay constants used (page 231). The values were typed from a scan
of the paper on 2026-12-23 and read against the reprint of the same table in Baadsgaard (1965), Table VI.

The checks hold the numbers of the text of Q1 Chapter 7 (sec:dcy-dating): the least-squares line of 207/204 against
206/204 through the five meteorites, with equal weights, has the slope 0.6026 with the standard uncertainty 0.0090,
and eq:dcy-isochron with Patterson's constants gives the age 4.581e9 yr, with 0.022e9 yr for one standard uncertainty
of the slope.

Run: python3 -I fetch.py           writes extract/table1.csv, extract/conditions.json and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("table1.csv", "conditions.json")

# Table 1: meteorite, kind, 206Pb/204Pb, 207Pb/204Pb, 208Pb/204Pb, as printed
T1 = [("Nuevo Laredo, Mexico", "stone", "50.28", "34.86", "67.97"),
      ("Forest City, Iowa", "stone", "19.27", "15.95", "39.05"),
      ("Modoc, Kansas", "stone", "19.48", "15.76", "38.21"),
      ("Henbury, Australia", "iron", "9.55", "10.38", "29.54"),
      ("Canyon Diablo, Arizona", "iron", "9.46", "10.34", "29.44")]

CONDITIONS = {
    "source": "Patterson 1956, Geochim. Cosmochim. Acta 10, 230-237, doi:10.1016/0016-7037(56)90036-9",
    "table": "1 (page 231)",
    "errors": "about 2 percent for the stones and about 1 percent for the irons (note to Table 1)",
    "ocean_sediment": {"Pb206_Pb204": 19.0, "Pb207_Pb204": 15.8, "page": 235},
    "constants": {"lambda_U238_per_yr": 1.537e-10, "lambda_U235_per_yr": 9.72e-10, "U238_U235": 137.8, "page": 231},
    "age": "4.55 +- 0.07 billion years (pages 230, 231 and 236)",
    "columns": {"meteorite": "name and place of the fall or find", "kind": "stone or iron",
                "Pb206_Pb204": "atom ratio", "Pb207_Pb204": "atom ratio", "Pb208_Pb204": "atom ratio"},
}


def fit() -> tuple[float, float, float]:
    """The intercept and slope of 207/204 against 206/204 by least squares with equal weights, and the standard
    uncertainty of the slope."""
    x = [float(r[2]) for r in T1]
    y = [float(r[3]) for r in T1]
    n = len(x)
    xm, ym = sum(x) / n, sum(y) / n
    sxx = sum((a - xm) ** 2 for a in x)
    b = sum((a - xm) * (c - ym) for a, c in zip(x, y, strict=True)) / sxx
    a0 = ym - b * xm
    s2 = sum((c - a0 - b * a) ** 2 for a, c in zip(x, y, strict=True)) / (n - 2)
    return a0, b, math.sqrt(s2 / sxx)


def age(slope: float) -> float:
    """The age in years for an isochron slope, eq:dcy-isochron with Patterson's constants, by bisection."""
    l5, l8, r = 9.72e-10, 1.537e-10, 137.8
    f = lambda t: (math.exp(l5 * t) - 1) / (math.exp(l8 * t) - 1) / r - slope  # noqa: E731
    lo, hi = 1e8, 1e10
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if f(lo) * f(m) <= 0 else (m, hi)
    return (lo + hi) / 2


def verify() -> None:
    assert len(T1) == 5
    a0, b, sb = fit()
    assert f"{b:.4f}" == "0.6026" and f"{sb:.4f}" == "0.0090", (b, sb)
    t, t1 = age(b), age(b + sb)
    assert f"{t / 1e9:.3f}" == "4.581" and f"{(t1 - t) / 1e9:.3f}" == "0.022", (t, t1)
    assert f"{age(0.601 / 1.014) / 1e9:.2f}" == "4.56"                 # the slope of Patterson's eqs. (2) and (3)
    assert abs(a0 + b * 19.0 - 15.8) / 15.8 < 0.006                    # the ocean sediments lie on the line


def texts() -> dict[str, str]:
    t = {"table1.csv": "meteorite,kind,Pb206_Pb204,Pb207_Pb204,Pb208_Pb204\n"
         + "".join(f'"{m}",{k},{a},{b},{c}\n' for m, k, a, b, c in T1)}
    t["conditions.json"] = json.dumps(CONDITIONS, indent=2) + "\n"
    return t


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    verify()
    t = texts()
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = [f for f in FILES if sums.get("extract/" + f) != sha(t[f])
               or open(os.path.join(OUT, f)).read() != t[f]]
        print("bad:", bad if bad else "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    for f in FILES:
        with open(os.path.join(OUT, f), "w") as fh:
            fh.write(t[f])
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        for f in FILES:
            fh.write(f"{sha(t[f])}  extract/{f}\n")
    print("wrote", ", ".join(FILES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
