"""Write the measured momentum density of the electron in atomic hydrogen, Lohmann and Weigold (1981).

Source: B. Lohmann and E. Weigold, "Direct measurement of the electron momentum probability distribution in atomic
hydrogen", Physics Letters A 86, 139-141 (1981), doi:10.1016/0375-9601(81)90851-3. The points were read on 2026-12-29
from figure 3 of M. Vos, "Zooming in on the electron wavefunction in solids", Flinders University of South Australia,
a free report at https://www.osti.gov/etdeweb/servlets/purl/481187, which shows them again. Neither text has a table.

The figure was enlarged to 600 dots per inch. Each entry below has the place of one point in dots: the energy of the
beam in eV, the horizontal place, and the upper and lower end of the error bar. MARKS_P and MARKS_I hold the places of the
marks of the two axes, and the script turns dots into numbers with straight lines between the marks. Points that lie
on top of each other and cannot be told apart are left out. The reading adds less than 0.005 to p and to I.

Run: python3 -I fetch.py           writes extract/momentum.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "extract/momentum.csv"
OUT = os.path.join(HERE, NAME)
HEAD = "# Lohmann and Weigold (1981), Phys. Lett. A 86, 139: hydrogen, read from figure 3 of the report of Vos\n"

MARKS_P = [(0.0, 4682), (0.2, 4912), (0.4, 5138), (0.6, 5369), (0.8, 5599), (1.0, 5827), (1.2, 6058), (1.4, 6285),
           (1.6, 6520)]
MARKS_I = [(0.0, 2219), (0.05, 2148), (0.1, 2078), (0.15, 2005), (0.2, 1933), (0.25, 1861), (0.3, 1790), (0.35, 1721),
           (0.4, 1647), (0.45, 1576), (0.5, 1505), (0.55, 1433), (0.6, 1362), (0.65, 1288), (0.7, 1214), (0.75, 1142),
           (0.8, 1068), (0.85, 997), (0.9, 922), (0.95, 848)]
# energy of the beam in eV, place of the point, upper end and lower end of its bar
POINTS = [
    (1200, 4762, 970, 1145), (400, 4762, 1050, 1158), (1200, 4810, 1013, 1127), (400, 4818, 1085, 1173),
    (400, 4835, 1100, 1187), (1200, 4868, 1138, 1253), (800, 4902, 1138, 1238), (1200, 4947, 1167, 1267),
    (400, 4934, 1240, 1312), (800, 4963, 1230, 1346), (400, 4980, 1305, 1352), (1200, 4992, 1275, 1375),
    (400, 5005, 1362, 1448), (1200, 5051, 1362, 1462), (800, 5067, 1405, 1505), (400, 5130, 1527, 1610),
    (800, 5166, 1512, 1628), (1200, 5159, 1560, 1675), (400, 5174, 1675, 1732), (800, 5257, 1691, 1777),
    (1200, 5302, 1732, 1805), (400, 5336, 1747, 1844), (1200, 5429, 1890, 1976), (800, 5440, 1911, 1998),
    (400, 5555, 1940, 2010), (1200, 5606, 1998, 2068), (800, 5624, 2033, 2118), (400, 5660, 2049, 2105),
    (1200, 5750, 2083, 2140), (400, 5773, 2083, 2151), (800, 5806, 2111, 2182), (400, 5853, 2103, 2150),
    (400, 5966, 2140, 2200), (800, 6000, 2141, 2203), (1200, 6075, 2168, 2198),
]


def scale(marks, x):
    for (v1, x1), (v2, x2) in zip(marks, marks[1:]):
        if min(x1, x2) <= x <= max(x1, x2):
            return v1 + (v2 - v1) * (x - x1) / (x2 - x1)
    raise ValueError(x)


def rows():
    out = []
    for e, x, up, low in POINTS:
        a, b = scale(MARKS_I, low), scale(MARKS_I, up)
        out.append((round(scale(MARKS_P, x), 3), round((a + b) / 2, 3), round((b - a) / 2, 3), e))
    return sorted(out)


def text():
    lines = ["p_hbar_per_a0,intensity,error,beam_energy_eV"]
    return HEAD + "\n".join(lines + [",".join(str(v) for v in r) for r in rows()]) + "\n"


def main():
    t = text()
    digest = hashlib.sha256(t.encode()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if "--check" in sys.argv:
        assert open(OUT, encoding="utf-8").read() == t, "the extract differs from the table of this script"
        assert open(sums, encoding="utf-8").read() == f"{digest}  {NAME}\n", "SHA256SUMS differs"
        print("ok")
        return
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(t)
    with open(sums, "w", encoding="utf-8") as f:
        f.write(f"{digest}  {NAME}\n")
    print(f"wrote {len(POINTS)} points")


if __name__ == "__main__":
    main()
