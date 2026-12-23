"""T1, Chapter 8, fig:ent-two-paths. Two reversible paths of 0.10 mol of air from A to B, their heats and their sums of dQ/T.

A: 300 K, 2.5 L, 99.8 kPa. B: 450 K, 5.0 L, 74.8 kPa. Path 1 expands at 300 K to 49.9 kPa and then warms at 5.0 L.
Path 2 warms at 2.5 L to 149.7 kPa and then expands at 450 K. The warming takes 311.8 J on both; the expansion takes
172.9 J on path 1 and 259.3 J on path 2, so the heats are 484.7 J and 571.1 J. The sums are 0.843 + 0.576 = 1.419 J/K
on both. Asserted in _t1_08.py.
"""

from _t1_08 import N, P1, P2, PA, PALE, PB, Q1, Q2, R, S_ROOM, S_WARM, SOFT, TA, TB, VA, VB, WARM, mid_arrow, rect

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three panels. (a) A p-V diagram with the volume from 0 to 6 litres and the pressure from 0 to 175 "
       "kilopascals. Point A lies at 2.5 litres and 100 kilopascals, point B at 5.0 litres and 75 kilopascals. Path "
       "1, solid, falls along an isotherm to 50 kilopascals below B and then rises to B. Path 2, dashed, rises from "
       "A to 150 kilopascals and then falls along a higher isotherm to B. (b) Two bars of heat: 485 joules on path 1 "
       "and 571 joules on path 2. The dark lower part, 312 joules for the warming, is the same, and the light upper "
       "part differs. (c) Two bars of the sum of heat over temperature: both 1.419 joules per kelvin, with equal "
       "dark and light parts.")


def stacks(c, pairs, totals, unit, scale):
    for i, ((lo, hi), text) in enumerate(zip(pairs, totals)):
        x = 0.1 + 0.55 * i
        rect(c, x, 0, x + 0.38, scale * lo, SOFT)
        rect(c, x, scale * lo, x + 0.38, scale * (lo + hi), PALE)
        c.label((x + 0.19, scale * (lo + hi)), text, pos="above", size="footnotesize", gap=2)
        c.label((x + 0.19, 0), str(i + 1), pos="below", size="footnotesize", gap=3)
    c.path([(0, 0), (1.13, 0)], color="ink", width=style.AXIS)
    c.label((0.56, 1.78), unit, pos="center", size="footnotesize")


@figure("t1-08-two-paths", size=(FULL, 2.4), panels=3, share=True, ratios=(1.9, 1, 1), alt=ALT)
def two_paths(a, b, c):
    f = ph.Frame(a, (0, 6), (0, 175), box=(0, 0, 1.8, 1.65))
    f.axes("V", "p", "L", "kPa", xticks=[0, 2, 4, 6], yticks=[0, 50, 100, 150], grid=False, over=0.12)
    lo, hi = (lambda v: N * R * TA / v), (lambda v: N * R * TB / v)
    f.curve(lo, VA, VB, color="accent", width=style.CURVE)
    a.path([f(VB, P1), f(VB, PB)], color="accent", width=style.CURVE)
    a.path([f(VA, PA), f(VA, P2)], color="ink", width=style.CURVE, dash="dashed")
    f.curve(hi, VA, VB, color="ink", width=style.CURVE, dash="dashed")
    mid_arrow(a, f, (3.4, lo(3.4)), (3.6, lo(3.6)))
    mid_arrow(a, f, (3.4, hi(3.4)), (3.6, hi(3.6)), color="ink")
    for v, p, k, pos in ((VA, PA, "A", "left"), (VB, PB, "B", "right")):
        f.point(v, p, r=1.9, color="ink")
        a.label(f(v, p), k, pos=pos)
    a.label(f(3.4, lo(3.4)), "1", pos="below left", size="footnotesize", gap=2)
    a.label(f(3.6, hi(3.6)), "2", pos="above right", size="footnotesize", gap=2)
    stacks(b, ((WARM, Q1 - WARM), (WARM, Q2 - WARM)), ("485", "571"), r"Q\ (\mathrm{J})", 1.4 / 571.1)
    stacks(c, ((S_WARM, S_ROOM), (S_WARM, S_ROOM)), ("1.419", "1.419"), r"\int \delta Q/T\ (\mathrm{J/K})", 1.4 / 1.65)
    a.caption, b.caption, c.caption = "two paths", "heat", "the sum"
