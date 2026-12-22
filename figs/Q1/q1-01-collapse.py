"""Q1, Chapter 1, fig:cri-collapse. The collapse of a classical hydrogen atom.

From the Larmor formula and the energy of a circular orbit, r^3 = a_0^3 - 4 r_e^2 c t, so r = a_0 (1 - t/t_c)^(1/3)
with t_c = a_0^3 / (4 r_e^2 c). The program checks t_c = 15.6 ps, the first orbit frequency 6.58e15 per second,
and the number of turns before the collapse, omega_0 t_c / pi, about 200 000. Panel a draws the spiral with 12 turns.
"""

import math

from _q1_01 import A_0, C, E, EPS_0, M_E

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R_E = E ** 2 / (4 * math.pi * EPS_0 * M_E * C ** 2)
T_C = A_0 ** 3 / (4 * R_E ** 2 * C)
OMEGA_0 = math.sqrt(E ** 2 / (4 * math.pi * EPS_0 * M_E * A_0 ** 3))
TURNS = OMEGA_0 * T_C / math.pi
assert f"{T_C * 1e12:.1f}" == "15.6"
assert f"{OMEGA_0 / (2 * math.pi):.3g}" == "6.58e+15"
assert 1.9e5 < TURNS < 2.2e5

ALT = ("Two panels. Panel a: a spiral path of an electron around a proton at the centre, starting on a circle of"
       " radius a 0 and winding inwards to the centre; the turns are drawn far fewer than the real number. Panel"
       " b: the radius r over a 0 against the time from 0 to 16 picoseconds. The curve starts at 1, falls "
       "slowly, then drops steeply to 0 at 15.6 picoseconds.")


def r_of(s: float) -> float:
    """r / a_0 at the time s = t / t_c."""
    return max(0.0, 1 - s) ** (1 / 3)


@figure("q1-01-collapse", size=(FULL, 2.4), panels=2, ratios=(1, 1.4), share=False, alt=ALT)
def collapse(a, b):
    # the spiral: the angle grows as the true one, 2 omega_0 t_c (1 - sqrt(1 - s)), scaled to 12 turns
    pts = []
    for k in range(4001):
        s = k / 4000 * 0.99999
        phi = 2 * math.pi * 12 * (1 - math.sqrt(1 - s))
        r = r_of(s)
        pts.append((r * math.cos(phi), r * math.sin(phi)))
    a.circle((0, 0), 1.0, color="muted", width=style.CTRL, dash="dashed")
    a.path(pts, color="accent", width=style.CTRL)
    a.circle((0, 0), 0.05, color="ink", fill="ink", width=style.CTRL)
    a.label((1.0, 0), r"a_0", pos="right", size="footnotesize")
    a.caption = "path, 12 of the turns"

    g = ph.Frame(b, (0, 16), (0, 1.1), box=(0, 0, 4.4, 2.6))
    g.axes("t", r"r/a_0", "ps", "", xticks=[0, 4, 8, 12, 16], yticks=[0, 0.5, 1])
    tc = T_C * 1e12
    g.curve(lambda t: r_of(t / tc), 0, tc, color="accent", n=600)
    b.segment(g(tc, 0), g(tc, 0.75), color="muted", width=style.CTRL, dash="dashed")
    b.label(g(tc, 0.75), rf"{tc:.1f}\ \mathrm{{ps}}", pos="right", size="footnotesize")
    b.caption = "radius"
