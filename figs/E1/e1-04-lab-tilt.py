"""E1, Chapter 4, fig:pot-tray-tilt. The lab of the salt-water tray: what a box that does not stand level does.

The tray, the tins and the battery are those of fig:pot-tray-setup: a tray 30 cm by 20 cm, tins of radius 2.5 cm
with their centres at (7.5, 10) and (22.5, 10) cm, at 9 V and 0 V, and walls that carry no current. In a thin layer
of depth d the current per unit width is sigma d E, so with no charge piling up the potential obeys
div(d grad V) = 0, not Laplace's equation, unless d is the same all over. The box is tilted along its long side, so
d grows linearly with x. The equation is solved by red-black over-relaxation on a grid of 2.5 mm cells, with the
depth of each face between two nodes as its weight.

(a) The change in V when the depth goes from 0.8 cm at the left wall to 1.2 cm at the right wall (a tilt of 4 mm
over 30 cm, under one degree), along the centre line y = 10 cm and along the line y = 17.5 cm. The shallow side
near the + tin has the larger resistance, so more of the 9 V is lost there and V falls everywhere between the tins.
The change is 0 in the tins and largest near the middle: -0.21 V at the centre, -0.25 V at x = 15 cm on y = 17.5 cm.
(b) The reading at the centre (15, 10) against the difference in depth between the right and the left wall. The
symmetry argument of the lab gives 4.5 V only for a level box. The reading moves by about 0.05 V for each mm of
difference, so 4 mm moves it by 0.21 V, as much as the 0.2 V that the lab allows. Tilting the other way gives
9 V minus the value, by the mirror symmetry of the tray.
"""

import numpy as np
from _e1_04 import bilinear

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W, H, h = 30.0, 20.0, 0.25
P, M, R = (7.5, 10.0), (22.5, 10.0), 2.5
nx, ny = int(W / h) + 1, int(H / h) + 1
XS = np.linspace(0, W, nx)
X, Y = np.meshgrid(XS, np.linspace(0, H, ny))
PLUS = np.hypot(X - P[0], Y - P[1]) <= R
MINUS = np.hypot(X - M[0], Y - M[1]) <= R
FIXED = PLUS | MINUS
VALUE = np.where(PLUS, 9.0, 0.0)


def relax_depth(dl: float, dr: float, omega: float = 1.9, tol: float = 1e-7, nmax: int = 40000):
    """Solve div(d grad V) = 0 with the depth d going linearly from dl at x = 0 to dr at x = W. Each node becomes the
    mean of its four neighbours weighted by the depth of the face between them; the walls mirror the node inside."""
    def depth(x):
        return dl + (dr - dl) * x / W
    xe = np.pad(XS, 1, mode="reflect", reflect_type="odd")            # the x of the mirror nodes beyond the walls
    one = np.ones((ny, 1))
    wl, wr = depth(0.5 * (XS + xe[:-2])) * one, depth(0.5 * (XS + xe[2:])) * one
    wv = depth(XS) * one                                                # the faces above and below a node
    s = wl + wr + 2 * wv
    v = np.where(FIXED, VALUE, 4.5).astype(float)
    jj, ii = np.mgrid[0:ny, 0:nx]
    red, black = ((ii + jj) % 2 == 0) & ~FIXED, ((ii + jj) % 2 == 1) & ~FIXED
    for _ in range(nmax):
        change = 0.0
        for mask in (red, black):
            p = np.pad(v, 1, mode="reflect")
            avg = (wl * p[1:-1, :-2] + wr * p[1:-1, 2:] + wv * (p[:-2, 1:-1] + p[2:, 1:-1])) / s
            new = v + omega * (avg - v)
            change = max(change, float(np.abs(new - v)[mask].max()))
            v = np.where(mask, new, v)
        if change < tol:
            return bilinear(v, (0.0, W, 0.0, H))
    raise RuntimeError("the relaxation did not converge")


LEVEL = relax_depth(1.0, 1.0)
TILT = relax_depth(0.8, 1.2)
STEPS = [0.0, 0.1, 0.2, 0.3, 0.4]                                      # dr - dl in cm, about a mean of 1 cm
CENTRE = {s: (LEVEL if s == 0 else TILT if s == 0.4 else relax_depth(1 - s / 2, 1 + s / 2))(15, 10) for s in STEPS}

assert abs(LEVEL(15, 10) - 4.5) < 0.005 and abs(LEVEL(14, 10) - 5.23) < 0.005      # as in fig:pot-tray-setup
assert round(TILT(15, 10) - LEVEL(15, 10), 2) == -0.21                              # -0.21 V at the centre
assert round(TILT(15, 17.5) - LEVEL(15, 17.5), 2) == -0.25                          # -0.25 V near the wall
assert all(abs(CENTRE[s] - 4.5 + 0.52 * s) < 0.02 for s in STEPS)                   # about 0.05 V per mm

ALT = ("Two panels about a box of salt water that does not stand level, so the water is 0.8 centimetres deep at the "
       "left wall and 1.2 centimetres at the right. The first is a graph of the change in the potential that the "
       "tilt makes, against the position x across the tray from 0 to 30 centimetres, along the centre line and "
       "along a line near the wall. The change is zero in the two tins and dips to about minus 0.2 volts between "
       "them, a little more near the wall than on the centre line. The second is a graph of the reading at the "
       "centre of the tray against the difference in depth between the two ends, from minus 4 to plus 4 "
       "millimetres. The points lie on a straight line that falls through 4.5 volts at zero difference, by about "
       "0.05 volts for each millimetre, so 4 millimetres move the reading by about 0.2 volts.")


@figure("e1-04-lab-tilt", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def lab_tilt(a, b):
    f = ph.Frame(a, (0, 30), (-0.3, 0.05), box=(0, 0, 3.0, 2.0))
    for x0, x1 in ((P[0] - R, P[0] + R), (M[0] - R, M[0] + R)):
        a.region([f(x0, -0.3), f(x1, -0.3), f(x1, 0.05), f(x0, 0.05)], color="muted", k=0.85)
    f.axes("x", r"\Delta V", "cm", "V", xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[-0.3, -0.2, -0.1, 0],
           yticklabels=["-0.3", "-0.2", "-0.1", "0"], grid=True)
    f.curve(lambda x: TILT(x, 10.0) - LEVEL(x, 10.0), 0, 30, color="accent", n=600)
    f.curve(lambda x: TILT(x, 17.5) - LEVEL(x, 17.5), 0, 30, color="ink", dash="dashed", n=300)
    a.text(f(26.8, -0.19), r"$y = 10\,\mathrm{cm}$", pos="center", color="accent", size="footnotesize", halo=True)
    a.text(f(26.8, -0.25), r"$y = 17.5\,\mathrm{cm}$", pos="center", size="footnotesize", halo=True)
    a.caption = r"the change in $V$ from the tilt"

    g = ph.Frame(b, (-0.45, 0.45), (4.2, 4.8), box=(0, 0, 2.6, 2.0))
    g.axes(r"\Delta d", r"V(15, 10)", "mm", "V", xticks=[-0.4, -0.2, 0, 0.2, 0.4],
           xticklabels=["-4", "-2", "0", "2", "4"], yticks=[4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8],
           yticklabels=["4.2", "4.3", "4.4", "4.5", "4.6", "4.7", "4.8"], grid=True, xat=4.2)
    b.region([g(-0.45, 4.3), g(0.45, 4.3), g(0.45, 4.7), g(-0.45, 4.7)], color="muted", k=0.88)
    pts = sorted([(s, CENTRE[s]) for s in STEPS] + [(-s, 9.0 - CENTRE[s]) for s in STEPS if s > 0])
    b.path(g.pts([p[0] for p in pts], [p[1] for p in pts]), color="accent", width=style.CURVE)
    for s, v in pts:
        g.point(s, v, color="accent")
    b.text(g(-0.42, 4.31), r"$\pm 0.2\,\mathrm{V}$", pos="right", size="footnotesize")
    b.caption = "the reading at the centre"
