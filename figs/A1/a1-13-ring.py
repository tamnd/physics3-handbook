"""A1, Chapter 13, fig:exo-ring. Light from the star passes through the ring of air around a planet in transit, seen
from the side: a ray low down is blocked by the planet, a ray through the ring is blocked only at the wavelengths
where a gas absorbs, and a ray higher up passes. Not to scale: the ring is drawn many times thicker than it is.

A drawing, with no data. The planet has the radius 1, the air reaches 1.45, and the dashed circles mark the
heights where the air becomes opaque: 1.12 at most wavelengths and 1.32 where a gas absorbs.
"""

import numpy as np
from phb.figlib import WIDE, figure, style, tint

import _a1_13 as s

XP, RP, RA, R1, R2 = 4.0, 1.0, 1.45, 1.12, 1.32
assert RP < R1 < R2 < RA

ALT = ("A drawing seen from the side. On the left, the edge of a large star; in the middle, a dark planet with a "
       "pale ring of air around it; on the right, an arrow to the telescope. Two dashed circles in the ring mark "
       "the height where the air becomes opaque: a low one for most wavelengths and a higher one where a gas "
       "absorbs. Three rays run from the star to the right: a low one ends on the planet, a middle one crosses the "
       "ring between the two circles and goes on dashed, and a high one passes above the ring. The words not to "
       "scale.")


def disc(cx: float, cy: float, r: float, n: int = 180) -> np.ndarray:
    t = np.linspace(0, 2 * np.pi, n)
    return np.stack([cx + r * np.cos(t), cy + r * np.sin(t)], axis=1)


@figure("a1-13-ring", size=(WIDE, 2.3), alt=ALT)
def ring(c):
    c.view(-1.6, 9.2, -2.3, 2.6)
    t = np.linspace(-0.62, 0.62, 80)
    star = np.stack([-6.0 + 5.4 * np.cos(t), 5.4 * np.sin(t)], axis=1)
    c.polygon(np.vstack([star, [[-1.6, star[-1, 1]], [-1.6, star[0, 1]]]]), fill=tint("accent", 0.8), color=None)
    c.path(star, color="accent", width=style.VECTOR)
    c.text((-0.55, -1.7), "star", pos="right")
    c.polygon(disc(XP, 0, RA), fill=tint("ink", 0.88), color=None)
    c.path(disc(XP, 0, R1), color="ink", width=style.CONSTR, dash="dashed")
    c.path(disc(XP, 0, R2), color="ink", width=style.CONSTR, dash="dashed")
    c.polygon(disc(XP, 0, RP), fill="ink", color=None)
    y_low, y_mid, y_high = 0.5, (R1 + R2) / 2, 1.85
    x_hit = XP - float(np.sqrt(RP * RP - y_low * y_low))
    c.path([(-0.55, y_low), (x_hit, y_low)], color="ink", width=style.VECTOR)
    x_in = XP + float(np.sqrt(R2 * R2 - y_mid * y_mid))
    c.path([(-0.62, y_mid), (x_in, y_mid)], color="ink", width=style.VECTOR)
    c.path([(x_in, y_mid), (8.0, y_mid)], color="ink", width=style.VECTOR, dash="dashed", arrow="->")
    c.path([(-0.9, y_high), (8.0, y_high)], color="ink", width=style.VECTOR, arrow="->")
    c.text((8.0, y_high + 0.1), "to the telescope", pos="above left", size="footnotesize")
    c.text((XP, -RA - 0.1), "planet and its air", pos="below", size="footnotesize")
    c.path([(XP + 0.6, -R2 * 0.8), (6.3, -1.25)], color="ink", width=style.CONSTR)
    c.text((6.35, -1.25), "opaque where a gas absorbs", pos="right", size="footnotesize")
    c.path([(XP + 0.5, -R1 * 0.85 - 0.12), (6.3, -0.55)], color="ink", width=style.CONSTR)
    c.text((6.35, -0.55), "opaque at other wavelengths", pos="right", size="footnotesize")
    s.not_to_scale(c, (-0.4, 2.2), pos="right")
