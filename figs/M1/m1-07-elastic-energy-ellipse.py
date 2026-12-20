"""M1, Chapter 7, fig:elastic-energy-ellipse. The plane of the final velocities (v1f, v2f) of ex:elastic-two-carts:
m1 = 2.0 kg at 3.0 m/s, m2 = 1.0 kg at rest. The momentum line 2 v1 + v2 = 6, the energy ellipse v1^2 + v2^2/2 = 9
(K = 9.0 J), the two cuts (3, 0) and (1, 4), and the perfectly inelastic point (2, 2) inside."""

import math

from _m1_07 import Frame

from phb.figlib import FULL, figure, style

M1, M2, U = 2.0, 1.0, 3.0
P, K = M1 * U, 0.5 * M1 * U * U
for a, b in ((3.0, 0.0), (1.0, 4.0)):
    assert abs(M1 * a + M2 * b - P) < 1e-12 and abs(0.5 * M1 * a * a + 0.5 * M2 * b * b - K) < 1e-12
assert 0.5 * M1 * 4 + 0.5 * M2 * 4 < K

ALT = ("A graph with the final velocity of cart 1 across and the final velocity of cart 2 up, both in metres per "
       "second. An ellipse, centred at the origin, holds the points with the kinetic energy 9.0 joules. A straight "
       "line falling to the right holds the points with the momentum 6.0 kilogram metres per second. The line cuts "
       "the ellipse at (3.0, 0), labelled no collision, and at (1.0, 4.0), labelled elastic. The point (2.0, 2.0), "
       "labelled perfectly inelastic, lies on the line inside the ellipse.")

A, B = math.sqrt(2 * K / M1), math.sqrt(2 * K / M2)  # 3 and sqrt 18


@figure("m1-07-elastic-energy-ellipse", size=(FULL, 2.9), alt=ALT)
def ellipse(c):
    s = 0.55
    f = Frame(c, (-3.6, 5.4), (-4.7, 5.6), (0, 0, 9.0 * s, 10.3 * s))
    f.axes(xlabel=r"v_{1\mathrm{f}}\ (\mathrm{m/s})", ylabel=r"v_{2\mathrm{f}}\ (\mathrm{m/s})",
           xticks=(-3, -2, -1, 1, 2, 3), yticks=(-4, -2, 2, 4), xat=0, yat=0, over=0.3, grid=False,
           xticklabels=["", "-2", "-1", "1", "2", ""], yticklabels=["", "-2", "2", "4"])   # no number where the ellipse crosses
    c.curve([f(A * math.cos(t * 2 * math.pi / 240), B * math.sin(t * 2 * math.pi / 240)) for t in range(241)],
            color="accent")
    c.curve([f(x, P - M1 * x) for x in (0.4, 3.6)], color="ink", width=style.VECTOR)
    for (x, y), lab, pos in (((3.0, 0.0), r"\text{no collision}", "above right"),
                             ((1.0, 4.0), r"\text{elastic}", "above right")):
        c.point(f(x, y), r=2.2)
        c.label(f(x, y), lab, pos=pos, gap=3)
    # the point (2, 2) lies close inside the ellipse: its label goes outside, on a short leader
    c.point(f(2.0, 2.0), r=2.2)
    c.segment(f(2.1, 2.05), f(3.2, 2.6), color="muted", width=style.CONSTR)
    c.label(f(3.2, 2.6), r"\text{perfectly inelastic}", pos="right", gap=2)
    c.label(f(-2.0, 4.6), r"K = 9.0\ \mathrm{J}", pos="left", color="accent")
    c.label(f(3.3, -1.6), r"p = 6.0\ \mathrm{kg\,m/s}", pos="right")
