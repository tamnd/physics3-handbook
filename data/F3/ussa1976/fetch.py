"""Compute the extract of the U.S. Standard Atmosphere, 1976, for F3 Chapter 3: the temperature, the pressure and the
density of the air from the ground to 86 km, every kilometre.

Source: U.S. Standard Atmosphere, 1976, NOAA-S/T 76-1562 (NOAA, NASA and the U.S. Air Force, Washington, 1976),
NASA technical report 19770009539. The standard is a model, not a set of readings: below 86 km it fixes the air by a
few defining constants and by a temperature that is a broken straight line in the geopotential height. The pressure
then follows from the hydrostatic equation and the ideal gas law, layer by layer. So the script needs no download:
it computes the table from the constants of the standard and checks it against the values printed in the document.

The constants (Section 1.2 and Table 4 of the standard): R* = 8.31432e3 J/(kmol K), M0 = 28.9644 kg/kmol,
g0 = 9.80665 m/s^2, r0 = 6356.766 km, T = 288.15 K and P = 101325 Pa at sea level, and the gradients of the
temperature in the seven layers up to the geopotential height 84.852 km (86 km above sea level). The script asserts
the pressures at the bottom of the layers that Table 4 prints, and the densities of Table I at seven heights.

Run: python fetch.py  (standard library only). It writes extract/atmosphere.csv; SHA256SUMS holds its checksum.
"""
import csv
import hashlib
import math
import os

R_STAR = 8.31432e3            # J/(kmol K), the gas constant of the standard
M0 = 28.9644                  # kg/kmol, the mean molar mass of the air below 86 km
G0 = 9.80665                  # m/s^2
R0 = 6356.766e3               # m, the radius of the Earth in the standard
T0, P0 = 288.15, 101325.0     # K and Pa at sea level
# The bottom of each layer in geopotential metres, and the gradient of the temperature in K/m.
LAYERS = [(0.0, -6.5e-3), (11e3, 0.0), (20e3, 1.0e-3), (32e3, 2.8e-3), (47e3, 0.0), (51e3, -2.8e-3), (71e3, -2.0e-3)]
TOP = 84852.0                 # geopotential metres, 86 km above sea level
# Table 4 of the standard: the pressure at the bottom of layers 1 to 7, in Pa.
P_PRINTED = [22632.06, 5474.889, 868.0187, 110.9063, 66.93887, 3.956420, 0.3733836]
# Table I of the standard: the density at some heights above sea level, in kg/m^3.
RHO_PRINTED = {5: 0.73643, 10: 0.41351, 20: 8.8910e-2, 30: 1.8410e-2, 50: 1.0269e-3, 80: 1.8458e-5, 86: 6.958e-6}
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "atmosphere.csv")


def bases():
    """The temperature and the pressure at the bottom of each layer, and at the top."""
    out, t, p = [], T0, P0
    tops = [h for h, _ in LAYERS[1:]] + [TOP]
    for (h, lapse), h1 in zip(LAYERS, tops):
        out.append((h, lapse, t, p))
        if lapse == 0.0:
            p *= math.exp(-G0 * M0 * (h1 - h) / (R_STAR * t))
        else:
            t1 = t + lapse * (h1 - h)
            p *= (t / t1) ** (G0 * M0 / (R_STAR * lapse))
            t = t1
    return out, (TOP, t, p)


BASES, TOP_STATE = bases()


def air(z):
    """Temperature in K, pressure in Pa and density in kg/m^3 at the height z in metres above sea level."""
    h = R0 * z / (R0 + z)                       # the geopotential height
    assert -1.0 < h <= TOP + 1.0, z
    hb, lapse, tb, pb = next(b for b in reversed(BASES) if h >= b[0] - 1e-9)
    if lapse == 0.0:
        t, p = tb, pb * math.exp(-G0 * M0 * (h - hb) / (R_STAR * tb))
    else:
        t = tb + lapse * (h - hb)
        p = pb * (tb / t) ** (G0 * M0 / (R_STAR * lapse))
    return t, p, p * M0 / (R_STAR * t)


def main():
    for (h, _, _, p), printed in zip(BASES[1:], P_PRINTED):
        assert abs(p / printed - 1) < 2e-6, (h, p, printed)
    assert abs(TOP_STATE[2] / P_PRINTED[-1] - 1) < 2e-6 and abs(TOP_STATE[1] - 186.946) < 1e-3, TOP_STATE
    for zkm, printed in RHO_PRINTED.items():
        rho = air(zkm * 1e3)[2]
        assert abs(rho / printed - 1) < 1e-4, (zkm, rho, printed)
    rows = []
    for zkm in range(0, 87):
        t, p, rho = air(zkm * 1e3)
        rows.append((zkm, f"{t:.3f}", f"{p:.6g}", f"{rho:.6g}"))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["z_km", "T_K", "p_Pa", "rho_kg_m3"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else f"the extract changed: SHA-256 {digest}, before {old}")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/atmosphere.csv\n")
    print(f"{len(rows)} rows, rho from {rows[0][3]} to {rows[-1][3]} kg/m^3")


if __name__ == "__main__":
    main()
