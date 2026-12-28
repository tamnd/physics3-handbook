"""Q1, Chapter 11, fig:dbw-neutron-diffractometer. A neutron powder diffractometer of the kind of Wollan and Shull
(Phys. Rev. 73, 830, 1948), as a schematic, not to scale: neutrons from the reactor, slowed down in the moderator,
pass a collimator to a monochromator crystal; the crystal reflects one wavelength by Bragg's law to the powder
sample; a counter on an arm turns about the sample and counts the neutrons at the angle 2 theta from the beam. The
monochromator is drawn at the Bragg angle of 18.6 degrees of ex:dbw-neutron-bragg, so its beam turns by 37.2 degrees;
the program checks that angle from lambda = h/sqrt(2 m_n k_B T) at 293 K and d = 0.2820 nm.
"""

import math

from _q1_01 import H, K_B

from phb.figlib import FULL, figure, style

ALT = ("A schematic, not to scale. At the left, a large box labelled reactor holds a smaller box labelled moderator. "
       "A beam leaves it to the right through a narrow channel labelled collimator and meets a tilted plate labelled "
       "monochromator crystal. The beam turns there and goes up to the right to a small circle labelled sample. A box "
       "labelled detector sits on a dashed arc around the sample, at the angle 2 theta from the straight-on direction "
       "of the beam, and a curved double arrow along the arc shows that the detector turns.")

M_N = 1.67492750056e-27
LAM = H / math.sqrt(2 * M_N * K_B * 293)
TB = math.degrees(math.asin(LAM / (2 * 0.2820e-9)))
assert round(LAM * 1e9, 3) == 0.180 and round(TB, 1) == 18.6
TWO = 2 * TB


def rot(p, ang):
    a = math.radians(ang)
    return (p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a))


@figure("q1-11-neutron-diffractometer", size=(FULL, 2.3), alt=ALT)
def neutron_diffractometer(c):
    c.polygon([(-2.4, -0.9), (-0.8, -0.9), (-0.8, 0.9), (-2.4, 0.9)], fill="light", color="ink", width=style.CTRL)
    c.text((-1.6, 0.9), "reactor", pos="above", size="footnotesize", gap=3)
    c.polygon([(-1.6, -0.35), (-1.0, -0.35), (-1.0, 0.35), (-1.6, 0.35)], color="ink", width=style.CTRL)
    c.text((-1.3, -0.35), "moderator", pos="below", size="footnotesize", gap=3)
    for s in (1, -1):
        c.segment((-0.8, s * 0.09), (0.4, s * 0.09), color="ink", width=1.6)
    c.text((-0.2, -0.09), "collimator", pos="below", size="footnotesize", gap=3)
    m = (1.3, 0.0)
    c.segment((-1.3, 0), m, color="accent", width=style.VECTOR)
    half = [rot(p, TB) for p in ((-0.45, -0.05), (0.45, -0.05), (0.45, 0.05), (-0.45, 0.05))]
    c.polygon([(m[0] + x, m[1] + y) for x, y in half], fill="light", color="ink", width=style.CTRL)
    c.text((m[0] + 0.3, m[1] - 0.15), "monochromator crystal", pos="below", size="footnotesize", gap=3)
    u = (math.cos(math.radians(TWO)), math.sin(math.radians(TWO)))
    s = (m[0] + 1.6 * u[0], m[1] + 1.6 * u[1])
    c.arrow(m, (s[0] - 0.12 * u[0], s[1] - 0.12 * u[1]), color="accent", width=style.VECTOR)
    c.circle(s, 0.1, fill="light", color="ink", width=style.CTRL)
    c.text((s[0] - 0.1, s[1]), "sample", pos="left", size="footnotesize", gap=4)
    R = 1.5
    c.arc(s, R, TWO - 50, TWO + 75, color="muted", width=style.CONSTR, dash="dashed")
    c.segment(s, (s[0] + (R + 0.3) * u[0], s[1] + (R + 0.3) * u[1]), color="muted", width=style.CONSTR,
              dash="dashed")
    det = TWO - 42
    v = (math.cos(math.radians(det)), math.sin(math.radians(det)))
    cc = (s[0] + R * v[0], s[1] + R * v[1])
    box = [rot(p, det) for p in ((-0.12, -0.15), (0.2, -0.15), (0.2, 0.15), (-0.12, 0.15))]
    c.polygon([(cc[0] + x, cc[1] + y) for x, y in box], fill="light", color="ink", width=style.CTRL)
    c.segment(s, (cc[0] - 0.12 * v[0], cc[1] - 0.12 * v[1]), color="accent", width=style.CTRL)
    c.text((cc[0] + 0.05, cc[1] - 0.2), "detector", pos="below", size="footnotesize", gap=3)
    c.angle(s, cc, (s[0] + u[0], s[1] + u[1]), label=r"2\theta", r=26)
    c.arc(s, R + 0.45, det - 12, det + 12, color="ink", width=style.CTRL, arrow="<->")
