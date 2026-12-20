"""M1, Chapter 12, fig:same-a-orbits. Orbits with one semi-major axis have one energy and one curve of speed.

(a) Three orbits about one focus F with a = 1 (G M = 1, m = 1): the circle e = 0 and the ellipses e = 0.5 and e = 0.8,
with the periapsis on +x. By eq:orbit-energy-axis they have the same energy -G M m / (2a), and by eq:kepler-third-law
the same period. (b) The vis-viva equation v^2 = G M (2/r - 1/a) gives one curve of speed against distance for all
three, in units of the circular speed v_c = sqrt(G M / a) at r = a. Each orbit runs along this curve between its
r_p = a (1 - e) and r_a = a (1 + e) (the dots). The program computes the speed at each point of each orbit from the
conic r = p / (1 + e cos theta) and the angular momentum sqrt(G M p), and checks that the energy v^2/2 - 1/r is -1/2
everywhere, that the speeds follow the vis-viva curve, and that v_p / v_a = r_a / r_p (the law of areas).
"""

import math

import numpy as np
from _m1_12 import ellipse

from phb.figlib import FULL, figure, style

A = 1.0
ES = (0.0, 0.5, 0.8)


def vis_viva(r):
    return math.sqrt(2 / r - 1 / A)


for e in ES:
    p = A * (1 - e * e)
    h = math.sqrt(p)
    for th in np.linspace(-math.pi, math.pi, 37):
        r = p / (1 + e * math.cos(th))
        drdth = p * e * math.sin(th) / (1 + e * math.cos(th)) ** 2
        v2 = (h / r ** 2) ** 2 * (drdth ** 2 + r ** 2)
        assert abs(0.5 * v2 - 1 / r + 0.5 / A) < 1e-12
        assert abs(math.sqrt(v2) - vis_viva(r)) < 1e-12
    rp, ra = A * (1 - e), A * (1 + e)
    assert abs(vis_viva(rp) / vis_viva(ra) - ra / rp) < 1e-12

ALT = ("Two panels. Left: a circle and two ellipses, e = 0.5 and e = 0.8, all with the same semi-major axis and one "
       "focus F; the more eccentric ellipse reaches closer to F and farther from it. Right: one falling curve of speed "
       "against distance, v over v_c against r over a. Dots on it mark where each orbit is nearest and farthest: "
       "the circle at the single point 1, 1, the ellipse e = 0.5 between 0.5 and 1.5, and e = 0.8 between 0.2 and 1.8.")


@figure("m1-12-same-a-orbits", size=(FULL, 2.5), panels=2, share=False, ratios=(1.05, 1), alt=ALT)
def same_a_orbits(pa, pb):
    pa.view(-2.45, 1.15, -1.1, 1.1)
    for e, col, w in ((0.0, "muted", style.VECTOR), (0.5, "ink", style.VECTOR), (0.8, "ink", style.VECTOR)):
        pts = ellipse(A, e, n=361)
        pa.path(np.vstack([pts, pts[:1]]), color=col, width=w)
    pa.point((0, 0), r=2.4)
    pa.label((0, 0), "F", pos="below left")
    pa.label((math.cos(math.pi / 4), math.sin(math.pi / 4)), "e=0", pos="above right", color="muted")
    th = math.radians(-140)
    r5 = 0.75 / (1 + 0.5 * math.cos(th))
    pa.label((r5 * math.cos(th), r5 * math.sin(th)), "e=0.5", pos="below left")
    pa.label((-1.8, 0.0), "e=0.8", pos="left")
    pa.caption = "the same semi-major axis"
    pb.aspect = "auto"
    pb.view(-0.25, 2.35, -0.45, 3.65)
    pb.axes(0, 2.0, 0, 3.2, xlabel="r/a", ylabel="v/v_c", xticks=(0.5, 1, 1.5, 2), yticks=(1, 2, 3), over=0.15)
    pb.segment((1, 0), (1, 1), color="muted", width=style.CONSTR, dash="dashed")
    pb.segment((0, 1), (1, 1), color="muted", width=style.CONSTR, dash="dashed")
    pb.function(vis_viva, 2 / (1 + 3.2 ** 2), 2.0, n=400, color="accent", width=style.CURVE)
    for e in ES:
        for r in {A * (1 - e), A * (1 + e)}:
            pb.point((r, vis_viva(r)), r=2.0)
    pb.label((0.2, vis_viva(0.2)), "e=0.8", pos="right")
    pb.label((0.5, vis_viva(0.5)), "e=0.5", pos="right")
    pb.label((1.0, 1.0), "e=0", pos="above right")
    pb.label((1.5, vis_viva(1.5)), "e=0.5", pos="above right")
    pb.label((1.8, vis_viva(1.8)), "e=0.8", pos="above right")
    pb.caption = "one curve of speed"
