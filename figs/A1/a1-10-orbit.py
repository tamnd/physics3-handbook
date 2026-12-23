"""A1, Chapter 10, fig:mwy-orbit. The galaxy seen from above, with the orbit of the Sun (the still picture of the
moving figure mwy-galaxy).

The disk is seen from the north galactic pole, so it turns clockwise. The Sun is R0 = 8.2 kpc from the centre and
goes around at v0 = 230 km/s, so one turn takes 2 pi R0 / v0 = 219 million years (ex:mwy-sun-orbit). The distances
are to scale. The arms are a sketch: four logarithmic spirals of pitch angle 12 degrees, trailing (their outer parts
lag behind the turning) that cross the line from the centre through the Sun at 4.7, 6.6, 9.2
and 12.9 kpc, and a short spur, the Local arm, near the Sun; the bar is drawn 5 kpc long each side of the
centre, at 30 degrees to the line from the Sun to the centre, roughly as blandhawthorn2016 describe it. The disk is
drawn out to 15 kpc.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

from _a1_10 import H_DISK, KPC, MYR, R0, R_EDGE, V0

PITCH = math.radians(12)
T_SUN = 2 * math.pi * R0 * KPC / (V0 * 1e3) / MYR
assert round(T_SUN) == 219
ARM0 = [math.radians(60) + 0.39 + k * math.pi / 2 for k in range(4)]    # the angles at which the arms start
CROSS = sorted(4.6 * math.exp((math.radians(270) + 2 * math.pi * n - a) * math.tan(PITCH))
               for a in ARM0 for n in range(-1, 3) if math.radians(270) + 2 * math.pi * n >= a)
assert [round(r, 1) for r in CROSS if r <= 15] == [4.7, 6.6, 9.2, 12.9]

ALT = ("The galaxy seen from above, to scale. A disk of stars 30 kiloparsecs across, brighter toward the middle, "
       "with a bar across the centre and four spiral arms that wind outward. The Sun is marked 8.2 kiloparsecs below "
       "the centre, near a short arm, on a dashed circle that is its orbit. An arrow on the circle shows that the "
       "disk turns clockwise in this view, and a label gives one turn of the Sun as about 220 million years. A bar "
       "at the bottom marks 5 kiloparsecs.")


def spiral(phi0: float, r0: float, r1: float, n: int = 120) -> np.ndarray:
    """A trailing logarithmic arm from the radius r0 to r1 (kpc) that starts at the angle phi0 (radians)."""
    r = np.geomspace(r0, r1, n)
    phi = phi0 + np.log(r / r0) / math.tan(PITCH)
    return np.stack([r * np.cos(phi), r * np.sin(phi)], axis=1)


@figure("a1-10-orbit", size=(3.4, 3.4), alt=ALT)
def orbit(c):
    for r in np.arange(R_EDGE, 0, -0.5):
        c.circle((0, 0), r, fill=tint("ink", 0.95 - 0.5 * math.exp(-r / H_DISK)), color=None)
    bar = math.radians(90 - 30)       # the near end of the bar is at positive longitude, on the left
    u = np.array([math.cos(bar), math.sin(bar)])
    c.path([-5 * u, 5 * u], color=tint("ink", 0.55), width=7.0)
    for a0 in ARM0:
        c.path(spiral(a0, 4.6, 15.0), color=tint("ink", 0.68), width=2.6)
    c.path(spiral(math.radians(248), 7.8, 9.0, 30), color=tint("ink", 0.75), width=2.0)
    c.circle((0, 0), R0, color="accent", width=style.CTRL, dash="dashed")
    a = np.radians(np.linspace(-115, -140, 20))
    c.path(np.stack([(R0 + 1.0) * np.cos(a), (R0 + 1.0) * np.sin(a)], axis=1), color="accent",
           width=style.VECTOR, arrow="->")
    c.point((0, 0), color="ink", r=1.6)
    c.text((0, 0), "centre", pos="below right", gap=2)
    sun = (0.0, -R0)
    c.point(sun, color="accent", r=2.2)
    c.text(sun, "Sun", pos="below right", gap=3, color="accent")
    c.text(5 * u, "bar", pos="above right", gap=2)
    q = R0 * np.array([math.cos(math.radians(-45)), math.sin(math.radians(-45))])
    c.path([q, (11.5, -14.2)], color="accent", width=style.CONSTR)
    c.text((11.5, -14.2), "orbit of the Sun", pos="below", gap=2, color="accent")
    c.text((-R_EDGE, R_EDGE), "one turn: 220 million years", pos="right", gap=0)
    ph.dimension(c, (-R_EDGE, -R_EDGE - 0.8), (-R_EDGE + 5, -R_EDGE - 0.8), r"5\ \mathrm{kpc}")
