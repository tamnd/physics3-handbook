"""Compute the speed of sound in air from the formula of Cramer (1993), and check the table in extract/.

Nothing is fetched. Cramer fitted one formula to the best data on the speed of sound in air at low frequency:

    c = a0 + a1 t + a2 t^2 + (a3 + a4 t + a5 t^2) x_w + (a6 + a7 t + a8 t^2) p + (a9 + a10 t + a11 t^2) x_c
        + a12 x_w^2 + a13 p^2 + a14 x_c^2 + a15 x_w p x_c

with c in m/s, the temperature t in degrees Celsius, the pressure p in Pa, and the mole fractions x_w of water
vapour and x_c of carbon dioxide. The coefficients a0 to a15 are those of the paper (J. Acoust. Soc. Am. 93,
2510-2516, page 2514). The paper gives the formula for 0 to 30 degrees Celsius, 75 to 102 kPa, and x_w up to 0.06.

The relative humidity h (a fraction) gives x_w = h f p_sv / p, with the saturation vapour pressure of water
p_sv = exp(A T^2 + B T + C + D/T) Pa at the temperature T in kelvin, and the enhancement factor
f = 1.00062 + 3.14e-8 p + 5.6e-7 t^2. These are the moist-air formulas of Giacomo (Metrologia 18, 33-40, 1982),
which are used with Cramer's formula.

extract/speed.csv  The speed of sound at p = 101325 Pa and x_c = 420e-6 (420 parts per million of carbon dioxide),
                   for t = 0, 1, ..., 30 degrees Celsius. The columns are t_C (degrees Celsius), and c_dry, c_rh50
                   and c_rh100 (m/s), the speed at the relative humidity 0, 50 and 100 percent, rounded to 0.01 m/s.

The values are computed facts: the output of the published formula, with no measurement of our own. Physics 3.0
uses them in M2, Chapter 8 (the speed of sound for the tube of lab:stw-string-tube) and Chapter 11.

Use:
    python3 -I fetch.py            compute the table and compare it with extract/speed.csv (to 0.005 m/s) and with
                                   SHA256SUMS
    python3 -I fetch.py --write    compute the table and write extract/speed.csv and SHA256SUMS again
"""

import csv
import hashlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "speed.csv")

A = [331.5024, 0.603055, -0.000528, 51.471935, 0.1495874, -0.000782, -1.82e-7, 3.73e-8, -2.93e-10,
     -85.20931, -0.228525, 5.91e-5, -2.835149, -2.15e-13, 29.179762, 0.000486]
P = 101325.0
XC = 420e-6
HUMIDITY = (0.0, 0.5, 1.0)
TEMPS = range(0, 31)


def x_water(t, p, h):
    """The mole fraction of water vapour at the temperature t (Celsius), the pressure p (Pa) and the relative
    humidity h (a fraction)."""
    T = t + 273.15
    p_sv = math.exp(1.2811805e-5 * T * T - 1.9509874e-2 * T + 34.04926034 - 6.3536311e3 / T)
    f = 1.00062 + 3.14e-8 * p + 5.6e-7 * t * t
    return h * f * p_sv / p


def speed(t, p=P, h=0.0, xc=XC):
    """Cramer's speed of sound in m/s."""
    a, xw = A, x_water(t, p, h)
    return (a[0] + a[1] * t + a[2] * t * t
            + (a[3] + a[4] * t + a[5] * t * t) * xw
            + (a[6] + a[7] * t + a[8] * t * t) * p
            + (a[9] + a[10] * t + a[11] * t * t) * xc
            + a[12] * xw * xw + a[13] * p * p + a[14] * xc * xc + a[15] * xw * p * xc)


def table():
    return [[t] + [speed(t, h=h) for h in HUMIDITY] for t in TEMPS]


def text(rows):
    lines = ["t_C,c_dry,c_rh50,c_rh100"]
    lines += [f"{t},{a:.2f},{b:.2f},{c:.2f}" for t, a, b, c in rows]
    return "\n".join(lines) + "\n"


def main():
    rows = table()
    if "--write" in sys.argv[1:]:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, "w", newline="\n") as f:
            f.write(text(rows))
        with open(os.path.join(HERE, "SHA256SUMS"), "w", newline="\n") as f:
            f.write(f"{hashlib.sha256(open(OUT, 'rb').read()).hexdigest()}  extract/speed.csv\n")
    bad = 0
    with open(OUT, newline="") as f:
        got = list(csv.DictReader(f))
    if len(got) != len(rows):
        print(f"extract/speed.csv has {len(got)} rows, the formula gives {len(rows)}")
        bad += 1
    for row, want in zip(got, rows):
        for key, value in zip(("c_dry", "c_rh50", "c_rh100"), want[1:]):
            if int(row["t_C"]) != want[0] or abs(float(row[key]) - value) > 0.005:
                print(f"t = {row['t_C']} C, {key}: table {row[key]}, formula {value:.4f}")
                bad += 1
    sums = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
    if sums.get("extract/speed.csv") != hashlib.sha256(open(OUT, "rb").read()).hexdigest():
        print("extract/speed.csv does not match SHA256SUMS")
        bad += 1
    print("ok" if not bad else f"{bad} differences")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
