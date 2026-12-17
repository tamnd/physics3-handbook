"""M1, Chapter 5, fig:cm-two-masses. The centre of mass of two bodies lies on the line between them, nearer the
heavier one; for the Earth and the Moon it lies inside the Earth."""

from phb.figlib import FULL, figure, tint

from _m1_05 import EM_R, MOON_D, RE_MEAN, ball, cm_mark

ALT = ("Left: two balls of mass m1 and m2 = 3 m1 on an x axis at x1 and x2. The centre of mass R sits between "
       "them, three quarters of the way from x1 to x2. Right: the Earth drawn to scale with an arrow toward the "
       "Moon, 384 400 km away. The centre of mass of the Earth and the Moon is inside the Earth, 4671 km from "
       "its centre and 1700 km below the surface.")


@figure("m1-05-cm-two-masses", size=(FULL, 2.0), panels=2, ratios=(1.25, 1), share=False, alt=ALT)
def two_masses(a, b):
    x1, x2 = 0.0, 4.0
    R = (1 * x1 + 3 * x2) / 4
    a.arrow((-0.8, 0), (5.0, 0), color="ink", width=0.5)
    a.label((5.0, 0), "x", pos="below")
    ball(a, (x1, 0.32), 0.25, label="m_1")
    ball(a, (x2, 0.45), 0.4, label="m_2")
    a.tick((x1, 0)), a.tick((x2, 0)), a.tick((R, 0))
    a.label((x1, 0), "x_1", pos="below")
    a.label((x2, 0), "x_2", pos="below")
    cm_mark(a, (R, 0.32), r=0.1)
    a.label((R, 0), "X", pos="below")
    a.caption = "two bodies"
    # (b) the Earth to scale, 1 unit = 1000 km
    s = 1 / 1000
    b.circle((0, 0), RE_MEAN * s, color="accent", fill=tint("accent", 0.8))
    b.point((0, 0), color="ink", r=1.4)
    cm_mark(b, (EM_R * s, 0), r=0.35)
    b.segment((0, -0.9), (EM_R * s, -0.9), color="ink", width=0.5)
    b.tick((0, -0.9), (1, 0)), b.tick((EM_R * s, -0.9), (1, 0))
    b.label((EM_R * s / 2, -0.9), "4671\\,\\mathrm{km}", pos="below")
    b.arrow((7.0, 0), (9.6, 0), color="muted", dash="dashed")
    b.text((8.3, 0), "Moon", pos="above", size="footnotesize")
    assert abs(MOON_D / RE_MEAN - 60.34) < 0.01
    b.caption = "the Earth and the Moon"
