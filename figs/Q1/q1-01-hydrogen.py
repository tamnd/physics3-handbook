"""Q1, Chapter 1, fig:cri-hydrogen. C_V/R of hydrogen gas from 15 K to 3000 K, on a log axis of the temperature.

Below 300 K: normal hydrogen at 1 kPa from the NIST WebBook (data/Q1/webbook-h2), drawn every 15 K. From 300 K: the
ideal gas of the JANAF table H-050 (data/Q1/janaf-heat-capacities), C_V = C_p - R. The program checks the plateaus
of the alt text: 1.5 up to 60 K, near 2.5 from 300 K to 1000 K, and near 3.5 at 3000 K.
"""

import math

from _q1_01 import R, log_ticks, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

WB = [(float(r["T_K"]), float(r["Cv_J_molK"]) / R) for r in rows("webbook-h2", "h2-isobar")]
JA = [(float(r["T_K"]), (float(r["Cp_J_molK"]) - R) / R) for r in rows("janaf-heat-capacities", "h2")]
WB_LOW = [p for p in WB if p[0] < 300 and round(p[0]) % 15 == 0]
JA_USE = [p for p in JA if p[0] <= 3000 and (p[0] <= 1000 or round(p[0]) % 200 == 0)]
assert all(abs(v - 1.5) < 0.02 for t, v in WB if t <= 60)
assert all(2.40 < v < 2.70 for t, v in JA if 300 <= t <= 1000)
assert abs(dict(JA)[3000.0] - 3.46) < 0.01
assert abs(dict(WB)[300.0] - dict(JA)[300.0]) < 0.01

ALT = ("A plot of C V over R of hydrogen gas against the temperature on a log axis from 10 K to 3000 K. Dashed "
       "horizontal lines mark 3 halves, 5 halves and 7 halves. Points from the NIST WebBook below 300 K and from"
       " the JANAF tables above 300 K. The curve is flat at 1.5 up to about 60 K, rises to near 2.5 between 100 "
       "K and 400 K, stays near 2.5 to about 1000 K, and rises towards 3.5 at 3000 K. Labels name the plateaus: "
       "translation only, plus rotation, plus vibration.")


@figure("q1-01-hydrogen", size=(FULL, 2.4), alt=ALT)
def hydrogen(c):
    g = ph.Frame(c, (1, math.log10(3000)), (1, 4), box=(0, 0, 9.0, 3.0))
    c.path([g(1, 1), g(math.log10(3000), 1) + (0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([g(1, 1), g(1, 4) + (0, 0.3)], color="ink", width=style.AXIS, arrow="->")
    log_ticks(c, g, 1, 3, 1, labels={1: "10", 2: "100", 3: "1000"})
    for y in (1, 2, 3, 4):
        c.tick(g(1, y), (1, 0))
        c.label(g(1, y), str(y), pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label(g(math.log10(3000), 1) + (0.3, 0), r"T\ (\mathrm{K})", pos="right", gap=3)
    c.label(g(1, 4) + (0, 0.3), r"C_V/R", pos="right", gap=4)
    for y, lab in ((1.5, r"3/2"), (2.5, r"5/2"), (3.5, r"7/2")):
        c.segment(g(1, y), g(math.log10(3000), y), color="muted", width=style.CTRL, dash="dashed")
        c.label(g(math.log10(3000), y), lab, pos="right", size="footnotesize")
    for t, v in WB_LOW:
        g.point(math.log10(t), v, color="series1", r=2.0)
    for t, v in JA_USE:
        g.point(math.log10(t), v, color="series2", r=2.0, hollow=True)
    c.text(g(1.45, 1.5) + (0, 0.12), "translation only", pos="above", size="footnotesize")
    c.text(g(2.75, 2.6) + (0, 0.12), "plus rotation", pos="above", size="footnotesize")
    c.text(g(3.3, 3.5) + (0, 0.12), "plus vibration", pos="above left", size="footnotesize")
    c.text(g(1.9, 3.7), "NIST WebBook", pos="right", size="footnotesize", color="series1")
    c.text(g(1.9, 3.35), "JANAF", pos="right", size="footnotesize", color="series2")
    g.point(1.85, 3.7, color="series1", r=2.0)
    g.point(1.85, 3.35, color="series2", r=2.0, hollow=True)
