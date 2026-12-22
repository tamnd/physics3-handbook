"""Q1, Chapter 3, fig:bbr-three-solids. The heat capacities of diamond (Weber, data/Q1/weber1875-diamond), copper and
lead (JANAF C_p, data/Q1/janaf-heat-capacities) in units of 3R, against T/Theta_E on a logarithmic axis, with one
Einstein curve. Theta_E is 1296 K for diamond (the fit), 235.7 K for copper and 50.2 K for lead (each from the point
at 100 K). Lead is shown up to 400 K; the rows at 298.15 K are left out, since they lie on the rows at 300 K.
"""

import math

from _q1_03b import R3, THETA_CU, THETA_D, THETA_PB, einstein, solid, weber

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SETS = [("diamond", weber(), THETA_D, "series1"), ("copper", [p for p in solid("Cu") if p[0] != 298.15], THETA_CU,
                                                        "series2"),
        ("lead", [p for p in solid("Pb") if p[0] <= 400 and p[0] != 298.15], THETA_PB, "series4")]
assert [f"{c / R3:.2f}" for _, c in SETS[2][1]] == ["0.98", "1.04", "1.08", "1.11"]
assert f"{solid('Pb')[3][1] / R3:.3f}" == "1.077" and f"{solid('Cu')[1][1] / R3:.3f}" == "0.907"

ALT = ("A plot of the heat capacity over 3R, from 0 to 1.2, against T over the Einstein temperature from 0.1 to "
       "10 on a logarithmic axis. One S-shaped curve rises from near 0 at 0.15 to 0.92 at 1 and levels off at 1. "
       "Twelve dots for diamond lie near the curve from 0.17 to 0.97. Six open circles for copper lie on or a "
       "little above the curve from 0.42 to 2.5. Four squares for lead lie at 2 to 8, at 0.98, 1.04, 1.08 and "
       "1.11, all above the curve. A legend at the lower right names diamond, copper and lead.")


def square(c, p, s, color):
    c.region([(p[0] - s, p[1] - s), (p[0] + s, p[1] - s), (p[0] + s, p[1] + s), (p[0] - s, p[1] + s)],
             color=color, k=0.0, edge=color)


def mark(c, name, p, col):
    if name == "diamond":
        c.point(p, color=col, r=1.9)
    elif name == "copper":
        c.point(p, color=col, r=2.1, hollow=True)
    else:
        square(c, p, 0.07, col)


@figure("q1-03-three-solids", size=(FULL, 2.6), alt=ALT)
def three_solids(c):
    g = ph.Frame(c, (-1, 1), (0, 1.2), box=(0, 0, 9.0, 3.4))
    g.axes(r"T/\Theta_\mathrm{E}", r"C/3R", "", "", xticks=[-1, 0, 1], xticklabels=["0.1", "1", "10"],
           yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2])
    g.curve(lambda u: einstein(10 ** -u), -1, 1, color="muted", width=style.VECTOR)
    for name, pts, th, col in SETS:
        for t, cc in pts:
            mark(c, name, g(math.log10(t / th), cc / R3), col)
    for i, (name, _, _, col) in enumerate(SETS):
        p = g(0.35, 0.5 - 0.13 * i)
        mark(c, name, p, col)
        c.text(p + (0.15, 0), name, pos="right", size="footnotesize", color=col)
