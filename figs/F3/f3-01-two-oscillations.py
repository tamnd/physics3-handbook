"""F3, Chapter 1, fig:vec-two-oscillations. One cosine from a cosine and a sine (ex:vec-one-cosine).

(a) x~1 = 3 and x~2 = -4i head to tail, and their sum x~ = 3 - 4i, of modulus 5 at the angle -0.927 rad (asserted).
(b) 3 cos(omega t), 4 sin(omega t) and their sum 5 cos(omega t - 0.927) against omega t; the sum is 3 at omega t = 0
and 4 at omega t = pi/2 (asserted), and its crest, at omega t = 0.927, is marked with a dot. The three keep the series
colours 1, 2 and 3 in both panels.
"""

import cmath
import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Z = 3 - 4j
A, PHI = abs(Z), -cmath.phase(Z)
assert abs(A - 5) < 1e-12 and abs(PHI - 0.927) < 0.0005


def total(u):
    return A * math.cos(u - PHI)


assert abs(total(0) - 3) < 1e-12 and abs(total(math.pi / 2) - 4) < 1e-12

ALT = ("(a) The complex plane. An arrow x tilde 1 = 3 along the real axis, and from its tip an arrow x tilde 2 = "
       "minus 4 i straight down. A third arrow goes from the origin to the end of the second: their sum x tilde = 3 "
       "minus 4 i, of length 5. A curved arrow below the real axis marks its angle, minus 0.927. (b) A graph against "
       "omega t from 0 to 2 pi of three curves: 3 cos omega t, which starts at its crest of 3; 4 sin omega t, dashed, "
       "which starts at 0 and has its crest of 4 at pi over 2; and their sum, 5 cos of omega t minus 0.927, which "
       "starts at 3 and has its crest of 5 at omega t = 0.927, marked with a dot.")


@figure("f3-01-two-oscillations", size=(FULL, 2.5), panels=2, ratios=(0.8, 1.4), share=False, alt=ALT)
def two(a, b):
    s = 0.5
    a.path([(-0.4, 0), (2.1, 0)], color="ink", width=style.AXIS, arrow="->")
    a.path([(0, -2.3), (0, 0.6)], color="ink", width=style.AXIS, arrow="->")
    a.label((2.1, 0), "\\operatorname{Re}", pos="right")
    a.label((0, 0.6), "\\operatorname{Im}", pos="right")
    a.arrow((0, 0), (3 * s, 0), color="series1", width=style.CURVE)
    a.label((1.5 * s, 0), "\\tilde{x}_1 = 3", pos="above", color="series1")
    a.arrow((3 * s, 0), (3 * s, -4 * s), color="series2", width=style.CURVE)
    a.label((3 * s, -2 * s), "\\tilde{x}_2 = -4i", pos="right", color="series2")
    a.arrow((0, 0), (3 * s, -4 * s), color="series3", width=style.CURVE)
    a.label((1.0 * s, -2.4 * s), "\\tilde{x} = 3 - 4i", pos="left", color="series3", gap=4)
    a.arc((0, 0), 0.42, -math.degrees(PHI) + 3, -3, color="ink", width=style.CTRL, arrow="<-")
    a.label((0.42 * math.cos(-PHI / 2), 0.42 * math.sin(-PHI / 2)), "-0.927", pos="right", gap=2)
    a.caption = "the arrows"

    tau = 2 * math.pi
    f = ph.Frame(b, (0, tau), (-5.6, 5.6), box=(0, 0, 4.8, 2.6))
    f.axes("\\omega t", "", xticks=[0, math.pi / 2, math.pi, 3 * math.pi / 2, tau],
           xticklabels=["0", "\\pi/2", "\\pi", "3\\pi/2", "2\\pi"], yticks=[-5, -4, -3, 0, 3, 4, 5], xat=0)
    f.curve(lambda u: 3 * math.cos(u), 0, tau, color="series1", width=style.VECTOR)
    f.curve(lambda u: 4 * math.sin(u), 0, tau, color="series2", width=style.VECTOR, dash="dashed")
    f.curve(total, 0, tau, color="series3")
    f.point(PHI, A, color="series3", r=2.2)
    b.label(f(2.3, 3 * math.cos(2.3)), "3\\cos\\omega t", pos="below left", color="series1", gap=2)
    b.label(f(2.0, 4 * math.sin(2.0)), "4\\sin\\omega t", pos="above right", color="series2", gap=2)
    b.label(f(3.45, 4.5), "5\\cos(\\omega t - 0.927)", pos="right", color="series3", gap=0)
    b.caption = "the oscillations"
