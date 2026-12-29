"""E4, Chapter 3, fig:fim-exr-cubic. Dipoles pointing up on a lattice, seen from the side: cubic, and squashed.

A slice through the lattice, 5 by 5 points: spacing a = 0.5 across, and a (panel a) or 0.9a (panel b) up, along
the dipoles. The chosen dipole at the centre in accent, its four neighbours in the slice (above, below, left and
right) in ink, the others in grey; the two neighbours in front and behind hide behind the chosen one. To the right,
the field at the centre from the six nearest neighbours, in units of p/(4 pi eps0 a^3), as arrows to scale (0.13 per
unit): the two above and below give 2 p/r^3 each, upward, 4 in all for r = a and 2 x 2/0.729 = 5.49 for r = 0.9a;
the four at the sides give p/a^3 each, downward, -4; the sum (accent) is 0 for the cubic lattice and 1.49 for the
squashed one (sol:fim-cubic, against P/(3 eps0) = 4.65 in the same units; the full sum over a large sphere is
1.55). Asserted: these numbers, from the field of a dipole, and the zero sum of the cubic lattice over a sphere.
"""

import numpy as np

from phb.figlib import figure, style

A = 0.5
K = 0.13


def dipole_field(r, p=(0.0, 0.0, 1.0)):
    """The field of a dipole p at the point r from it, in units of 1/(4 pi eps0)."""
    r, p = np.asarray(r, float), np.asarray(p, float)
    d = np.linalg.norm(r)
    return (3 * np.dot(p, r) * r / d ** 2 - p) / d ** 3


def six(c):
    """The z fields at the centre from the neighbours along z (spacing c) and the four at the sides (spacing 1)."""
    up = sum(dipole_field((0, 0, -s * c))[2] for s in (1, -1))
    side = sum(dipole_field(r)[2] for r in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)))
    return up, side


UP_A, SIDE_A = six(1.0)
UP_B, SIDE_B = six(0.9)
assert abs(UP_A - 4) < 1e-12 and abs(SIDE_A + 4) < 1e-12 and abs(UP_A + SIDE_A) < 1e-12
assert round(UP_B, 2) == 5.49 and round(UP_B + SIDE_B, 2) == 1.49
assert round(4 * np.pi / 3 / 0.9, 2) == 4.65         # P/(3 eps0) with n = 1/(0.9 a^3)
G = np.arange(-8, 9)
X, Y, Z = np.meshgrid(G, G, G, indexing="ij")
RR = X ** 2 + Y ** 2 + Z ** 2
IN = (RR > 0) & (RR <= 64)
assert abs(np.sum((3 * Z[IN] ** 2 - RR[IN]) / RR[IN] ** 2.5)) < 1e-9

ALT = ("Two panels, each a square grid of five by five small arrows pointing up, a lattice of dipoles seen from the "
       "side, with the centre arrow in accent and its neighbours above, below, left and right in black; the two "
       "neighbours in front and behind are hidden by the centre arrow. (a) The spacing is a both across and up. "
       "Beside the grid, two arrows give the field at the centre in units of p over 4 pi epsilon zero a cubed: 4 up "
       "from the neighbours above and below, 4 down from the four at the sides, and their sum, an accent dot, is 0. "
       "(b) The rows are closer, 0.9a apart, so the neighbours above and below are nearer. Their arrow is longer, "
       "5.49 up, against 4 down, and the accent sum arrow points up, 1.49.")


def panel(c, s, up, side):
    c.view(-1.75, 2.45, -1.25, 1.25)
    for i in range(-2, 3):
        for j in range(-2, 3):
            if i == 0 and j == 0:
                col, w = "accent", style.CURVE
            elif abs(i) + abs(j) == 1:
                col, w = "ink", style.VECTOR
            else:
                col, w = "muted", style.VECTOR
            c.arrow((i * A, j * s - 0.12), (i * A, j * s + 0.12), color=col, width=w)
    c.path([(-1.2, 0.0), (-1.2, s)], color="muted", width=style.CONSTR, arrow="<->")
    c.path([(0.0, -2 * s - 0.25), (A, -2 * s - 0.25)], color="muted", width=style.CONSTR, arrow="<->")
    c.label((A / 2, -2 * s - 0.25), "a", pos="below", gap=1.5)
    c.segment((1.4, 0.0), (2.35, 0.0), color="muted", width=style.CONSTR)
    c.arrow((1.55, 0.0), (1.55, K * up), color="ink", width=style.VECTOR)
    c.label((1.55, K * up), f"{up:.2f}".rstrip("0").rstrip("."), pos="above", gap=1.5)
    c.arrow((1.85, 0.0), (1.85, K * side), color="ink", width=style.VECTOR)
    c.label((1.85, K * side), f"{side:.0f}", pos="below", gap=1.5)
    total = up + side
    if abs(total) < 1e-9:
        c.point((2.15, 0.0), color="accent", r=2.0)
        c.label((2.15, 0.0), "0", pos="above", color="accent", gap=2)
    else:
        c.arrow((2.15, 0.0), (2.15, K * total), color="accent", width=style.CURVE)
        c.label((2.15, K * total), f"{total:.2f}", pos="above", color="accent", gap=1.5)


@figure("e4-03-exr-cubic", size=(4.75, 2.3), panels=2, alt=ALT)
def exr_cubic(a, b):
    panel(a, A, UP_A, SIDE_A)
    a.label((-1.2, A / 2), "a", pos="left", gap=1.5)
    a.caption = "cubic"
    panel(b, 0.9 * A, UP_B, SIDE_B)
    b.label((-1.2, 0.45 / 2), "0.9a", pos="left", gap=1.5)
    b.caption = "squashed to $0.9a$"
