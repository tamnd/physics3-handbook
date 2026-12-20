"""E1, Chapter 13, fig:emw-dipole-lines. The lines of E of a short oscillating dipole at one moment.

The dipole is along z at the origin, p(t) = p0 cos(wt). In the plane of the dipole the lines of E are the curves
psi = const of the flux function psi = sin^2(theta) [cos(wt - kr)/(kr) - sin(wt - kr)] (griffiths2017, chapter 11;
E_r ~ d psi/d theta /(r^2 sin theta), E_theta ~ -d psi/dr /(r sin theta)). Near the dipole psi tends to
sin^2(theta)/(kr), the lines of a static dipole; far away it is -sin^2(theta) sin(wt - kr), a wave that moves out at
c. Lengths in wavelengths (k = 2 pi), drawn at wt = 0. The region r < 0.25 wavelength, where the lines crowd, is left
out.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K = 2 * math.pi
WT = 0.0
RMIN = 0.25
LEVELS = (-0.8, -0.5, -0.2, 0.2, 0.5, 0.8)
XR, ZR = 3.0, 1.55


def psi(x, z, wt=WT):
    r = math.hypot(x, z)
    if r < RMIN:
        return float("nan")
    s2 = (x / r) ** 2
    return s2 * (math.cos(wt - K * r) / (K * r) - math.sin(wt - K * r))


# near the dipole psi is the static flux function sin^2/(kr); far away the wave part dominates
assert abs(psi(0.0001 + 0.31, 0) * K * 0.31 - (math.cos(-K * 0.31) - K * 0.31 * math.sin(-K * 0.31))) < 1e-3
assert abs(psi(4.0, 0) + math.sin(-K * 4.0)) < 0.05

ALT = ("Closed loops of electric field lines around a short vertical antenna at the centre, with a plus sign at its "
       "top and a minus sign at its bottom. The loops are shaped like beans lying on their sides, one row to the left "
       "and one to the right, and they get larger and farther apart going out. No loops lie straight above or below "
       "the antenna. Two grey circles mark one and two wavelengths from the antenna.")


@figure("e1-13-dipole-lines", size=(FULL, 2.75), aspect="equal", alt=ALT)
def dipole_lines(c):
    c.view(-XR, XR, -ZR, ZR)
    for lv in LEVELS:
        for line in ph.contour(psi, (-XR, XR, -ZR, ZR), lv, n=260):
            if np.sum(np.hypot(*np.diff(line, axis=0).T)) > 0.6:
                c.path(line, color="ink", width=style.CTRL)
    for r in (1, 2):
        c.circle((0, 0), r, color="muted", width=style.CONSTR)
    c.label((1.0 * math.cos(0.6), 1.0 * math.sin(0.6)), "\\lambda", pos="above right", size="small", halo=True)
    c.label((2.0 * math.cos(0.6), 2.0 * math.sin(0.6)), "2\\lambda", pos="above right", size="small", halo=True)
    c.segment((0, -0.22), (0, 0.22), color="ink", width=style.CURVE)
    c.label((0, 0.22), "+", pos="above", size="small")
    c.label((0, -0.22), "-", pos="below", size="small")
