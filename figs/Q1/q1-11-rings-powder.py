"""Q1, Chapter 11, fig:dbw-rings-powder. SIMULATED ring patterns of a gold film (face-centred cubic, a = 0.4065 nm,
the X-ray value in Thomson 1928), computed, not photographed. The rings are the reflections (111), (200), (220) and
(311), d = a/sqrt(h^2 + k^2 + l^2), each at the radius L tan(2 theta_B) on a flat plate, with 2 d sin(theta_B) equal
to lambda. (a) Electrons accelerated through 40 kV, lambda = 6.0155 pm with the correction of relativity, on a
plate L = 0.30 m behind the film: the radii are 7.7, 8.9, 12.6 and 14.7 mm, in the ratios sqrt 3 : sqrt 4 : sqrt 8
: sqrt 11 to better than 1 part in 1000. (b) X-rays of molybdenum K alpha, lambda = 0.0709 nm, on a plate 15 mm
behind the film: the angles 2 theta_B run from 17 to 34 degrees, so the outer rings lie further out than these
ratios. Each panel is drawn to its own scale; the bar is 5 mm. The program checks the radii and the ratios.
"""

import math

from _q1_01 import C, E, H, M_E

from phb.figlib import FULL, figure, style

ALT = ("Two square panels side by side, each with a dark spot at the centre and four thin rings around it. The "
       "first two rings are close together and share the label 111, 200; the outer two are labelled 220 and 311. "
       "Panel a is labelled electrons, 40 kV, with rings of radius 7.7 to 14.7 mm. Panel b is labelled X-rays, "
       "with rings of radius 4.7 to 10.0 mm, in which the outer rings stand a little further out compared with the "
       "inner ring than in panel a. Each panel has a scale bar of 5 mm.")

A = 0.4065
HKL = ((1, 1, 1), (2, 0, 0), (2, 2, 0), (3, 1, 1))
V = 40e3
LAM_E = H / math.sqrt(2 * M_E * E * V * (1 + E * V / (2 * M_E * C ** 2))) * 1e9
LAM_X = 0.0709
assert round(LAM_E * 1e3, 4) == 6.0155


def radii(lam, L):
    out = []
    for m in HKL:
        d = A / math.sqrt(sum(x * x for x in m))
        out.append(L * math.tan(2 * math.asin(lam / (2 * d))))
    return out


RE = radii(LAM_E, 300.0)
RX = radii(LAM_X, 15.0)
assert [round(r, 1) for r in RE] == [7.7, 8.9, 12.6, 14.7]
assert abs(2 * RE[0] - 15.38) < 0.01
assert all(abs(RE[i] / RE[0] - math.sqrt(sum(x * x for x in HKL[i]) / 3)) < 1e-3 * RE[i] / RE[0] for i in range(4))
assert [round(r, 1) for r in RX] == [4.7, 5.5, 8.2, 10.0]
assert RX[3] / RX[0] > 1.1 * math.sqrt(11 / 3)


def pattern(c, rs, half):
    s = 1.0 / half
    c.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="ink", width=style.CTRL)
    c.circle((0, 0), 0.06, fill="ink", color=None)
    for r in rs:
        c.circle((0, 0), r * s, color="ink", width=1.1)
    c.text((0, -rs[1] * s), "111, 200", pos="below", size="footnotesize", gap=2)
    c.text((0, rs[2] * s), "220", pos="center", size="footnotesize", halo=True)
    w = rs[3] * s / math.sqrt(2)
    c.text((w, w), "311", pos="above right", size="footnotesize", gap=1)
    c.segment((-0.9, -0.85), (-0.9 + 5 * s, -0.85), color="ink", width=1.6)
    c.label((-0.9 + 2.5 * s, -0.85), r"5\ \mathrm{mm}", pos="above", size="footnotesize", gap=2)


@figure("q1-11-rings-powder", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def rings_powder(a, b):
    pattern(a, RE, 16.5)
    a.caption = "electrons, 40 kV"
    pattern(b, RX, 11.2)
    b.caption = "X-rays"
