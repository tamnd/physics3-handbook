"""B1, Chapter 5, fig:bik-exr-tracks, problem exr:bik-tracks-dir. Two tracks of one bicycle on a grid of 0.5 m, from the
model of _b1_05.py, for travel from right to left with the wheelbase w = 1.1 m. Track A is the back track (a sine of
amplitude 0.30 m and wavelength 4.4 m), track B the front track. The dashed lines are the tangents of A at P and Q.
The asserts check the answers of the problem: drawn to the left, both tangents first meet B at 1.1 m from their
points; drawn to the right, they first meet B at 0.90 m and 0.34 m, about 1.8 and 0.7 squares."""

import math

import numpy as np

from phb.figlib import figure

from _b1_05 import tracks

W = 1.1
A, L, SHIFT = 0.30, 4.4, 0.4                         # m: a sine of amplitude A and wavelength L
K = 2 * math.pi / L
XP, XQ = -1.5, 1.5
X0, X1, Y0, Y1 = -3.0, 3.0, -0.75, 0.75


def y(x):
    return A * np.sin(K * (x - SHIFT))


def dy(x):
    return A * K * np.cos(K * (x - SHIFT))


XS = np.linspace(-6.0, 6.0, 24001)
BACK, FRONT = tracks(XS, y, dy, W, sign=-1.0)
VIS = (FRONT[:, 0] > X0) & (FRONT[:, 0] < X1)


def meets(x0):
    """The distances along the tangent at x0, forward (to the left) and back, to the first crossings with B."""
    p = np.array([x0, y(x0)])
    u = -np.array([1.0, dy(x0)]) / math.hypot(1.0, dy(x0))
    n = np.array([-u[1], u[0]])
    sd = (FRONT - p) @ n
    al = (FRONT - p) @ u
    cr = np.where((np.diff(np.sign(sd)) != 0) & VIS[:-1])[0]
    fwd = min(al[j] for j in cr if al[j] > 0.05)
    back = min(-al[j] for j in cr if al[j] < -0.05)
    return p, u, fwd, back


TANS = [meets(XP), meets(XQ)]
for _, _, fwd, _ in TANS:
    assert abs(fwd - W) < 0.01                       # (c): 2.2 squares of 0.5 m
assert abs(TANS[0][3] - 0.90) < 0.02 and abs(TANS[1][3] - 0.34) < 0.02     # (b): to the right they differ
assert np.all(np.abs(BACK[(XS > X0) & (XS < X1), 1]) < Y1 - 0.1)
assert np.all(np.abs(FRONT[VIS, 1]) < Y1 - 0.05)

ALT = ("Two solid curves, labelled A and B, on a square grid seen from above. Curve A is smooth and winds gently; "
       "curve B winds around it, swings farther to each side and crosses it several times. Two points on A, P on "
       "the left and Q on the right, each have a dashed straight line that touches A there and runs on to both "
       "sides.")


@figure("b1-05-exr-tracks", size=(4.5, 1.25), alt=ALT)
def exr_tracks(c):
    c.view(X0, X1, Y0, Y1)
    c.grid(X0, X1, Y0, Y1, step=0.5)
    keep = (XS > X0) & (XS < X1)
    c.path(BACK[keep][::20], color="ink", width=1.1)
    c.path(FRONT[VIS][::20], color="ink", width=1.1)
    for (p, u, _, _), name in zip(TANS, ("P", "Q")):
        c.line(p, p + u, color="muted", width=0.8, dash="dashed")
        c.point(p, name, pos="below", r=2.0)
    i = int(np.argmin(np.abs(BACK[:, 0] - 2.6)))
    c.label(BACK[i], "A", pos="below")
    j = int(np.argmin(np.abs(FRONT[:, 0] + 2.6)))
    c.label(FRONT[j], "B", pos="above")
