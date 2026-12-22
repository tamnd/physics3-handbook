"""Write the extract of Table I-C of Forsythe and Worthing (1925), the properties of a tungsten wire, and check it.

Source: W. E. Forsythe and A. G. Worthing, "The Properties of Tungsten and the Characteristics of Tungsten Lamps",
Astrophysical Journal 61, 146-185 (1925), doi:10.1086/142880, bibcode 1925ApJ....61..146F. Table I-C on page 154
gives "some electrical and radiational characteristics of a tungsten wire 1 cm long and 1 cm in diameter mounted in a
vacuum", from 300 K to the melting point, 3655 K. The values below were typed from a scan of the issue (archive.org,
item sim_astrophysical-journal_1925-04_61_3) on 2026-12-22 and read twice. The paper says (page 157) that the values
below 1000 K come from measurements of Dr. Jones of Schenectady, and that log R against log T is close to a straight
line of slope 1.20 from 1000 K to 3200 K.

The quantities are those of the ideal wire, in which no heat flows to the leads: the resistance R', the voltage V' and
the current I' at which the wire has the temperature T, the power W' that it then sends out, all as radiation, the
candle power C' at right angles to the wire, and the light output in lumens as measured through clear glass bulbs. For
a wire of length L and diameter d (both in cm) the same temperature needs R = R' L/d^2, V = V' L/d^(1/2),
I = I' d^(3/2) and W = W' L d. The table gives C' and the lumens only from 1000 K up.

Run: python3 -I fetch.py           writes extract/tungsten.csv and extract/conditions.json, then SHA256SUMS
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
FILES = ("tungsten.csv", "conditions.json")
COLS = "T_K,R_1e-6_ohm,V_1e-3_V,I_1e3_A,W_W,C_cd,lumens"

# T (K), R' (1e-6 ohm), V' (1e-3 V), I' (1e3 A), W' (W), as printed
ROWS = [
    (300, "7.18", ".057", ".008", ".00045"), (400, "10.26", ".38", ".037", ".014"),
    (500, "13.66", ".85", ".062", ".053"), (600, "17.23", "1.57", ".091", ".143"),
    (700, "20.96", "2.60", ".124", ".323"), (800, "24.80", "4.00", ".161", ".644"),
    (900, "28.75", "5.87", ".204", "1.200"), (1000, "32.73", "8.23", ".251", "2.068"),
    (1100, "36.84", "11.19", ".304", "3.392"), (1200, "40.80", "14.77", ".362", "5.35"),
    (1300, "44.90", "19.15", ".427", "8.17"), (1400, "49.10", "24.5", ".494", "12.12"),
    (1500, "53.35", "30.7", ".575", "17.62"), (1600, "57.60", "37.7", ".655", "24.72"),
    (1700, "61.95", "45.7", ".738", "33.72"), (1800, "66.35", "54.9", ".827", "45.35"),
    (1900, "70.75", "64.2", ".908", "58.30"), (2000, "75.20", "75.5", "1.004", "75.8"),
    (2100, "79.80", "87.2", "1.093", "95.4"), (2200, "84.40", "100.4", "1.190", "119.5"),
    (2300, "89.00", "114.6", "1.287", "147.5"), (2400, "93.65", "129.4", "1.383", "179.0"),
    (2500, "98.40", "146.3", "1.487", "217.5"), (2600, "103.2", "164.1", "1.590", "260.8"),
    (2700, "107.8", "182.9", "1.700", "310.5"), (2800, "112.7", "203.0", "1.800", "365.5"),
    (2900, "117.5", "224.2", "1.910", "428.0"), (3000, "122.5", "247.7", "2.020", "501.0"),
    (3100, "127.4", "272.", "2.130", "578.5"), (3200, "132.2", "296.", "2.24", "663."),
    (3300, "137.3", "323.", "2.35", "760."), (3400, "142.2", "351.", "2.47", "866."),
    (3500, "147.2", "381.", "2.59", "985."), (3655, "155.0", "428.", "2.76", "1180."),
]
# candle power C' (cd) and lumens, from 1000 K to 3655 K, as printed
CANDLE = [".00012", ".0010", ".006", ".029", ".11", ".33", ".95", "2.34", "5.22", "10.78", "20.75", "37.0", "63.8",
          "104.7", "164.0", "248.0", "363.0", "522.0", "730.", "1000.", "1325.", "1740.", "2235.", "2850.", "3580.",
          "4500.", "6150."]
LUMENS = [".0012", ".010", ".06", ".29", "1.1", "3.3", "9.5", "23.5", "52.4", "108.3", "208.5", "372.", "641.",
          "1052.", "1648.", "2490.", "3650.", "5240.", "7330.", "10050.", "13300.", "17500.", "22450.", "28650.",
          "36000.", "45200.", "61800."]

CONDITIONS = {
    "source": "Forsythe and Worthing 1925, Astrophys. J. 61, 146-185, Table I-C on page 154 (doi:10.1086/142880)",
    "wire": "tungsten, 1 cm long and 1 cm in diameter, in a vacuum, with no heat lost to the leads",
    "scaling": {"R": "R' L/d^2", "V": "V' L/d^(1/2)", "I": "I' d^(3/2)", "W": "W' L d",
                "units": "L and d in cm"},
    "below_1000_K": "values from measurements of Dr. Jones of Schenectady (page 157)",
    "lumens": "as measured through clear glass bulbs",
    "columns": {"T_K": "temperature", "R_1e-6_ohm": "resistance R' in 1e-6 ohm",
                "V_1e-3_V": "voltage V' in 1e-3 V", "I_1e3_A": "current I' in 1e3 A",
                "W_W": "power W' sent out, in W", "C_cd": "candle power C' at right angles to the wire, in candles",
                "lumens": "light output in lumens"},
    "rows": len(ROWS),
}


def table() -> str:
    lines = [COLS]
    k0 = [r[0] for r in ROWS].index(1000)
    for i, r in enumerate(ROWS):
        extra = (CANDLE[i - k0], LUMENS[i - k0]) if i >= k0 else ("", "")
        lines.append(",".join([str(r[0]), *r[1:], *extra]))
    return "\n".join(lines) + "\n"


def texts() -> dict[str, str]:
    return {"tungsten.csv": table(), "conditions.json": json.dumps(CONDITIONS, indent=2) + "\n"}


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert len(CANDLE) == len(LUMENS) == len(ROWS) - [r[0] for r in ROWS].index(1000)
    for t, r, v, i, w in ROWS:
        r, v, i, w = float(r) * 1e-6, float(v) * 1e-3, float(i) * 1e3, float(w)
        # V' = (R'W')^(1/2) and I' = (W'/R')^(1/2), within the rounding of the table
        assert abs(math.sqrt(r * w) / v - 1) < 0.03 and abs(math.sqrt(w / r) / i - 1) < 0.03, t
    assert all(float(a[1]) < float(b[1]) and float(a[4]) < float(b[4]) for a, b in zip(ROWS, ROWS[1:]))
    # the lumens are close to ten times the candle power in every row
    assert all(9.0 < float(lm) / float(cd) < 11.0 for cd, lm in zip(CANDLE, LUMENS))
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
