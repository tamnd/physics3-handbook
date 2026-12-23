"""T1, Chapter 6, fig:eng-diesel. The Diesel cycle, and the efficiency of the Otto and the Diesel cycles against r.

(a) Air with gamma = 1.40 from 0.50 L, 100 kPa, 300 K, with r = 18 and cutoff ratio rho = 2. 1 to 2 adiabatic squeeze
to 0.0278 L: 5.72 MPa, 953.3 K. 2 to 3 heat in at a fixed pressure to 0.0556 L, 1906.6 K. 3 to 4 adiabatic expansion
to 0.50 L: 263.9 kPa. 4 to 1 heat out at a fixed volume. The work is shaded. (b) eq:eng-otto and eq:eng-diesel with
rho = 2 for r from 4 to 26, with the bands 8 to 12 of petrol engines and 12 to 24 of diesel engines [@heywood1988].
Asserted: the states, the efficiency 0.632 of the cycle of (a) both from the formula and from 1 - Q_c/Q_h, and the
values 0.685 (Otto, r = 18) and 0.602 (Otto, r = 10) that the text gives.
"""

from _t1_06 import GAMMA, R, mid_arrow

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

V1, P1, T1, RATIO, RHO = 0.50e-3, 100e3, 300.0, 18, 2.0
V2 = V1 / RATIO
P2, T2 = P1 * RATIO ** GAMMA, T1 * RATIO ** (GAMMA - 1)
V3, T3 = RHO * V2, RHO * T2
P4, T4 = P2 * (V3 / V1) ** GAMMA, T3 * (V3 / V1) ** (GAMMA - 1)
N = P1 * V1 / (R * T1)
CV = R / (GAMMA - 1)
QH, QC = N * (CV + R) * (T3 - T2), N * CV * (T4 - T1)


def otto(r):
    return 1 - r ** (1 - GAMMA)


def diesel(r, rho=RHO):
    return 1 - r ** (1 - GAMMA) * (rho ** GAMMA - 1) / (GAMMA * (rho - 1))


assert round(P2 / 1e6, 2) == 5.72 and round(T2, 1) == 953.3 and round(T3, 1) == 1906.6 and round(P4 / 1e3, 1) == 263.9
assert round(diesel(RATIO), 3) == 0.632 and abs(diesel(RATIO) - (1 - QC / QH)) < 1e-12
assert round(otto(18), 3) == 0.685 and round(otto(10), 3) == 0.602

L = 1e3
LOW = lambda v: P1 * (V1 / (v / L)) ** GAMMA / 1e6
HIGH = lambda v: P4 * (V1 / (v / L)) ** GAMMA / 1e6

ALT = ("Two graphs. (a) A p-V diagram of the Diesel cycle: the pressure from 0 to 6 megapascals against the volume "
       "from 0 to 0.6 litre. From state 1 at 0.50 litre and 0.10 megapascal an adiabat climbs to state 2 at 0.028 "
       "litre and 5.7 megapascals. A horizontal line at that pressure goes to state 3 at twice the volume, as the "
       "heat comes in. An adiabat falls to state 4 at 0.50 litre and 0.26 megapascal, and a vertical line drops back "
       "to state 1. The area inside is shaded. (b) The efficiency, from 0.3 to 0.8, against the compression ratio "
       "from 4 to 26. The Otto curve rises from 0.43 to 0.73, and the Diesel curve lies below it, from 0.33 to 0.68. "
       "A band from 8 to 12 marks petrol engines and a band from 12 to 24 marks diesel engines. A point marks the "
       "Otto cycle at 10, 0.602, and another the Diesel cycle at 18, 0.632.")


@figure("t1-06-diesel", size=(FULL, 2.5), panels=2, alt=ALT)
def diesel_fig(a, b):
    f = ph.Frame(a, (0, 0.62), (0, 6.5), box=(0, 0, 2.2, 1.9))
    f.axes("V", "p", "L", "MPa", xticks=[0, 0.2, 0.4, 0.6], yticks=[0, 2, 4, 6], grid=True, over=0.12)
    n = 200
    lo = [(V2 * L + i * (V1 - V2) * L / n, 0) for i in range(n + 1)]
    lo = [(v, LOW(v)) for v, _ in lo]
    hi = [(V3 * L + i * (V1 - V3) * L / n, 0) for i in range(n + 1)]
    hi = [(v, HIGH(v)) for v, _ in hi]
    top = [(V2 * L, P2 / 1e6)] + hi
    a.region([f(*p) for p in lo + top[::-1]], color="accent")
    for pts in (lo, top, [(V1 * L, P4 / 1e6), (V1 * L, P1 / 1e6)]):
        a.path([f(*p) for p in pts], color="accent", width=style.CURVE)
    mid_arrow(a, f, (0.21, LOW(0.21)), (0.19, LOW(0.19)))
    mid_arrow(a, f, (V2 * L, P2 / 1e6), (V3 * L, P2 / 1e6))
    mid_arrow(a, f, (0.19, HIGH(0.19)), (0.21, HIGH(0.21)))
    mid_arrow(a, f, (V1 * L, P4 / 1e6), (V1 * L, P1 / 1e6))
    for v, p, k, pos in ((V1, P1, "1", "below"), (V2, P2, "2", "left"), (V3, P2, "3", "above right"),
                         (V1, P4, "4", "above")):
        f.point(v * L, p / 1e6, r=1.9, color="ink")
        a.label(f(v * L, p / 1e6), k, pos=pos)
    a.caption = "the Diesel cycle"
    g = ph.Frame(b, (4, 26), (0.3, 0.8), box=(0, 0, 2.2, 1.9))
    g.axes("r", r"\eta", "", "", xticks=[5, 10, 15, 20, 25], yticks=[0.3, 0.4, 0.5, 0.6, 0.7, 0.8], grid=True,
           over=0.12)
    b.region([g(8, 0.3), g(12, 0.3), g(12, 0.8), g(8, 0.8)], color="muted", k=0.85)
    b.region([g(12, 0.3), g(24, 0.3), g(24, 0.8), g(12, 0.8)], color="muted", k=0.7)
    b.text(g(10, 0.31), "petrol", pos="above", size="footnotesize", gap=2)
    b.text(g(18, 0.31), "diesel", pos="above", size="footnotesize", gap=2)
    g.curve(otto, 4, 26, color="accent", width=style.CURVE)
    g.curve(diesel, 4, 26, color="ink", width=style.VECTOR)
    g.point(10, otto(10), color="accent", r=1.9)
    g.point(18, diesel(18), color="ink", r=1.9)
    b.text(g(6, otto(6)), "Otto", pos="above left", gap=3)
    b.text(g(6.5, diesel(6.5)), "Diesel", pos="below right", gap=3)
    b.caption = "the efficiency"
