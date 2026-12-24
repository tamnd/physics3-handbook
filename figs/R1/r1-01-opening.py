"""R1, Chapter 1, fig:gal-opening. The two promises of the volume, not to scale.

Left: a cosmic ray hits the air 15 km up and makes a shower; three muons reach a detector on the ground. Beside the
height of 15 km a short bar shows the 659 m that light covers in the mean life of the muon at rest, 2.197 us, drawn
to the scale of the height (_r1_01). Right: a navigation satellite on its orbit over the Earth, with its clock, which
gains about 38 us a day on the clocks of the ground (Ashby 2003), and a clock on the ground.
"""

import math

from _r1_01 import C, TAU_MU

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

H = 3.0                           # the drawing height of 15 km
LIGHT = C * TAU_MU / 15e3 * H     # 659 m at the same scale
assert round(C * TAU_MU) == 659 and abs(LIGHT - 0.1318) < 1e-3

ALT = ("Two scenes, not to scale. On the left a cosmic ray from space hits the air 15 kilometres above the ground and "
       "makes a fan of particles; three muon tracks run down to a detector on the ground. Beside the 15 kilometre "
       "height a very short bar marks 659 metres, the distance light covers in the mean life of a muon. On the right "
       "a satellite with a clock moves on a dashed orbit above the curved Earth, where a second clock stands; a "
       "label says that the satellite clock gains 38 microseconds each day.")


def clock(c, p, r=0.22):
    """A clock face with two hands."""
    x, y = p
    c.circle(p, r, color="ink", width=ph.PART, fill="white")
    c.segment(p, (x, y + 0.75 * r), color="ink", width=style.VECTOR)
    c.segment(p, (x + 0.55 * r, y + 0.2 * r), color="ink", width=style.VECTOR)


@figure("r1-01-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    # the left scene: the shower
    ph.ground(c, 0.0, 4.6, 0.0)
    ph.dimension(c, (0.45, 0.0), (0.45, H), r"15\ \mathrm{km}", offset=0.0)
    c.path([(0.95, H), (0.95, H - LIGHT)], color="accent", width=2.4)
    c.label((0.95, H - LIGHT / 2), r"659\ \mathrm{m}", pos="right", color="accent")
    hit = (2.5, H)
    c.arrow((3.1, H + 0.75), hit, color="ink", width=style.VECTOR)
    c.text((3.1, H + 0.75), "cosmic ray", pos="right")
    c.point(hit, r=2.2)
    for x in (1.6, 2.0, 2.9, 3.4, 3.9):
        c.segment(hit, (x, 1.9), color="muted", width=style.CONSTR)
    for x in (1.7, 2.6, 3.4):
        c.path([hit, (x, 0.05)], color="accent", width=style.VECTOR, arrow="->")
    c.text((3.05, 1.2), "muons", pos="right", color="accent")
    c.rounded_rect(3.2, 0.0, 4.0, 0.22, 0.04, color="ink", width=ph.PART, fill=tint("muted", 0.8))
    c.text((3.6, 0.0), "detector", pos="below", gap=6)
    # the right scene: the satellite
    e = (8.6, -3.0)
    c.arc(e, 3.2, 62, 118, color="ink", width=style.CURVE)
    c.arc(e, 6.0, 70, 110, color="muted", width=style.CTRL, dash="dashed")
    clock(c, (8.6, 0.42))
    c.text((8.85, 0.42), "ground clock", pos="right")
    a = math.radians(98)
    s = (e[0] + 6.0 * math.cos(a), e[1] + 6.0 * math.sin(a))
    c.rounded_rect(s[0] - 0.14, s[1] - 0.12, s[0] + 0.14, s[1] + 0.12, 0.03, color="ink", width=ph.PART,
                   fill=tint("accent", 0.7))
    for sgn in (-1, 1):
        c.polygon([(s[0] + sgn * 0.16, s[1] - 0.06), (s[0] + sgn * 0.62, s[1] - 0.06),
                   (s[0] + sgn * 0.62, s[1] + 0.06), (s[0] + sgn * 0.16, s[1] + 0.06)],
                  color="ink", width=ph.PART, fill=tint("muted", 0.55))
    clock(c, (s[0] + 0.05, s[1] - 0.55))
    c.text((s[0] + 0.35, s[1] - 0.55), "satellite clock", pos="right")
    c.label((s[0] + 0.35, s[1] - 0.95), r"+38\ \mu\mathrm{s}\ \text{each day}", pos="right", color="accent")
