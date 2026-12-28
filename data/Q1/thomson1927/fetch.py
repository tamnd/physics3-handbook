"""Write the extract of the ring diameters of G. P. Thomson's electron diffraction experiments (1928) and check it.

Sources: G. P. Thomson, "Experiments on the Diffraction of Cathode Rays", Proceedings of the Royal Society of London A
117, 600-609 (1928), doi 10.1098/rspa.1928.0022, for the camera and the table of ring diameters of page 603. The
first report is G. P. Thomson and A. Reid, "Diffraction of Cathode Rays by a Thin Film", Nature 119, 890 (1927),
doi 10.1038/119890a0, after which the data set is named. The numbers were read from the pages of the paper on
2026-12-25.

For each plate the table gives the date and number of the plate, the length of the spark gap in mm, the voltage P in
volts that Thomson took from it, the diameter of the ring in cm on the plate 32.5 cm behind the film, and the product
D (P)^(1/2) (1 + Pe/1200 m0 c^2) as printed (P in volts, e in electrostatic units, so that the bracket is the first
order of the correction of relativity). For aluminium D is the inner ring D1; for gold it is the mean D' of the two
inner rings, which ran together at the lower voltages.

Run: python3 -I fetch.py           writes extract/rings.csv, extract/setup.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")

# film, plate, spark gap (mm), P (volts), D (cm), D P^(1/2) (1 + Pe/1200 m0 c^2) as printed
RINGS = [
    ("Al", "Oct 7 (3)", "5", "17500", "3.1", "415"),
    ("Al", "Oct 10 (2)", "9.5", "30500", "2.45", "434"),
    ("Al", "Oct 7 (2)", "10", "31800", "2.32", "418"),
    ("Al", "Oct 7 (4)", "13", "40000", "2.12", "430"),
    ("Al", "Oct 7 (5)", "14.5", "44000", "2.08", "445"),
    ("Al", "Oct 7 (6)", "16.5", "48600", "1.90", "430"),
    ("Al", "Oct 11 (1)", "16.5", "48600", "1.98", "446"),
    ("Al", "Oct 12 (2)", "20", "56500", "1.83", "446"),
    ("Al", "Oct 12 (3)", "20", "56500", "1.80", "438"),
    ("Au", "Oct 13 (1)", "7.5", "24600", "2.50", "398"),
    ("Au", "Oct 12 (4)", "10", "31800", "2.15", "390"),
    ("Au", "Oct 12 (5)", "12.75", "39400", "2.00", "404"),
    ("Au", "Oct 12 (6)", "15.25", "45600", "1.86", "405"),
    ("Au", "Oct 12 (7)", "19", "54300", "1.63", "388"),
    ("Au", "Oct 17", "22", "61200", "1.61", "410"),
]

# quantity, value, unit
SETUP = [
    ("fine tube bore", "0.23", "mm"),
    ("fine tube length", "6", "cm"),
    ("film to plate", "32.5", "cm"),
    ("spark gap sphere diameter", "4", "cm"),
    ("mean of the printed product, aluminium", "434", "cm V^(1/2)"),
    ("mean of the printed product, gold", "399", "cm V^(1/2)"),
    ("cube side from the rings, aluminium (Thomson)", "3.80", "angstrom"),
    ("cube side from X-rays, aluminium", "4.046", "angstrom"),
    ("cube side from X-rays, gold", "4.065", "angstrom"),
]

MC2_EV = 510998.95                # m0 c^2 in eV (CODATA 2022)


def table(head: str, cols: str, rows) -> str:
    return "\n".join([head, cols] + [",".join(r) for r in rows]) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert len(RINGS) == 15
    for film, _, _, p, d, k in RINGS:
        mine = float(d) * math.sqrt(float(p)) * (1 + float(p) / (4 * MC2_EV))
        assert abs(mine - float(k)) < 2.5, (film, p, mine)       # the printed column, within its rounding
    for film, mean in (("Al", 434), ("Au", 399)):
        ks = [float(r[5]) for r in RINGS if r[0] == film]
        assert round(sum(ks) / len(ks)) == mean
    files = {
        "rings.csv": table("# G. P. Thomson, Proc. R. Soc. A 117, 600 (1928), page 603: the diameter of the inner ring"
                           " against the voltage of the spark gap, written by data/Q1/thomson1927/fetch.py; spark gap"
                           " in mm, P in volts, D in cm at 32.5 cm from the film, D P^(1/2) (1 + Pe/1200 m0 c^2) as"
                           " printed in cm V^(1/2); for gold D is the mean of the two inner rings",
                           "film,plate,spark_gap_mm,P_volt,D_cm,product_printed", RINGS),
        "setup.csv": table("# G. P. Thomson, Proc. R. Soc. A 117, 600 (1928): the camera and the results, written by"
                           " data/Q1/thomson1927/fetch.py", "quantity,value,unit", SETUP),
    }
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = [f for f, t in files.items()
               if sums.get("extract/" + f) != sha(t) or open(os.path.join(OUT, f)).read() != t]
        print("bad:", bad or "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    for f, t in files.items():
        with open(os.path.join(OUT, f), "w") as fh:
            fh.write(t)
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        fh.write("".join(f"{sha(t)}  extract/{f}\n" for f, t in files.items()))
    print("wrote", ", ".join(files))
    return 0


if __name__ == "__main__":
    sys.exit(main())
