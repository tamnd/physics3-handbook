"""Q1, Chapter 11, fig:dbw-thomson-fit. The inner rings of G. P. Thomson (Proc. R. Soc. A 117, 600, 1928, page 603;
data/Q1/thomson1927): the diameter D at 32.5 cm from the film against x = 1/sqrt(P (1 + e P/(2 m c^2))), for
aluminium (dots) and gold (open circles). (a) The lines through the origin D = k x with k the mean of the ratios
D/x: 434.2 cm V^(1/2) for aluminium and 399.4 for gold. (b) The residuals D - k x in mm. The program checks the two
means and the residuals: all within 0.8 mm except the aluminium plate at 17 500 V, 1.5 mm below its line.
"""

import math

from _q1_01 import C, E, M_E, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: the ring diameter D in cm, from 0 to 3.5, against 1 over the square root of the "
       "voltage with the correction of relativity, from 0 to 0.008. Dots for aluminium and open circles for gold, "
       "between 0.004 and 0.0075, each set with a straight line from the origin; the aluminium line is a little "
       "steeper. Panel b: the residuals of the points from their lines in mm, from minus 2 to 2, against the same "
       "axis. All lie within 0.8 mm of zero except one aluminium dot at 0.0075, 1.5 mm below.")

MC2 = M_E * C ** 2 / E
DATA = {f: [(1 / math.sqrt(float(r["P_volt"]) * (1 + float(r["P_volt"]) / (2 * MC2))), float(r["D_cm"]))
            for r in rows("thomson1927", "rings") if r["film"] == f] for f in ("Al", "Au")}
K = {f: sum(d / x for x, d in v) / len(v) for f, v in DATA.items()}
assert (round(K["Al"], 1), round(K["Au"], 1)) == (434.2, 399.4)
RES = {f: [(x, 10 * (d - K[f] * x)) for x, d in v] for f, v in DATA.items()}
worst = min(RES["Al"], key=lambda p: p[1])
assert round(worst[1], 1) == -1.5 and round(1 / worst[0] ** 2 / (1 + 17500 / (2 * MC2))) == 17500
assert all(abs(r) < 0.8 for f in RES for x, r in RES[f] if (x, r) != worst)


@figure("q1-11-thomson-fit", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def thomson_fit(a, b):
    g = ph.Frame(a, (0, 0.008), (0, 3.5), box=(0, 0, 2.9, 2.2))
    g.axes("x", "D", r"V^{-1/2}", "cm", xticks=(0, 0.002, 0.004, 0.006, 0.008), yticks=(0, 1, 2, 3), grid=False)
    for f, hollow in (("Al", False), ("Au", True)):
        g.curve(([0, 0.008], [0, K[f] * 0.008]), color="muted" if hollow else "ink", width=style.VECTOR,
                dash="dashed" if hollow else "solid")
        for x, d in DATA[f]:
            g.point(x, d, color="accent", hollow=hollow, r=2.0)
    a.text(g(0.0072, K["Al"] * 0.0072), "Al", pos="above left", size="footnotesize", gap=4)
    a.text(g(0.0079, K["Au"] * 0.0079), "Au", pos="below right", size="footnotesize", gap=4)
    a.caption = r"$D$ against $x = 1/\sqrt{P(1 + eP/2m_\mathrm{e}c^2)}$"
    h = ph.Frame(b, (0, 0.008), (-2, 2), box=(0, 0, 2.9, 2.2))
    h.axes("x", r"D - kx", r"V^{-1/2}", "mm", xticks=(0, 0.002, 0.004, 0.006, 0.008), yticks=(-2, -1, 0, 1, 2),
           grid=False, xat=-2)
    h.curve(([0, 0.008], [0, 0]), color="muted", width=style.CONSTR)
    for f, hollow in (("Al", False), ("Au", True)):
        for x, r in RES[f]:
            h.point(x, r, color="accent", hollow=hollow, r=2.0)
    b.caption = "residuals"
