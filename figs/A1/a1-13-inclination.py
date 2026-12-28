"""A1, Chapter 13, fig:exo-inclination. The inclination of an orbit, and how far the true mass can exceed the
minimum mass.

Left: the orbit seen from the side. The plane of the sky is the dashed vertical line through the star, the line of
sight runs horizontally to the observer on the left, and the orbit is tilted by i from the plane of the sky. The
star's velocity v_star lies in the plane of the orbit, and its part along the line of sight is v_star sin i.

Right: for orbits turned at random, the chance that i < i0 is 1 - cos i0. The true mass exceeds m sin i by more
than the factor f when sin i < 1/f, with the chance 1 - sqrt(1 - 1/f^2). Marked: f = 1/sin 60 deg = 1.155 with the
chance 0.5, and f = 2 with 1 - cos 30 deg = 0.134 (the text: half of all orbits, and 13 percent).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def share(f: float) -> float:
    return 1 - math.sqrt(1 - 1 / (f * f))


F60 = 1 / math.sin(math.radians(60))
assert abs(share(F60) - 0.5) < 1e-12 and abs(share(2.0) - 0.134) < 0.0005
I_DRAW = math.radians(55)

ALT = ("Left: a side view of an orbit. A dashed vertical line through the star is the plane of the sky; the orbit "
       "is a line through the star tilted by the angle i from it. An arrow along the orbit is the star's velocity, "
       "and a horizontal arrow toward the observer on the left is its part along the line of sight, v sin i. "
       "Right: a graph of the share of orbits against the factor by which the true mass exceeds the minimum mass, "
       "from 1 to 4. The curve falls from 1 at a factor of 1 to 0.5 at 1.15, marked, to 0.13 at 2, marked, and to "
       "0.03 at 4.")


@figure("a1-13-inclination", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def inclination(c):
    o = (1.6, 1.5)
    c.path([(o[0], o[1] - 1.3), (o[0], o[1] + 1.3)], color="muted", width=style.CONSTR, dash="dashed")
    d = (math.sin(I_DRAW), math.cos(I_DRAW))
    c.path([(o[0] - 1.35 * d[0], o[1] - 1.35 * d[1]), (o[0] + 1.35 * d[0], o[1] + 1.35 * d[1])], color="ink",
           width=style.VECTOR)
    c.point(o, color="ink", r=2.2)
    v = (-0.95 * d[0], -0.95 * d[1])
    c.arrow(o, (o[0] + v[0], o[1] + v[1]), color="accent", width=style.VECTOR)
    c.label((o[0] + v[0], o[1] + v[1]), r"v_\star", pos="below right")
    c.path([(o[0] + v[0], o[1] + v[1]), (o[0] + v[0], o[1])], color="muted", width=style.CTRL, dash="dashed")
    c.arrow(o, (o[0] + v[0], o[1]), color="ink", width=style.VECTOR)
    c.label((o[0] + 0.85 * v[0], o[1]), r"v_\star \sin i", pos="above")
    c.angle(o, (o[0] + d[0], o[1] + d[1]), (o[0], o[1] + 1), label="i", r=16)
    c.text((o[0] - 1.45, o[1] - 0.25), "to us", pos="left", size="footnotesize")
    c.arrow((o[0] - 1.35, o[1] - 0.45), (o[0] - 1.95, o[1] - 0.45), color="muted", width=style.CONSTR)
    c.text((o[0], o[1] + 1.3), "sky", pos="above", size="footnotesize")
    f = ph.Frame(c, (1.0, 4.0), (0.0, 1.0), box=(4.4, 0.3, 8.2, 2.7))
    f.axes(r"m/(m \sin i)", "", "", "", xticks=[1, 2, 3, 4], yticks=[0, 0.5, 1], grid=False)
    c.text(f(1.0, 1.0) + (0.1, 0.25), "share of orbits", pos="right", size="footnotesize")
    f.curve(share, 1.0001, 4.0, color="accent", n=300)
    for x in (F60, 2.0):
        y = share(x)
        c.path([f(x, 0), f(x, y), f(1.0, y)], color="muted", width=style.CONSTR, dash="dotted")
        f.point(x, y, color="ink", r=1.8)
    c.label(f(2.0, share(2.0)), "0.13", pos="above right", size="footnotesize")
    c.label(f(F60, 0.5), "0.5", pos="right", size="footnotesize")
