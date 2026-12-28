"""M3, Chapter 5, fig:orb-mercury. The turn of Mercury's perihelion in arcseconds a century, as Clemence split it in
1947 (data set mercury-perihelion, via Berche and Medina, Table 2): the pull of each planet, Uranus, Neptune and the
Sun's flattening together, and the rest that the planets leave, 42.56 +- 0.94. The dashed line is the value of general
relativity, 42.98. The general precession of the equinoxes, 5025.6, is not drawn."""

import numpy as np

import _m3_05 as k
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T = k.mercury_table()
BARS = [("Venus", T["venus"][0]), ("Earth", T["earth"][0]), ("Mars", T["mars"][0]), ("Jupiter", T["jupiter"][0]),
        ("Saturn", T["saturn"][0]),
        ("Uranus, Neptune, Sun", T["uranus"][0] + T["neptune"][0] + T["sun_asphericity"][0]),
        ("the rest", T["remaining"][0])]
GR = T["relativity_corrected"][0]
assert round(sum(v for _, v in BARS[:6]), 3) == 531.509 and BARS[6][1] == 42.56 and GR == 42.98
H = 0.26
ALT = ("A bar chart of arcseconds a century, from 0 to 300, one bar for each cause. Venus 277.9, Earth 90.0, Mars 2.5, "
       "Jupiter 153.6, Saturn 7.3, Uranus, Neptune and the Sun together 0.2, and the rest 42.6 with an error bar. A "
       "dashed line at 43.0 for general relativity passes through the end of the last bar.")


@figure("m3-05-mercury", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def mercury(a):
    n = len(BARS)
    f = ph.Frame(a, (0, 320), (-0.6, n - 0.4), box=(0, 0, 3.0, 2.1))
    for x in (0, 100, 200, 300):
        a.path([f(x, -0.6), f(x, n - 0.4)], color="light", width=style.GRID)
        a.tick(f(x, -0.6), (0, 1))
        a.label(f(x, -0.6), f"{x}", pos="below", size="footnotesize", gap=2.6, tick=True)
    a.path([f(0, -0.6), f(330, -0.6)], color="ink", width=style.AXIS, arrow="->")
    a.label(f(330, -0.6), r"\Delta\varpi\;(\mathrm{arcsec/cy})", pos="below left", gap=12)
    for i, (name, v) in enumerate(BARS):
        y = n - 1 - i
        col = "series2" if name == "the rest" else "series1"
        a.region([f(0, y - H), f(v, y - H), f(v, y + H), f(0, y + H)], color=col, k=0.55, edge="ink")
        a.text(f(0, y), name, pos="left", gap=4)
        a.label(f(v, y), f"{v:.1f}", pos="right", size="footnotesize", gap=3 if i < n - 1 else 9)
    u = T["remaining"][1]
    a.path([f(42.56 - u, 0), f(42.56 + u, 0)], color="ink", width=style.CTRL)
    a.path([f(GR, -0.5), f(GR, 0.5)], color="ink", width=style.CTRL, dash="dashed")
    a.text(f(GR, 0.5), "relativity", pos="above right", gap=1)
