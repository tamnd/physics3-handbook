"""M2, Chapter 12, fig:itf-phasor-two. The complex amplitudes of the two waves at a point, as arrows of size 1 head to
tail: e^{i beta} along the real axis and e^{i alpha} at the angle phi = alpha - beta to it (beta = 0 in the
drawing). The sum (accent) has the size squared |e^{i alpha} + e^{i beta}|^2 = 2 + 2 cos(phi): 4, 2 and 0 for phi = 0,
pi/2 and pi. In (a) the two arrows lie on the sum, and in (c) the second arrow lies on the first, going back; they
are drawn a little apart so that all show. In (c) the sum is zero."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("Three small drawings of two arrows of the same length, head to tail. In the first the two arrows point the "
       "same way and the red sum is twice as long. In the second the second arrow turns a quarter turn, and the red "
       "sum runs along the diagonal of a square. In the third the second arrow points back, and the sum is zero.")

PHIS = ((0.0, "\\phi = 0,\\ I = 4I_1"), (math.pi / 2, "\\phi = \\pi/2,\\ I = 2I_1"), (math.pi, "\\phi = \\pi,\\ I = 0"))


@figure("m2-12-phasor-two", size=(FULL, 1.55), panels=3, alt=ALT)
def phasor_two(a, b, c):
    for cv, (phi, cap) in zip((a, b, c), PHIS):
        s2 = 1 + complex(math.cos(phi), math.sin(phi))
        assert abs(abs(s2) ** 2 - (2 + 2 * math.cos(phi))) < 1e-12
        cv.path([(-0.15, 0), (2.25, 0)], color="muted", width=style.CONSTR)
        lift = 0.25 if phi > 3 else 0.0
        base = 0.14 if phi == 0 else 0.0
        cv.arrow((0, base), (1, base), color="ink", width=style.VECTOR)
        cv.arrow((1, lift + base), (1 + math.cos(phi), math.sin(phi) + lift + base), color="ink", width=style.VECTOR)
        cv.label((0.5, base), "e^{i\\beta}", pos="above" if phi == 0 else "below", gap=3)
        if phi < 3:
            cv.arrow((0, 0), (s2.real, s2.imag), color="accent", width=style.CURVE)
        else:
            cv.point((0, 0), color="accent", r=2.6)
        if phi == 0:
            cv.label((1.5, base), "e^{i\\alpha}", pos="above", gap=3)
        elif phi < 3:
            cv.label((1, 0.68), "e^{i\\alpha}", pos="right", gap=3)
            cv.path([(1, 0), (1.45, 0)], color="muted", width=style.CTRL, dash="dashed")
            cv.angle((1, 0), (2, 0), (1, 1), r=11)
            cv.label((1, 0), "\\phi", pos=45, gap=13)
        else:
            cv.label((0.5, lift), "e^{i\\alpha}", pos="above", gap=3)
            cv.path([(1, 0), (1.45, 0)], color="muted", width=style.CTRL, dash="dashed")
            cv.arc((1, 0), 0.15, 0, 180, color="ink", width=style.CTRL)
            cv.label((1 + 0.15 * math.cos(math.pi / 4), 0.15 * math.sin(math.pi / 4)), "\\phi", pos=45, gap=2)
        cv.caption = f"${cap}$"
        cv.view(-0.25, 2.3, -0.4, 1.15)
