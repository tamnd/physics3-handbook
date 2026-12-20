"""M2, Chapter 1, fig:sho-complex-sum. Adding two oscillations of one frequency (ex:sho-sum).

(a) x~1 = 3 and x~2 = -4i drawn tip to tail, and their sum 3 - 4i, of size 5 at the angle -phi with phi = 0.927 rad
(asserts). (b) 3 cos(wt), 4 sin(wt) and their sum 5 cos(wt - 0.927) against the phase wt. The sum crosses zero
(going down) at wt = phi + pi/2 = 2.498, where neither part is zero.
"""

import cmath
import math

from _m2_01 import DASH

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Z = 3 - 4j
A, PHI = abs(Z), -cmath.phase(Z)
assert abs(A - 5) < 1e-12 and abs(PHI - 0.927) < 0.0005
U0 = PHI + math.pi / 2
assert abs(3 * math.cos(U0)) > 2 and abs(4 * math.sin(U0)) > 2

ALT = ("(a) The complex plane. An arrow x tilde 1 = 3 along the real axis, and from its tip an arrow x tilde 2 = "
       "minus 4i straight down. A third arrow from the origin to the end of the second, x tilde = 3 minus 4i, of "
       "length 5, with the angle minus phi marked below the real axis. (b) A graph against the phase omega t from 0 "
       "to 2 pi: a cosine of height 3, a sine of height 4, and their sum, a cosine of height 5 that crosses zero "
       "between pi over 2 and pi at a point marked with a dot, where neither of the other two curves is zero.")


@figure("m2-01-complex-sum", size=(FULL, 2.6), panels=2, ratios=(0.8, 1.3), share=False, alt=ALT)
def csum(a, b):
    s = 0.5
    a.path([(-0.5, 0), (2.2, 0)], color="ink", width=style.AXIS, arrow="->")
    a.path([(0, -2.3), (0, 0.6)], color="ink", width=style.AXIS, arrow="->")
    a.label((2.2, 0), "\\operatorname{Re}", pos="right")
    a.label((0, 0.6), "\\operatorname{Im}", pos="right")
    a.arrow((0, 0), (3 * s, 0), color="series1", width=style.CURVE)
    a.label((1.5 * s, 0), "\\tilde{x}_1 = 3", pos="above", color="series1")
    a.arrow((3 * s, 0), (3 * s, -4 * s), color="series2", width=style.CURVE)
    a.label((3 * s, -2 * s), "\\tilde{x}_2 = -4i", pos="right", color="series2")
    a.arrow((0, 0), (3 * s, -4 * s), color="series3", width=style.CURVE)
    a.label((1.2 * s, -2 * s), "\\tilde{x} = 3 - 4i", pos="left", color="series3", gap=4)
    a.angle((0, 0), (3 * s, -4 * s), (1, 0), label="\\varphi", r=18)
    a.caption = "the arrows"

    f = ph.Frame(b, (0, 2 * math.pi), (-5.4, 5.4), box=(0, 0, 4.8, 2.6))
    f.axes("\\omega t", "x", xticks=[0, math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi],
           xticklabels=["0", "\\pi/2", "\\pi", "3\\pi/2", "2\\pi"], yticks=[-5, -3, 0, 3, 5], xat=-5.4)
    b.segment(f(0, 0), f(2 * math.pi, 0), color="muted", width=style.CTRL)
    f.curve(lambda u: 3 * math.cos(u), 0, 2 * math.pi, color="series1", width=style.VECTOR)
    f.curve(lambda u: 4 * math.sin(u), 0, 2 * math.pi, color="series2", width=style.VECTOR, dash=DASH["series2"])
    f.curve(lambda u: A * math.cos(u - PHI), 0, 2 * math.pi, color="series3", dash=DASH["series3"])
    f.point(U0, 0, r=2.2)
    b.label(f(PHI, A), "x_1 + x_2", pos="above", color="series3", gap=2)
    b.caption = "the oscillations"
