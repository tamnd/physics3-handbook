"""M2, Chapter 7, fig:trw-stretch-piece. A small piece of a string, at rest and tilted.

The piece spans dx along x. When the string carries a wave the piece tilts by the slope dy/dx, and its length becomes
sqrt(dx^2 + dy^2) = dx sqrt(1 + (dy/dx)^2), which is longer by about (1/2)(dy/dx)^2 dx. The tension does the work
F_T times this stretch, the potential energy of the piece (der:trw-energy).
"""

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

ALT = ("A short horizontal piece of string of length d x, and above it the same piece tilted so that its right end "
       "is higher by d y. The tilted piece is the long side of a right triangle with sides d x and d y. Two arrows "
       "of the tension pull on its ends along the string.")

DX, DY = 2.0, 0.9


@figure("m2-07-stretch-piece", size=(HALF, 1.7), alt=ALT)
def stretch(c):
    c.segment((0, -0.55), (DX, -0.55), color="muted", width=1.4)
    c.label((DX / 2, -0.55), "\\mathrm{d}x", pos="below")
    c.text((DX + 0.1, -0.55), "at rest", pos="right")
    c.segment((0, 0), (DX, DY), color="ink", width=1.6)
    c.segment((0, 0), (DX, 0), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((DX, 0), (DX, DY), color="muted", width=style.CONSTR, dash="dashed")
    c.right_angle((DX, 0), (0, 0), (DX, DY))
    c.label((DX, DY / 2), "\\mathrm{d}y", pos="right")
    c.label((DX / 2, DY / 2), "\\mathrm{d}s", pos="above left")
    u = (DX / (DX ** 2 + DY ** 2) ** 0.5, DY / (DX ** 2 + DY ** 2) ** 0.5)
    ph.force(c, (DX, DY), (0.55 * u[0], 0.55 * u[1]), "F_\\mathrm{T}")
    ph.force(c, (0, 0), (-0.55 * u[0], -0.55 * u[1]), "F_\\mathrm{T}")
