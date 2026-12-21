"""E1, Chapter 5, fig:cap-molecules. (a) A non-polar molecule: a nucleus (dot, accent) in a cloud of electrons
(tinted disc). With no field the centres coincide. In a field E to the right, the cloud moves left and the nucleus
right, and the small moment p points along E. The shift is drawn far too large: it is about half the radius of the
cloud here, while in a field of 1e6 V/m the real shift is about 1e-5 of the size of the atom. (b) Nine polar molecules
drawn as arrows of their moments, at fixed angles (a fixed list, as if random). With no field the angles are spread
over all directions. In a field E to the right, each angle is reduced to 0.55 of its value: the moments turn a
little toward E, most still far from it."""

import math

from phb.figlib import FULL, figure, tint
from phb.figlib import physics as ph

ALT = ("Two parts. Left, a non-polar molecule: with no field, a dot in the centre of a round tinted cloud; in a "
       "field E pointing right, the cloud has moved a little to the left and the dot a little to the right, with a "
       "short arrow p pointing right. Right, nine polar molecules drawn as arrows: with no field they point in all "
       "directions; in a field E pointing right, each arrow has turned a little toward the right, but most still "
       "point far from it.")

# angles of the nine polar molecules with no field, degrees (fixed, so the figure does not change)
ANGLES = (20, 160, -110, 75, -35, 200, 120, -70, 250)
TURN = 0.55


def _wrap(a: float) -> float:
    return (a + 180) % 360 - 180


def _cloud(c, p, nucleus, r=0.42):
    c.circle(p, r, fill=tint("accent", 0.8), color="muted", width=0.4)
    c.point(nucleus, color="accent", r=2.2)


def _dipole(c, p, a, L=0.36):
    u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
    c.arrow((p[0] - L * u[0], p[1] - L * u[1]), (p[0] + L * u[0], p[1] + L * u[1]), width=0.9)


@figure("e1-05-molecules", size=(FULL, 1.9), alt=ALT)
def molecules(c):
    c.view(-0.4, 10.4, -0.9, 2.5)
    # (a) non-polar
    _cloud(c, (0.75, 0.8), (0.75, 0.8))
    c.text((0.75, -0.35), "no field", pos="center")
    s = 0.12
    _cloud(c, (3.15 - s, 0.8), (3.15 + s, 0.8))
    c.arrow((3.10, 0.8), (3.60, 0.8), color="ink", width=1.0, label=r"\mathbf{p}", pos="above")
    c.text((3.15, -0.35), "in a field", pos="center")
    c.arrow((2.55, 1.75), (3.75, 1.75), color="muted", width=0.8, label=r"\mathbf{E}", pos="right")
    c.text((-0.3, 2.25), "(a)", pos="right")
    # (b) polar
    grid = [(x, y) for y in (1.4, 0.75, 0.1) for x in (0, 0.85, 1.7)]
    for (x, y), a in zip(grid, ANGLES, strict=True):
        _dipole(c, (5.2 + x, y), a)
        _dipole(c, (8.3 + x, y), TURN * _wrap(a))
    c.text((6.05, -0.6), "no field", pos="center")
    c.text((9.15, -0.6), "in a field", pos="center")
    c.arrow((8.4, 2.05), (9.9, 2.05), color="muted", width=0.8, label=r"\mathbf{E}", pos="right")
    c.text((4.6, 2.25), "(b)", pos="right")
