"""E1, Chapter 1, fig:chg-polarization. Polarization of one molecule and of a slab of molecules near a negative charge.

(a) A negative charge on the left. The electron cloud of a molecule is shifted to the right, away from it; the
nucleus is shifted to the left, towards it. The two centres are a distance d apart. The attraction on the nucleus,
which is nearer, is larger than the repulsion on the cloud: by Coulomb's law the arrow lengths are in the ratio
(r + d)^2 / r^2 for centres at r and r + d. (b) A negative balloon at the left of an insulating wall: every molecule
of the wall is shifted the same way, a layer of plus signs on the near surface and minus signs on the far surface.
"""

import math

from _e1_01 import NEG, POS, charge, sign

from phb.figlib import FULL, figure, style, tint

FORCE = "series3"   # the force arrows: a series colour, since the charges use series colours too

R_NEAR, D = 2.0, 0.45            # the distance of the nucleus from the charge, and the shift of the centres
F_NEAR = 1.0                     # the length of the arrow of the attraction
F_FAR = F_NEAR * R_NEAR ** 2 / (R_NEAR + D) ** 2
assert F_FAR < F_NEAR and abs(F_FAR - 0.667) < 0.01


def molecule(c, p, rx, ry, d, pm=True):
    """A molecule at p: the electron cloud (an ellipse of half axes rx, ry) shifted by d/2 to the right, the nucleus
    shifted by d/2 to the left."""
    x, y = p
    pts = [(x + d / 2 + rx * math.cos(t), y + ry * math.sin(t)) for t in [2 * math.pi * k / 60 for k in range(60)]]
    c.polygon(pts, color="muted", width=style.CTRL, fill=tint(NEG, 0.82))
    c.circle((x - d / 2, y), min(rx, ry) * 0.32, color=POS, width=style.CTRL, fill=tint(POS, 0.6))
    if pm:
        sign(c, (x - d / 2, y), 1, size="scriptsize")


def one(c):
    charge(c, (-R_NEAR, 0), 0.3, -1)
    xn, xe = 0.0, D
    molecule(c, (D / 2, 0), 0.9, 0.6, D, pm=True)
    c.point((xe, 0), color=NEG, r=1.4)
    sign(c, (xe + 0.35, 0.0), -1, size="scriptsize")
    c.arrow((xn, -0.95), (xn - F_NEAR, -0.95), color=FORCE, width=style.VECTOR)
    c.arrow((xe, -1.3), (xe + F_FAR, -1.3), color=FORCE, width=style.VECTOR)
    c.helper((xn, -0.55), (xn, -0.95))
    c.helper((xe, -0.2), (xe, -1.3))
    c.text((xn - F_NEAR, -0.95), "attraction", pos="left", size="footnotesize")
    c.text((xe + F_FAR, -1.3), "repulsion", pos="right", size="footnotesize")
    c.label((D / 2, 0.75), "d", pos="above", size="footnotesize")
    c.segment((xn, 0.72), (xe, 0.72), color="ink", width=style.CTRL)
    c.tick((xn, 0.72), (0, 1), length=4)
    c.tick((xe, 0.72), (0, 1), length=4)


def slab(c):
    # the balloon, negative, at the left
    bx, by, br = -1.25, 0.0, 1.05
    c.circle((bx, by), br, color=NEG, width=style.VECTOR, fill=tint(NEG, 0.85))
    for k in range(5):
        a = math.radians(-60 + 120 * k / 4)
        sign(c, (bx + 0.8 * br * math.cos(a), by + 0.8 * br * math.sin(a)), -1)
    c.text((bx, -1.2), "balloon", pos="below", size="footnotesize")
    # the wall
    x0, x1, y0, y1 = 0.0, 3.4, -1.2, 1.2
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.VECTOR, fill=tint("muted", 0.93))
    for i in range(4):
        for j in range(4):
            molecule(c, (x0 + 0.52 + 0.72 * i, y0 + 0.3 + 0.6 * j), 0.27, 0.19, 0.12, pm=False)
    for j in range(5):
        sign(c, (x0 + 0.16, y0 + 0.24 + 0.48 * j), 1, size="scriptsize")
        sign(c, (x1 - 0.16, y0 + 0.24 + 0.48 * j), -1, size="scriptsize")
    c.text(((x0 + x1) / 2, y0), "wall (insulator)", pos="below", size="footnotesize")


ALT = ("Two panels. In the first, one molecule near a negative charge: its electron cloud is shifted away from the "
       "charge and the nucleus is nearer; a short distance separates the two centres. The attraction on the near "
       "positive end is drawn as a longer arrow than the repulsion on the far negative end. In the second, a row of "
       "such molecules in an insulator near a negative balloon, all shifted the same way, with a layer of positive "
       "charge on the surface nearest the balloon and negative charge on the far surface.")


@figure("e1-01-polarization", size=(FULL, 2.0), panels=2, alt=ALT)
def polarization(a, b):
    one(a)
    a.caption = "one molecule"
    slab(b)
    b.caption = "a wall near a balloon"
