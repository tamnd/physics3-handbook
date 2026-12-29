"""F5, Chapter 9, fig:bvp-cable. Shooting the hanging cable y'' = k sqrt(1 + y'^2) between towers 300 m apart.

(a) As Example_cable of shoot_test.go (shoot of _f5_09, 100 RK4 steps), the height of the cable for the starting
slopes s = 0 (dotted) and s = -0.2 (dashed), which end 30.100 m above and 29.705 m below the far tower, and for the
slope s = -0.100167 the secant method returns (accent), whose sag in the middle is 7.5063 m. (b) The miss m(s), the
height at the far tower, for s from -0.25 to 0.05 (accent), with the two first shots as dots, the secant through
them (dashed), and its zero, the first secant step s = -0.10066 (hollow dot), whose miss is -0.148 m.
"""

import math

from _f5_09 import secant, shoot, shoot_path

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K, L = 1 / 1500, 300.0


def f(x, y, yp):
    return K * math.sqrt(1 + yp * yp)


def miss(s):
    return shoot(f, 0, L, 0, s, 100)[0]


M0, M1 = miss(0), miss(-0.2)
S, NS, SEEN = secant(miss, 0, -0.2, 1e-12, 50)
assert (f"{M0:.3f}", f"{M1:.3f}") == ("30.100", "-29.705")
assert (f"{S:.12f}", NS, f"{-math.sinh(K * L / 2):.12f}") == ("-0.100166750020", 5, "-0.100166750020")
S1 = SEEN[0]
assert f"{S1:.5f}" == "-0.10066" and abs(miss(S1)) < 0.15 and f"{miss(S1):.3f}" == "-0.148"
assert f"{math.sinh(K * L / 2):.4f}" == "0.1002"
PATHS = {s: shoot_path(f, 0, L, 0, s, 100) for s in (0, -0.2, S)}
SAG = -min(PATHS[S][1])
assert f"{SAG:.4f}" == "7.5063" and f"{K * L * L / 8:.4f}" == "7.5000"
SS = [-0.25 + i * 0.3 / 60 for i in range(61)]
MS = [miss(s) for s in SS]
SLOPE = (MS[-1] - MS[0]) / (SS[-1] - SS[0])
assert 298 < SLOPE < 301 and f"{MS[0]:.1f}" == "-44.5" and f"{MS[-1]:.1f}" == "45.2"

ALT = ("Two plots side by side. Left, the height y from -35 to 35 m against x from 0 to 300 m. Three curves start "
       "at the origin: a dotted one, labelled s = 0, rises to about 30 at x = 300; a dashed one, labelled s = -0.2, "
       "falls to about -30; an accent curve sags to about -7.5 at x = 150 and comes back to 0 at x = 300, where a "
       "dot marks the far tower. Right, the miss m from -50 to 50 m against s from -0.25 to 0.05. An accent line "
       "rises nearly straight from about -44 to about 45. Two black dots on it, at s = -0.2 and s = 0, are joined "
       "by a dashed line that lies almost on it. A hollow dot on the s axis near -0.1 marks where the dashed line "
       "crosses zero.")


@figure("f5-09-cable", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def cable_fig(a, b):
    g = ph.Frame(a, (0, 310), (-35, 35), box=(0, 0, 2.3, 1.8))
    g.axes("x", "y", "m", "m", xticks=[0, 100, 200, 300], yticks=[-30, -15, 0, 15, 30], grid=False, xat=-35)
    a.segment(g(0, 0), g(310, 0), color="muted", width=style.CTRL)
    for s, dash in ((0, "dotted"), (-0.2, "dashed")):
        xs, ys, _ = PATHS[s]
        g.curve((xs, ys), color="ink", width=style.CTRL, dash=dash)
    xs, ys, _ = PATHS[S]
    g.curve((xs, ys), color="accent", width=style.CURVE)
    g.point(300, 0, r=1.9)
    a.label(g(120, 12), "s = 0", pos="above left")
    a.label(g(120, -24), "s = -0.2", pos="below left")
    a.label(g(150, -7.5), "s = -0.100167", pos="below", color="accent")
    a.caption = "the shots"
    h = ph.Frame(b, (-0.26, 0.06), (-50, 50), box=(0, 0, 2.3, 1.8))
    h.axes("s", "m", "", "m", xticks=[-0.25, -0.2, -0.15, -0.1, -0.05, 0, 0.05],
           xticklabels=["", "-0.2", "", "-0.1", "", "0", ""], yticks=[-40, -20, 0, 20, 40], grid=False,
           xat=-50, yat=-0.26)
    b.segment(h(-0.26, 0), h(0.06, 0), color="muted", width=style.CTRL)
    h.curve((SS, MS), color="accent", width=style.CURVE)
    k = (M0 - M1) / 0.2
    h.curve(([-0.25, 0.05], [M1 + k * (-0.05), M1 + k * 0.25]), color="ink", width=style.CTRL, dash="dashed")
    h.point(0, M0, r=1.9)
    h.point(-0.2, M1, r=1.9)
    h.point(S1, 0, r=1.9, hollow=True)
    b.label(h(0, M0), "s = 0", pos="above left")
    b.label(h(-0.2, M1), "s = -0.2", pos="below right")
    b.text(h(S1, 0), "first step", pos="above left")
    b.caption = "the miss"
