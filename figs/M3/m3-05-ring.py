"""M3, Chapter 5, fig:orb-ring. The turn of Mercury's perihelion from each planet, in arcseconds a century: the
planet spread into a ring round its orbit, to the leading order (3 pi/2)(m/M)(a/a_p)^3 in each orbit (light), and
for the whole ring, computed by following Mercury (mid), against Clemence's values (grey). The ring is too rough for
Venus to the leading order, since Venus is not far from Mercury: a/a_p = 0.535."""

import numpy as np

import _m3_05 as k
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T = k.mercury_table()
KEY = {"Venus": "venus", "Earth": "earth", "Mars": "mars", "Jupiter": "jupiter", "Saturn": "saturn"}
ROWS = [(nm, k.ring_leading(r, ap), k.ring_exact(r, ap), T[KEY[nm]][0]) for nm, r, ap, _ in k.PLANETS]
LEAD = {r[0]: r[1] for r in ROWS}
EXACT = {r[0]: r[2] for r in ROWS}
assert round(LEAD["Venus"]) == 151 and round(LEAD["Jupiter"]) == 159
assert abs(EXACT["Venus"] - 292.8) < 1.0 and abs(EXACT["Jupiter"] - 157.0) < 0.5 and abs(EXACT["Earth"] - 95.9) < 0.5
H = 0.12
ALT = ("A bar chart with three bars for each of Venus, Earth, Mars, Jupiter and Saturn, in arcseconds a century from "
       "0 to 300, and a key on the right for the three kinds of bar. For Venus the leading term gives 151, the whole ring 293 and Clemence 278. For Earth 71, 96 and "
       "90. For Mars about 2 each. For Jupiter 159, 157 and 154. For Saturn about 7 or 8 each.")


@figure("m3-05-ring", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def ring(a):
    n = len(ROWS)
    f = ph.Frame(a, (0, 320), (-0.6, n - 0.4), box=(0, 0, 3.0, 2.1))
    for x in (0, 100, 200, 300):
        a.path([f(x, -0.6), f(x, n - 0.4)], color="light", width=style.GRID)
        a.tick(f(x, -0.6), (0, 1))
        a.label(f(x, -0.6), f"{x}", pos="below", size="footnotesize", gap=2.6, tick=True)
    a.path([f(0, -0.6), f(330, -0.6)], color="ink", width=style.AXIS, arrow="->")
    a.label(f(330, -0.6), r"\Delta\varpi\;(\mathrm{arcsec/cy})", pos="below left", gap=12)
    for i, (name, lead, exact, cl) in enumerate(ROWS):
        y = n - 1 - i
        for dy, v, col, kk in ((H * 2.2, lead, "series1", 0.75), (0.0, exact, "series1", 0.3),
                               (-H * 2.2, cl, "ink", 0.45)):
            a.region([f(0, y + dy - H), f(v, y + dy - H), f(v, y + dy + H), f(0, y + dy + H)], color=col, k=kk,
                     edge="ink")
        a.text(f(0, y), name, pos="left", gap=4)
    # a key in the empty space right of the bars of Earth and Jupiter
    for yk, word, col, kk in ((2.4, "leading term", "series1", 0.75), (1.8, "whole ring", "series1", 0.3),
                              (1.2, "Clemence", "ink", 0.45)):
        a.region([f(205, yk - H), f(230, yk - H), f(230, yk + H), f(205, yk + H)], color=col, k=kk, edge="ink")
        a.text(f(230, yk), word, pos="right", gap=4)
