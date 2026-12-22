"""Write the extract of the two tables of Rubens and Kurlbaum (1901), and check it.

Source: H. Rubens and F. Kurlbaum, "On the heat-radiation of long wave-length emitted by black bodies at different
temperatures", Astrophysical Journal 14, 335-348 (1901), bibcode 1901ApJ....14..335R, the English version of their
report to the Berlin Academy of 25 October 1900 (Sitzungsberichte der Akademie der Wissenschaften zu Berlin 1900,
from page 929). The scan is open on the NASA Astrophysics Data System,
https://articles.adsabs.harvard.edu/pdf/1901ApJ....14..335R. The values below were typed from Table I and Table II
of that scan (pages 347 and 348) on 2026-12-22 and read twice.

The tables give "interpolated values of the observed deflections" of the galvanometer of a thermopile that saw a
black body through a train of reflections from plates of one crystal (the residual rays). The detector was at room
temperature, 20 degrees Celsius, so the deflection is zero at 20 degrees and negative when the black body is colder.
The scale is arbitrary (millimetres of the scale of the galvanometer); the authors chose it so that every formula
and the observation give 132 at 1000 degrees Celsius. Table I is for the residual rays of fluorspar, with bands at
24.0 and 31.6 micrometres; Table II is for rock salt, 51.2 micrometres. Besides the observation, each table gives the
values that five formulas predict: Wien (1896), Thiesen, Rayleigh (1900, with an exponential factor), Lummer and
Jahnke, and Planck (October 1900). The row for -273 degrees has no observation, and the row for an infinite
temperature is left out of the extract; its finite values (Wien) are kept in conditions.json.

Run: python3 -I fetch.py           writes extract/rocksalt.csv, extract/fluorspar.csv and extract/conditions.json,
                                     then SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("rocksalt.csv", "fluorspar.csv", "conditions.json")
COLS = "t_C,T_K,E_obs,E_wien,E_thiesen,E_rayleigh,E_lummer_jahnke,E_planck"

# t (deg C), T (K), observed, Wien, Thiesen, Rayleigh, Lummer-Jahnke, Planck; None where the table has no value
ROCKSALT = [
    (-273, 0, None, -121.5, -44, -20, -27, -23.8),
    (-188, 85, -20.6, -107.5, -40, -19, -24.5, -21.9),
    (-80, 193, -11.8, -48.0, -21.5, -11.5, -13.5, -12.0),
    (20, 293, 0, 0, 0, 0, 0, 0),
    (250, 523, 31.0, 63.5, 40.5, 28.5, 31, 30.4),
    (500, 773, 64.5, 96, 77, 62.5, 65.5, 63.8),
    (750, 1023, 98.1, 118, 106, 97, 99, 97.2),
    (1000, 1273, 132, 132, 132, 132, 132, 132),
    (1250, 1523, 164.5, 141, 154, 167, 165.5, 166),
    (1500, 1773, 196.8, 147.5, 175, 202, 198, 200),
]
FLUORSPAR = [
    (-273, 0, None, -42.4, -20.7, -10.7, -17.8, -15.4),
    (-188, 85, -15.5, -41.0, -20.2, -10.5, -17.5, -15.0),
    (-80, 193, -9.4, -26.8, -14.0, -7.4, -11.5, -9.3),
    (20, 293, 0, 0, 0, 0, 0, 0),
    (250, 523, 30.3, 50.6, 35.7, 25.3, 30.0, 28.8),
    (500, 773, 64.3, 88.9, 71.8, 58.3, 64.5, 62.5),
    (750, 1023, 98.3, 114, 104, 94.4, 98, 96.7),
    (1000, 1273, 132, 132, 132, 132, 132, 132),
    (1250, 1523, 167, 145, 157.5, 174.5, 167, 167.5),
    (1500, 1773, 201.5, 155, 181, 209, 201, 202),
]

CONDITIONS = {
    "source": "Rubens and Kurlbaum 1901, Astrophys. J. 14, 335-348, Tables I and II (bibcode 1901ApJ....14..335R)",
    "detector": "a thermopile with a galvanometer, at room temperature (20 degrees Celsius)",
    "selection": "residual rays: the radiation after several reflections from plates of one crystal, which reflects "
                 "strongly only near its own bands",
    "rocksalt_wavelength_um": 51.2,
    "fluorspar_wavelengths_um": [24.0, 31.6],
    "deflection": "interpolated observed deflection, in millimetres of the galvanometer scale, zero when the black "
                  "body is at 20 degrees Celsius; every column is scaled to 132 at 1000 degrees Celsius",
    "infinite_temperature_wien": {"rocksalt": 194, "fluorspar": 226},
    "columns": {"t_C": "temperature of the black body in degrees Celsius", "T_K": "absolute temperature, as printed",
                "E_obs": "observed deflection", "E_wien": "Wien 1896", "E_thiesen": "Thiesen",
                "E_rayleigh": "Rayleigh 1900, as the authors wrote it", "E_lummer_jahnke": "Lummer and Jahnke",
                "E_planck": "Planck, October 1900"},
    "rows": len(ROCKSALT),
}


def fmt(x) -> str:
    return "" if x is None else (str(x) if isinstance(x, int) else f"{x:g}")


def table(rows) -> str:
    lines = [COLS]
    for r in rows:
        lines.append(",".join(fmt(x) for x in r))
    return "\n".join(lines) + "\n"


def texts() -> dict[str, str]:
    return {"rocksalt.csv": table(ROCKSALT), "fluorspar.csv": table(FLUORSPAR),
            "conditions.json": json.dumps(CONDITIONS, indent=2) + "\n"}


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    for rows in (ROCKSALT, FLUORSPAR):
        assert all(r[1] == r[0] + 273 or r[1] == 0 for r in rows)
        assert all(r[k] == 132 for r in rows if r[0] == 1000 for k in range(2, 8))
        assert all(r[k] == 0 for r in rows if r[0] == 20 for k in range(2, 8))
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
