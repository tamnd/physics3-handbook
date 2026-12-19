"""E1, Chapter 7, fig:mag-dipole-trap. A proton caught in the field of a dipole, computed.

Units: the radius of the planet is 1, q/m = 1, and the dipole has the strength M, B = M (3 (z.r) r - z r^2)/r^5.
The proton starts on the equator at r = 3 with the speed 1 and the pitch angle 30 degrees to the field. Its path
comes from the Boris method (_e1_07.boris) and is drawn in the plane of its field line: the distance from the axis
against z. The azimuthal drift round the axis is left out by this view. For a small gyroradius the mirror point is
where B = B_eq / sin^2 30, by the constant magnetic moment of the gyration: the latitude 33 degrees. Here the
gyroradius at the equator is 0.045, large enough to see, and the computed path turns back about 4 degrees farther,
an effect of the finite gyroradius (the error falls as M grows: 3 degrees for M = 400, 2 for M = 600).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from _e1_07 import boris, dipole3, dipole_line

M = 300.0
L0, ALPHA = 3.0, math.radians(30)
BEQ = M / L0 ** 3
fB = lambda p: M * dipole3(p)
x0 = np.array([L0, 0.0, 0.0])
v0 = np.array([0.0, math.sin(ALPHA), math.cos(ALPHA)])    # B at the equator points along -z; the y part gyrates
xs, vs = boris(1.0, np.zeros(3), fB, x0, v0, dt=0.03 / BEQ, n=int(25 * BEQ / 0.03))
RHO = np.hypot(xs[:, 0], xs[:, 1])
Z = xs[:, 2]
assert abs(np.linalg.norm(vs[-1]) - 1.0) < 1e-9          # the magnetic field does no work

# the mirror latitude from B(lambda)/B_eq = sqrt(1 + 3 sin^2) / cos^6 = 1/sin^2(alpha)
def ratio(lam):
    return math.sqrt(1 + 3 * math.sin(lam) ** 2) / math.cos(lam) ** 6


lo, hi = 0.0, 1.2
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if ratio(mid) < 1 / math.sin(ALPHA) ** 2 else (lo, mid)
LAM_M = lo
lam_path = np.arctan2(Z, RHO)
assert 0 < np.max(np.abs(lam_path)) - LAM_M < math.radians(5)

ALT = ("A planet seen from the side, with the field lines of a dipole in loops from the south to the north on both "
       "sides. On the right, the computed path of a proton winds in a tight spiral along one field line, from the "
       "region above the equator up toward the north and down toward the south. It turns back at two mirror points "
       "where the field lines crowd together, at the same latitude north and south.")


@figure("e1-07-dipole-trap", size=(FULL * 0.9, 2.5), alt=ALT)
def trap(c):
    c.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill="white")
    for L in (2.0, 3.0, 4.0):
        p = dipole_line(L)
        c.curve(p, color="accent", width=style.VECTOR)
        c.curve(p * np.array([-1, 1]), color="accent", width=style.VECTOR)
    c.curve(np.stack([RHO, Z], axis=1)[::4], color="ink", width=0.45)
    for k in (int(np.argmax(lam_path)), int(np.argmin(lam_path))):
        c.point((RHO[k], Z[k]), r=2.2, color="ink")
    k = int(np.argmax(lam_path))
    c.text((RHO[k] + 0.25, Z[k] + 0.1), "mirror point", pos="right", size="small")
    c.text((0, 0), "planet", pos="center", size="small")
