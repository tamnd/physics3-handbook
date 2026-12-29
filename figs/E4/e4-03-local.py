"""E4, Chapter 3, fig:fim-local. The local field: the imagined sphere round a molecule, and the dipoles inside it.

A polarized block (grey) with E and P upward. (a) The imagined sphere of radius 1 round the molecule (accent dot),
dashed. The material outside ends on its wall with the bound charge sigma_b = P.n, n pointing from the material into
the sphere, so sigma_b = -P cos(theta) with theta from the top: negative on the upper wall, positive on the lower one.
Seven signs on each half are spaced in steps of equal charge along the drawn circle, |cos theta| d theta, at
sin(theta) = -6/7, -4/7, ..., 6/7, so they crowd at the poles. The field of that charge at the centre is P/(3 eps0),
upward (ink arrow from the molecule). (b) The dipoles inside the sphere, on a cubic grid of step 0.3, all upward;
the one at the centre in accent. Their fields at the centre cancel (exr:fim-cubic). Asserted: the sign of the charge
on each wall, the field at the centre of a sphere with sigma = -P cos(theta) (P/(3 eps0) upward, by summing rings),
and the cancellation for the grid points inside the sphere (the full three-dimensional cubic sum).
"""

import math

import numpy as np

from _e4_03b import MATTER, minus, plus
from phb.figlib import FULL, figure, style

R = 0.95
N = 7
ANGLES = [math.asin(-1 + (2 * k + 1) / N) for k in range(N)]      # from the top, signed


def sigma(theta):
    """The bound charge per area on the wall at the angle theta from the top, for P = 1 upward."""
    n = (-math.sin(theta), -math.cos(theta))      # from the material into the sphere
    return n[1]


assert sigma(0.3) < 0 and sigma(math.pi - 0.3) > 0
# the field at the centre of the sphere, in units of P/eps0, by summing rings: dE_z = -sigma cos(t) sin(t) dt / 2
TS = (np.arange(20000) + 0.5) * math.pi / 20000
EZ = sum(-sigma(t) * math.cos(t) * math.sin(t) / 2 for t in TS) * math.pi / 20000
assert abs(EZ - 1 / 3) < 1e-6

# the cubic grid inside a sphere of radius 10 steps: sum of (3 z^2 - r^2)/r^5 vanishes
G = np.arange(-10, 11)
X, Y, Z = np.meshgrid(G, G, G, indexing="ij")
RR = X ** 2 + Y ** 2 + Z ** 2
IN = (RR > 0) & (RR <= 100)
assert abs(np.sum((3 * Z[IN] ** 2 - RR[IN]) / RR[IN] ** 2.5)) < 1e-9

STEP = 0.3
GRID = [(i * STEP, j * STEP) for i in range(-3, 4) for j in range(-3, 4)
        if math.hypot(i * STEP, j * STEP) < R - 0.12]
assert len(GRID) == 21

ALT = ("Two panels of a grey polarized material, with an arrow E pointing up beside each. (a) A dashed circle, the "
       "imagined sphere, with an accent dot at its centre, the molecule. Minus signs sit just outside the upper "
       "half of the circle and plus signs just outside the lower half, crowded near the top and the bottom. An "
       "arrow from the molecule points up, labelled P over three epsilon zero. (b) The same circle, white inside, "
       "holding small upward arrows on a square grid, the dipoles; the one at the centre is in accent. Below, the "
       "sum of their fields at the centre is zero.")


def block(c):
    c.view(-2.05, 1.6, -1.45, 1.4)
    c.polygon([(-1.5, -1.3), (1.5, -1.3), (1.5, 1.3), (-1.5, 1.3)], fill=MATTER, color=None, layer=1)
    c.arrow((-1.8, -0.35), (-1.8, 0.35), color="ink", width=style.VECTOR)
    c.label((-1.8, 0.0), "\\mathbf{E}", pos="left", gap=2)


@figure("e4-03-local", size=(FULL, 2.1), panels=2, alt=ALT)
def local(a, b):
    # (a) the imagined sphere and the charge on its wall
    block(a)
    a.circle((0, 0), R, color="ink", width=style.VECTOR, dash="dashed")
    for t in ANGLES:
        r = R + 0.1
        minus(a, (r * math.sin(t), r * math.cos(t)), 0.065)
        plus(a, (r * math.sin(t), -r * math.cos(t)), 0.065)
    a.arrow((0, 0.06), (0, 0.6), color="ink", width=style.VECTOR)
    a.label((0, 0.36), "\\mathbf{P}/3\\varepsilon_0", pos="right", gap=3)
    a.circle((0, 0), 0.06, color=None, fill="accent")
    a.caption = "the imagined sphere"

    # (b) the dipoles inside it
    block(b)
    b.circle((0, 0), R, color="ink", width=style.VECTOR, dash="dashed", fill="white", layer=1)
    for x, y in GRID:
        col = "accent" if x == 0 and y == 0 else "ink"
        b.arrow((x, y - 0.09), (x, y + 0.09), color=col, width=style.CURVE if col == "accent" else style.VECTOR)
    b.label((0, -1.14), "\\textstyle\\sum_i \\mathbf{E}_i = 0", pos="center", halo=True)
    b.caption = "the dipoles inside"
