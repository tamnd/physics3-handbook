"""F3, Chapter 9, fig:crv-harmonic. The radial harmonic fields of eq:crv-radial-harmonic.

(a) A plane through the centre. The arrows of grad(1/r) = -r-hat/r^2 at 12 points on each of the spheres r = 0.8 and
r = 1.6, at the scale 0.35: the outer arrows are four times shorter (asserted), and the outer sphere has four times the
area, so the flux through each sphere is -4 pi (asserted). The shell between them, where the Laplacian of 1/r is zero,
is shaded. (b) The two fields that are 0 at the distance 1: 1/r - 1 (accent) and -ln s (ink), from 0.2 to 4; the first
levels off at -1, the second keeps falling.
"""

import math

import numpy as np
from _f3_09 import polar, rhat

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

R1, R2, K = 0.8, 1.6, 0.35
L1, L2 = K / R1 ** 2, K / R2 ** 2
assert math.isclose(L1 / L2, 4.0)
for r in (R1, R2):
    assert math.isclose(4 * math.pi * r ** 2 * (-1 / r ** 2), -4 * math.pi)

ALT = ("(a) A dot at the centre and two dashed circles round it, the inner one half the size of the outer, with the "
       "ring between them shaded. Twelve arrows on each circle point toward the centre. The arrows on the inner "
       "circle are four times as long as those on the outer one. (b) A graph of two curves against the distance, "
       "both passing through zero at the distance 1. The curve 1 over r minus 1 falls steeply at small distances "
       "and levels off toward minus 1; the curve minus ln s falls more gently and keeps falling.")


@figure("f3-09-harmonic", size=(FULL, 2.2), panels=2, share=False, ratios=(1.0, 1.25), alt=ALT)
def harmonic(a, b):
    a.view(-1.9, 1.9, -1.9, 1.9)
    t = np.linspace(0, 360, 145)
    ring = [polar(R2, x) for x in t] + [polar(R1, x) for x in t[::-1]]
    a.polygon(ring, color=None, fill=tint("accent", 0.88))
    for r in (R1, R2):
        a.circle((0, 0), r, color="muted", width=style.CTRL, dash="dashed")
    a.point((0, 0), r=1.8)
    for r, L in ((R1, L1), (R2, L2)):
        for k in range(12):
            p = 30.0 * k + 15.0
            q = polar(r, p)
            a.arrow(q, q - L * rhat(p), color="accent", width=style.CURVE)
    a.label(polar(1.2, 90.0), "\\nabla^2(1/r) = 0", pos="center", halo=True)
    a.caption = "the arrows of $\\nabla(1/r)$"

    f = ph.Frame(b, (0, 4.2), (-1.6, 4.0), box=(0, 0, 2.9, 1.65))
    f.axes("r,\\ s", "", xticks=[0, 1, 2, 3, 4], yticks=[-1, 0, 2, 4], grid=False, xat=-1.6)
    b.segment(f(0, 0), f(4.2, 0), color="light", width=style.CONSTR)
    b.segment(f(0, -1), f(4.2, -1), color="muted", width=style.CONSTR, dash="dotted")
    f.curve(lambda r: 1 / r - 1, 0.2, 4.2, color="accent", n=300)
    f.curve(lambda s: -math.log(s), 0.2, 4.2, color="ink", width=style.VECTOR, n=300)
    f.point(1, 0, r=1.8)
    b.label(f(0.95, 3.0), "1/r - 1", pos="center", color="accent")
    b.label(f(2.3, 1.1), "-\\ln s", pos="center")
    b.caption = "the two fields"
