"""E3, Chapter 12, fig:grt-phasors. The phasors of six slits, head to tail, and their sum.

N = 6 phasors of length 1, the first along +x, each turned by phi from the one before (counterclockwise), drawn head
to tail in ink; their sum, from the tail of the first to the head of the last, thick in the accent. One scale in all
four panels, so the straight chain of (a) is 6 units long. By eq:grt-sum, |S| = |sin(N phi/2) / sin(phi/2)|:
(a) phi = 0: 6; (b) phi = 30 degrees: 3.864, the corners on the dotted circle of radius 1/(2 sin 15 deg) = 1.932;
(c) phi = 60 degrees: the hexagon closes, |S| = 0; (d) phi = 90 degrees: the chain runs round the unit square one
and a half times, |S| = sqrt(2) = 1.414. The printed values are rounded to 3.86 and 1.41 (asserted against the sum
of the phasors). In (a) the sum lies under the chain. In (d) the second lap would lie on the first: the corner it
shares with the first lap, the head of the fifth phasor, is pulled 0.18 of the way towards the centre of the square
so that both laps show; the start and the end of the chain, and so the sum, are not moved. In (b), (c) and (d) the
angle phi is marked between the first phasor (extended, dotted) and the second.
"""

import cmath
import math

import numpy as np

from _e3_12 import W, phasor_sum
from phb.figlib import figure, style

N = 6
PHIS = [(0, "0", "6"), (30, "30", "3.86"), (60, "60", "0"), (90, "90", "1.41")]
for _p, _t, _s in PHIS:
    _z = sum(cmath.exp(1j * math.radians(_p) * k) for k in range(N))
    assert abs(abs(_z) - phasor_sum(math.radians(_p), N)) < 1e-12
    assert f"{abs(_z) + 1e-12:.2f}".rstrip("0").rstrip(".") == _s or (_s == "0" and abs(_z) < 1e-12)
assert round(1 / (2 * math.sin(math.radians(15))), 2) == 1.93
PULL = 0.18
BOTTOM = -0.12          # the labels of |S| hang below this line in every panel

ALT = ("Four panels of six arrows of equal length, drawn head to tail from the same start, the first pointing to "
       "the right, each turned by the angle phi from the one before, with the sum drawn thick from the start to "
       "the end. (a) phi = 0: the arrows lie on one straight line, and the sum has the length 6. (b) phi = 30 "
       "degrees: the chain bends round part of a dotted circle, and the sum has the length 3.86. (c) phi = 60 "
       "degrees: the chain closes into a hexagon, and the sum is 0. (d) phi = 90 degrees: the chain goes round a "
       "square one and a half times, and the sum, along the diagonal, has the length 1.41.")


def chain(phi_deg):
    z = [0j]
    for k in range(N):
        z.append(z[-1] + cmath.exp(1j * math.radians(phi_deg) * k))
    return z


def pt(z):
    return np.array([z.real, z.imag])


@figure("e3-12-phasors", size=(W(1.0), 1.85), panels=4, share=True, ratios=(6.6, 4.3, 2.5, 2.4), alt=ALT)
def phasors(*cs):
    for c, (phi, ptex, stex) in zip(cs, PHIS, strict=True):
        zs = chain(phi)
        if phi == 90:
            zs[5] = zs[5] + (complex(0.5, 0.5) - zs[5]) * PULL
        start, end = pt(zs[0]), pt(zs[-1])
        if phi == 30:
            ctr = (0.5, 0.5 / math.tan(math.radians(15)))
            c.circle(ctr, 1 / (2 * math.sin(math.radians(15))), color="muted", width=style.CONSTR, dash="dotted")
        if stex != "0":
            c.arrow(start, end, color="accent", width=1.8)
        else:
            c.point(start, color="accent", r=2.4)
        for k in range(N):
            c.arrow(pt(zs[k]), pt(zs[k + 1]), color="ink", width=style.VECTOR)
        c.point(start, r=1.5)
        if phi:
            c.segment((1.0, 0.0), (1.62, 0.0), color="ink", width=style.CTRL, dash="dotted")
            c.angle((1.0, 0.0), (1.6, 0.0), pt(zs[2]), label=r"\phi", r=10.0)
        xs = [z.real for z in zs]
        mid = (min(xs) + max(xs)) / 2 if phi != 30 else 0.5
        c.label((mid, BOTTOM), rf"|S| = {stex}", pos="below", color="accent", gap=3)
        c.caption = rf"$\phi = {ptex}^\circ$"
