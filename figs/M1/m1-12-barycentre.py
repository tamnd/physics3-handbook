"""M1, Chapter 12, fig:barycentre. Where the centre of mass of two real pairs lies.

(a) The Earth to scale with the centre of mass of the Earth and the Moon: at the distance d = a m_M / (M_E + m_M)
= 4671 km from the centre of the Earth for a = 384 400 km and m_M / M_E = 0.0123000371 (IAU 2009), inside the
Earth (R_E = 6378 km, IAU 2015). (b) The Sun to scale with the centre of mass of the Sun and Jupiter: 7.42e8 m from
the centre of the Sun for a = 5.2026 au and m_J / M_S = 1 / 1047.35, that is 1.07 R_sun, a little outside the surface.
The program computes both distances.
"""

import numpy as np
from _m1_12 import AU, MASS_RATIO, MU_MOON, R_E, R_SUN

from phb.figlib import FULL, figure, style

D_EM = 384400e3 * MU_MOON / (1 + MU_MOON)
assert abs(D_EM / 1e3 - 4671) < 1
mj = MASS_RATIO["Jupiter"]
D_SJ = 5.2026 * AU * mj / (1 + mj)
assert abs(D_SJ / R_SUN - 1.067) < 0.002

ALT = ("Two panels. Left: a circle for the Earth with a cross at its centre and a small open dot about three quarters "
       "of the way to the surface: the centre of mass of the Earth and the Moon. Right: a circle for the Sun with the "
       "centre of mass of the Sun and Jupiter a little outside its edge.")


@figure("m1-12-barycentre", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def barycentre(pa, pb):
    for c, rad, d, body, other in ((pa, R_E, D_EM, "Earth", "Moon"), (pb, R_SUN, D_SJ, "Sun", "Jupiter")):
        x = d / rad
        c.view(-1.15, 2.9, -1.15, 1.15)
        c.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=None)
        c.segment((-0.06, 0), (0.06, 0), width=style.AXIS)
        c.segment((0, -0.06), (0, 0.06), width=style.AXIS)
        c.arrow((x, 0), (2.8, 0), color="muted", width=style.CTRL, dash="dashed")
        c.text((1.08, 0.06), "toward the Moon" if other == "Moon" else "toward Jupiter", pos="above right",
               size="scriptsize")
        c.point((x, 0), r=2.2, hollow=True, color="accent")
        c.label((x, 0), "C", pos="below right", size="footnotesize", color="accent")
        c.brace((0, 0.06), (x, 0.06), label="", amplitude=3.0)
        c.label((x / 2, 0.2), r"\mathrm{%.0f\ km}" % (d / 1e3) if body == "Earth" else r"1.07\,R_\odot",
                pos="above", size="footnotesize")
        c.text((0, -0.62), body, size="footnotesize")
    pa.caption = "the Earth and the Moon"
    pb.caption = "the Sun and Jupiter"
