"""T1, Chapter 14, fig:stt-shell. The space of the velocities, and why the distribution of the speeds has a peak.

(a) 600 velocities by lot in the plane v_x, v_y in units of v_p: each component is normal with the standard deviation
1/sqrt(2) (Box and Muller, generator of _t1_14, seed 11). The ring lies between the speeds 0.9 and 1.1. (b) u^2,
the Boltzmann factor exp(-u^2) and the distribution 4/sqrt(pi) u^2 exp(-u^2), whose top is 4/(e sqrt(pi)) = 0.83.
"""

import math

from _t1_14 import lot, mb

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

rnd = lot(11)
PTS = []
for _ in range(600):
    r, a = math.sqrt(-math.log(rnd())), 2 * math.pi * rnd()
    PTS.append((r * math.cos(a), r * math.sin(a)))
assert round(mb(1), 2) == 0.83

ALT = ("(a) A cloud of 600 points around the crossing of the axes v x and v y. It is densest at the centre and "
       "thins out in every direction. A ring around the centre is shaded. (b) Three curves against the speed in "
       "units of the most likely speed, from 0 to 3. A dashed parabola rises from 0. A dash-dotted curve falls from"
       " 1 to nothing. A solid curve, their product, rises from 0 to 0.83 at the speed 1 and falls to nothing near "
       "3.")


@figure("t1-14-shell", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def shell(a, b):
    ring = [(1.1 * math.cos(t), 1.1 * math.sin(t)) for t in [2 * math.pi * k / 90 for k in range(91)]]
    ring += [(0.9 * math.cos(t), -0.9 * math.sin(t)) for t in [2 * math.pi * k / 90 for k in range(91)]]
    a.path(ring, color=None, fill=tint("series2", 0.45), closed=True)
    a.arrow((-2.35, 0), (2.45, 0), width=style.AXIS)
    a.arrow((0, -2.35), (0, 2.45), width=style.AXIS)
    for p in PTS:
        if max(map(abs, p)) < 2.35:
            a.point(p, color="series1", r=0.75)
    a.label((2.45, 0), r"v_x", pos="right", gap=2)
    a.label((0, 2.45), r"v_y", pos="right", gap=3)
    a.arrow((0, 0), (0.707, 0.707), width=style.VECTOR)
    a.label((0.4, 0.4), "v", pos="above left", gap=2, halo=True)
    a.caption = "the space of velocities"
    f = ph.Frame(b, (0, 3), (0, 1.2), box=(0, 0, 4.6, 4.2))
    f.axes(r"v/v_\mathrm{p}", "", "", "", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], over=(0.15, 0.2))
    f.curve(lambda u: u * u, 0, math.sqrt(1.2), color="series2", width=style.VECTOR, dash="dashed")
    f.curve(lambda u: math.exp(-u * u), 0, 3, color="series3", width=style.VECTOR, dash="dash dot")
    f.curve(mb, 0, 3, color="series1")
    b.label(f(1.09, 1.18), r"v^2", pos="right", gap=4, color="series2")
    b.label(f(0.12, 0.985), r"e^{-mv^2/(2k_\mathrm{B}T)}", pos="above right", gap=2, color="series3",
            size="footnotesize", halo=True)
    b.text(f(1.45, mb(1.45)), "their product", pos="above right", gap=3, color="series1")
    b.caption = "two factors, one peak"
