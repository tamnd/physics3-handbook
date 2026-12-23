"""A1, Chapter 9, fig:die-sizes. Sizes to scale, as half disks on one centre: the Sun today (1 R_sun), Arcturus
(25.4 R_sun, ramirez2011), the model Sun at the tip of the red giant branch (173 R_sun) and at its largest on the
asymptotic giant branch (352 R_sun), from the MIST track of one solar mass (data/A1/mist-tracks, choi2016). The
present orbits of Mercury, Venus and the Earth are dashed half circles: 0.387, 0.723 and 1.000 au, with 1 au =
215.03 R_sun.

The program checks the comparisons of the text: the model Sun at the tip of the red giant branch reaches past the
orbit of Venus but not of the Earth, and on the asymptotic giant branch past the orbit of the Earth.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

from _a1_09 import ARCTURUS, AU, R_SUN, events

E = events(1.0)
R_TIP = 10 ** E["RGB_tip"]["log_R"]
R_AGB = 10 ** E["AGB_max_R"]["log_R"]
AU_R = AU / R_SUN
ORBITS = [("Mercury", 0.387, 2), ("Venus", 0.723, 13), ("Earth", 1.0, 2)]     # the gap puts Venus on a second row
assert 0.723 * AU_R < R_TIP < AU_R < R_AGB
K = 2.6 / R_AGB                # the drawing units per solar radius

ALT = ("Half disks on one centre, drawn to scale. The Sun today is a dot too small to see at the centre. Arcturus "
       "is a small half disk, 25 solar radii. The model Sun at the tip of the red giant branch, 173 solar radii, "
       "reaches past the dashed orbits of Mercury and Venus but not to the orbit of the Earth. The model Sun at its "
       "largest on the asymptotic giant branch, 352 solar radii, reaches well past the orbit of the Earth.")


def half(r: float, n: int = 181):
    a = np.linspace(0, math.pi, n)
    return [(r * math.cos(t), r * math.sin(t)) for t in a]


@figure("a1-09-sizes", size=(FULL, 2.75), alt=ALT)
def sizes(c):
    for r, fill in ((R_AGB, "accent!15"), (R_TIP, "accent!35"), (ARCTURUS["r"], "accent!70")):
        pts = half(r * K)
        c.polygon(pts + [pts[0]], fill=fill, color="accent", width=style.CTRL)
    for name, a, gap in ORBITS:
        c.path(half(a * AU_R * K), color="ink", width=style.CTRL, dash="dashed")
        c.text((a * AU_R * K, 0), name, pos="below", gap=gap)
    c.path([(-R_AGB * K - 0.1, 0), (R_AGB * K + 0.1, 0)], color="ink", width=style.CTRL)
    c.point((0, 0), color="ink", r=1.2)
    c.text((0, 0), "Sun today", pos="below left", gap=3)
    ra, a = ARCTURUS["r"] * K, math.radians(110)
    c.path([(ra * math.cos(a), ra * math.sin(a)), (-0.15, 0.68)], color="ink", width=style.CONSTR)
    c.text((-0.15, 0.68), "Arcturus", pos="above left", gap=1)
    c.text((-R_TIP * K * 0.72, R_TIP * K * 0.72), "tip of the red giant branch", pos="above left", gap=2, halo=True)
    c.text((-R_AGB * K * 0.72, R_AGB * K * 0.72), "asymptotic giant branch", pos="above left", gap=2)
