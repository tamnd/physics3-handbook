"""Q2, Chapter 2, fig:sst-ammonia. The two forms of the ammonia molecule, and the energy against the height u of the
nitrogen atom. The curve is the quartic V (1 - (u/u0)^2)^2 with the measured barrier V = 0.25 eV and the measured
height u0 = 0.038 nm; its levels are computed on a grid with the reduced mass 2.487 u.
"""

import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import EPS  # noqa: E402
from _q2_02b import rung  # noqa: E402

TOP, U0, MASS, STEP = 0.25, 0.038, 2.4866 * 1822.888, 0.0005


def energy(u):
    return TOP * (1 - (u / U0) ** 2) ** 2


GRID = [energy(-0.075 + j * STEP) for j in range(1, 300)]
LEVELS = [rung(n, GRID, EPS / MASS / STEP ** 2, 0, 1) for n in (1, 2, 3, 4)]
assert LEVELS[1] - LEVELS[0] < 0.0005 and 0.004 < LEVELS[3] - LEVELS[2] < 0.01 and LEVELS[3] < TOP
ALT = ("Panel a: two drawings of the molecule. Three small balls, the hydrogen atoms, form a flat triangle, seen "
       "from the side. A larger ball, the nitrogen atom, is joined to them by three lines. It is above the "
       "triangle in the left drawing and below it in the right one. Panel b: a curve with two valleys at minus "
       "38 and 38 picometres and a hill of 0.25 electronvolts between them. One pair of levels, drawn as one "
       "line, lies at 0.07 in both valleys. A second pair, two lines close together, lies at 0.20.")


@figure("q2-02-ammonia", size=(FULL, 2.4), panels=2, alt=ALT)
def ammonia(a, b):
    for x, s in ((1.2, 1), (4.4, -1)):
        hs = [(x - 0.95, 0.12), (x + 0.95, 0.12), (x + 0.15, -0.32)]
        n = (x, 0.95 * s)
        order = hs if s > 0 else hs[:2]
        if s < 0:
            a.segment(hs[2], n, color="ink", width=style.CURVE)
        for h in order:
            a.segment(h, n, color="ink", width=style.CURVE)
        a.path([*hs, hs[0]], color="muted", width=style.CTRL, dash="dashed")
        for h in hs:
            a.circle(h, 0.17, color="ink", fill="white", width=style.VECTOR)
        a.circle(n, 0.27, color="accent", fill="accent!50", width=style.VECTOR)
        a.label((x + 0.27, n[1]), r"\mathrm{N}", pos="right", gap=4)
        a.label((x + 1.12, 0.12), r"\mathrm{H}", pos="right", gap=3)
    g = ph.Frame(b, (-66, 66), (0, 0.45), box=(0, 0, 5.0, 3.6))
    g.axes("u", "U", "pm", "eV", xticks=[-38, 0, 38], yticks=[0, 0.1, 0.2, 0.3, 0.4], over=(0.15, 0.2))
    g.curve(lambda u: energy(u / 1000), -57.2, 57.2, n=240, color="ink")
    for e in LEVELS:
        root = (e / TOP) ** 0.5
        lo, hi = 38 * (1 - root) ** 0.5, 38 * (1 + root) ** 0.5
        for s in (1, -1):
            b.segment(g(s * lo, e), g(s * hi, e), color="accent", width=style.VECTOR)
    a.caption, b.caption = "two forms", "the energy"
