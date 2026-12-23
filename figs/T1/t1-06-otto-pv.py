"""T1, Chapter 6, fig:eng-otto-pv. The Otto cycle of ex:eng-otto on the p-V diagram.

0.0200 mol of air, gamma = 1.40, C_V = R/(gamma - 1), compression ratio r = 10. State 1: 0.50 L, 100 kPa, 300 K.
1 to 2 adiabatic squeeze to 0.050 L: 2511.9 kPa, 753.57 K. 2 to 3 heat in at a fixed volume up to 2500 K:
8333.3 kPa, Q_h = n C_V (T3 - T2) = 727.68 J. 3 to 4 adiabatic expansion back to 0.50 L: 331.76 kPa, 995.27 K.
4 to 1 heat out at a fixed volume, Q_c = n C_V (T4 - T1) = 289.69 J. The work, the shaded area, is 437.99 J, and
the efficiency 1 - 10^(-0.4) = 0.6019. Asserted: the four states, the two heats, the work by the trapezoid rule
on the two adiabats (to 0.01 J), and the efficiency.
"""

from _t1_06 import GAMMA, R, mid_arrow

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

V1, P1, T1, RATIO, T3 = 0.50e-3, 100e3, 300.0, 10, 2500.0
N = P1 * V1 / (R * T1)
CV = R / (GAMMA - 1)
V2 = V1 / RATIO
P2, T2 = P1 * RATIO ** GAMMA, T1 * RATIO ** (GAMMA - 1)
P3 = P2 * T3 / T2
P4, T4 = P3 / RATIO ** GAMMA, T3 / RATIO ** (GAMMA - 1)
QH, QC = N * CV * (T3 - T2), N * CV * (T4 - T1)


def work(k=4000):
    """The work of the turn: the area between the two adiabats, by the trapezoid rule."""
    h = (V1 - V2) / k
    s = 0.0
    for i in range(k):
        va, vb = V2 + i * h, V2 + (i + 1) * h
        s += 0.5 * h * ((P3 - P2) * ((V2 / va) ** GAMMA + (V2 / vb) ** GAMMA))
    return s


W = work()
assert round(N, 4) == 0.0200 and round(P2 / 1e3, 1) == 2511.9 and round(T2, 2) == 753.57
assert round(P3 / 1e3, 1) == 8333.3 and round(P4 / 1e3, 2) == 331.76 and round(T4, 2) == 995.27
assert round(QH, 2) == 727.68 and round(QC, 2) == 289.69 and abs(W - (QH - QC)) < 0.01
assert round(W / QH, 4) == round(1 - RATIO ** (1 - GAMMA), 4) == 0.6019

L = 1e3          # cubic metres to litres
LOW = lambda v: P1 * (V1 / (v / L)) ** GAMMA / 1e6       # the adiabat 1-2 in MPa against v in L
HIGH = lambda v: P4 * (V1 / (v / L)) ** GAMMA / 1e6      # the adiabat 3-4

ALT = ("A p-V diagram of the Otto cycle: the pressure from 0 to 9 megapascals against the volume from 0 to 0.6 litre. "
       "State 1 is at 0.50 litre and 0.10 megapascal. A curve, the adiabat, climbs steeply to state 2 at 0.050 litre "
       "and 2.51 megapascals. A vertical line goes up to state 3 at 8.33 megapascals, where the heat Q h comes in. A "
       "second adiabat falls to state 4 at 0.50 litre and 0.33 megapascal, and a vertical line drops back to state 1 "
       "as the heat Q c goes out. The area inside the loop, the work, is shaded.")


@figure("t1-06-otto-pv", size=(WIDE, 2.7), alt=ALT)
def otto_pv(c):
    f = ph.Frame(c, (0, 0.65), (0, 9), box=(0, 0, 3.3, 2.3))
    f.axes("V", "p", "L", "MPa", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], yticks=[0, 2, 4, 6, 8], grid=True,
           over=0.12)
    vs = [V2 * L + i * (V1 - V2) * L / 200 for i in range(201)]
    lo = [(v, LOW(v)) for v in vs]
    hi = [(v, HIGH(v)) for v in vs]
    c.region([f(*p) for p in lo + hi[::-1]], color="accent")
    c.path([f(*p) for p in lo], color="accent", width=style.CURVE)
    c.path([f(*p) for p in hi], color="accent", width=style.CURVE)
    c.path([f(V2 * L, P2 / 1e6), f(V2 * L, P3 / 1e6)], color="accent", width=style.CURVE)
    c.path([f(V1 * L, P4 / 1e6), f(V1 * L, P1 / 1e6)], color="accent", width=style.CURVE)
    mid_arrow(c, f, (0.21, LOW(0.21)), (0.19, LOW(0.19)))
    mid_arrow(c, f, (0.19, HIGH(0.19)), (0.21, HIGH(0.21)))
    mid_arrow(c, f, (V2 * L, P2 / 1e6), (V2 * L, P3 / 1e6))
    mid_arrow(c, f, (V1 * L, P4 / 1e6), (V1 * L, P1 / 1e6))
    for v, p, k, pos in ((V1, P1, "1", "below"), (V2, P2, "2", "left"), (V2, P3, "3", "above right"),
                         (V1, P4, "4", "above")):
        f.point(v * L, p / 1e6, r=1.9, color="ink")
        c.label(f(v * L, p / 1e6), k, pos=pos)
    c.arrow(f(0.2, 6.0), f(0.07, 6.0), color="ink", width=style.VECTOR)
    c.label(f(0.2, 6.0), r"Q_\mathrm{h}", pos="right", gap=2)
    c.arrow(f(0.51, 0.21), f(0.6, 0.21), color="ink", width=style.VECTOR)
    c.label(f(0.6, 0.21), r"Q_\mathrm{c}", pos="above", gap=3)
    c.label(f(0.165, 1.07), r"W_\mathrm{out}", pos="center")

