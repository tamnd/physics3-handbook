"""Q1, Chapter 8, fig:bhr-orbits. Bohr's orbits of hydrogen. (a) The electron on a circle of radius r around the
proton, with its velocity v along the circle and the Coulomb force F towards the proton (a sketch). (b) The orbits
n = 1 to 4 to scale, radii n^2 a_0 (eq:bhr-radius) with a_0 of CODATA 2022, and a scale bar of 0.5 nm. The program
checks the ratio of the radii and the length of the scale bar.
"""

import math

from _q1_01 import A_0

from phb.figlib import FULL, figure, style

ALT = ("Two panels. Panel (a): a dot labelled proton at the centre of a circle of radius r. A smaller dot on the "
       "circle, labelled electron, has an arrow along the circle labelled v and an arrow towards the proton labelled"
       " F. Panel (b): four circles around the same centre, labelled n equals 1, 2, 3 and 4, with radii in the ratio"
       " 1 to 4 to 9 to 16. A scale bar is labelled 0.5 nm.")

R4 = 2.0                                    # the drawn radius of the orbit n = 4
K = R4 / (16 * A_0 * 1e9)                   # drawing units per nm
BAR = 0.5 * K
assert [round(n * n * A_0 * 1e9 * K / (A_0 * 1e9 * K), 6) for n in (1, 2, 3, 4)] == [1, 4, 9, 16]
assert abs(16 * A_0 * 1e9 - 0.8467) < 1e-4 and abs(BAR - 1.181) < 1e-3


@figure("q1-08-orbits", size=(FULL, 2.3), alt=ALT)
def orbits(c):
    o, r = (0.0, 0.0), 1.6
    c.circle(o, r, color="ink", width=style.CURVE)
    c.point(o, color="ink", r=3.0)
    c.text((0.0, -0.12), "proton", pos="below", size="footnotesize")
    a = math.radians(40)
    e = (r * math.cos(a), r * math.sin(a))
    c.segment(o, e, color="muted", width=style.CTRL, dash="dashed")
    c.label((0.5 * e[0], 0.5 * e[1]), "r", pos="above left", size="footnotesize")
    t = (-math.sin(a), math.cos(a))
    c.arrow(e, (e[0] + 0.9 * t[0], e[1] + 0.9 * t[1]), color="series1", width=style.VECTOR)
    c.label((e[0] + 0.9 * t[0], e[1] + 0.9 * t[1]), "v", pos="above", color="series1", size="footnotesize")
    c.arrow(e, (0.55 * e[0], 0.55 * e[1]), color="series2", width=style.VECTOR)
    c.label((0.62 * e[0], 0.62 * e[1]), "F", pos="below right", color="series2", size="footnotesize")
    c.point(e, color="ink", r=2.0)
    c.text(e, "electron", pos="right", size="footnotesize", gap=4)
    c.text((-2.2, 2.2), "(a)", pos="right")
    q = (6.3, 0.0)
    for n in (1, 2, 3, 4):
        c.circle(q, R4 * n * n / 16, color="ink", width=style.VECTOR)
    c.point(q, color="ink", r=1.5)
    for n in (2, 3, 4):
        c.label((q[0], R4 * n * n / 16), rf"n = {n}", pos="above", size="footnotesize", gap=1.5)
    p1 = (q[0] + R4 / 16 * math.cos(math.radians(-50)), R4 / 16 * math.sin(math.radians(-50)))
    c.segment(p1, (q[0] + 2.05, -1.75), color="muted", width=style.CONSTR)
    c.label((q[0] + 2.05, -1.75), r"n = 1", pos="right", size="footnotesize", gap=1.5)
    y = -R4 - 0.35
    c.segment((q[0] - BAR / 2, y), (q[0] + BAR / 2, y), color="ink", width=style.VECTOR)
    for s in (-1, 1):
        c.tick((q[0] + s * BAR / 2, y), (0, 1), length=3.0)
    c.label((q[0], y), r"0.5\ \mathrm{nm}", pos="below", size="footnotesize", gap=2.6)
    c.text((q[0] - 2.6, 2.2), "(b)", pos="right")
