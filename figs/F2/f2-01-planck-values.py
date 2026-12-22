"""F2, Chapter 1, fig:msr-planck-values. The eight measured values of the Planck constant of `planck-2017`.

The values and their standard uncertainties are the columns h_J_s and u_h_J_s of
data/F2/planck-2017/extract/planck.csv. Each is drawn as its difference from the value fixed in 2019,
h = 6.626 070 15e-34 J s, in parts in 10^9, with a bar of one standard uncertainty. Kibble balances are filled dots,
silicon spheres (XRCD) open dots. The program checks the eight ids and their methods, that every bar lies in the drawn
range, and two values against the hand: NIST-15 at -119 parts in 10^9 with 57, NRC-17 at -2.6 with 9.1.
"""

import csv
import os

from phb.figlib import FULL, figure, style

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "..", "..", "data", "F2", "planck-2017", "extract", "planck.csv")
H2019 = 6.62607015e-34

with open(CSV, encoding="utf-8") as fh:
    ROWS = [(r["id"], r["method"], (float(r["h_J_s"]) / H2019 - 1) * 1e9, float(r["u_h_J_s"]) / H2019 * 1e9)
            for r in csv.DictReader(fh)]
KIBBLE = ["NIST-15", "NRC-17", "NIST-17", "LNE-17"]
XRCD = ["IAC-11", "IAC-15", "IAC-17", "NMIJ-17"]
assert [r[0] for r in ROWS] == KIBBLE + XRCD
assert all(m == "Kibble balance" for i, m, _, _ in ROWS if i in KIBBLE)
assert all(m == "XRCD" for i, m, _, _ in ROWS if i in XRCD)
V = {i: (d, u) for i, _, d, u in ROWS}
assert round(V["NIST-15"][0]) == -119 and round(V["NIST-15"][1]) == 57
assert round(V["NRC-17"][0], 1) == -2.6 and round(V["NRC-17"][1], 1) == 9.1

X0, X1, K = -200.0, 120.0, 0.0105        # parts in 10^9, inches per part
assert all(X0 < d - u and d + u < X1 for d, u in V.values())
DY = 0.22

ALT = ("A plot of eight values of the Planck constant, one per row, as the difference from the value fixed in 2019 in "
       "parts in 10 to the 9, on an axis from -200 to 100, with a dashed vertical line at zero. Filled dots with bars "
       "are the Kibble balances: NIST-15 at about -119 with a bar of 57, NRC-17 at about -3 with 9, NIST-17 at about "
       "-33 with 13 and LNE-17 at about +38 with 57. Open dots with bars are the silicon spheres: IAC-11 at about -32 "
       "with 30, IAC-15 at about +10 with 20, IAC-17 at about +39 with 12 "
       "and NMIJ-17 at about -3 with 25. The labels Kibble balances and "
       "silicon spheres name the two groups of rows.")


def X(d):
    return (d - X0) * K


@figure("f2-01-planck-values", size=(FULL, 2.7), alt=ALT)
def planck_values(c):
    n = len(ROWS)
    top = (n + 0.6) * DY
    c.segment((X(0), 0.0), (X(0), top), color="ink", width=style.CTRL, dash="dashed")
    c.text((X(0), top), "fixed in 2019", pos="above")
    for k, (i, m, d, u) in enumerate(ROWS):
        y = (n - k) * DY + (0.15 if i in KIBBLE else 0.0)
        c.segment((X(X0), y), (X(X1), y), color="light", width=style.GRID)
        c.text((X(X0) - 0.08, y), i, pos="left")
        c.segment((X(d - u), y), (X(d + u), y), color="ink", width=style.CTRL)
        for e in (d - u, d + u):
            c.tick((X(e), y), (1, 0), length=3.0, width=style.CTRL)
        c.point((X(d), y), color="ink", hollow=i in XRCD, r=2.0)
    c.text((X(X1) + 0.1, (n - 1.5) * DY + 0.15), "Kibble balances", pos="right")
    c.text((X(X1) + 0.1, (n - 5.5) * DY), "silicon spheres", pos="right")
    c.path([(X(X0), 0.0), (X(X1) + 0.12, 0.0)], color="ink", width=style.AXIS, arrow="->")
    for t in range(-200, 101, 50):
        c.tick((X(t), 0.0), (0, 1))
        c.label((X(t), 0.0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X((X0 + X1) / 2), -0.25), r"(h - h_{2019})/h_{2019}\ (10^{-9})", pos="below", gap=1.0)
