"""E1, Chapter 10, fig:far-opening. A magnet falls through a copper pipe.

(a) The pipe cut open, drawn to the scale of the lab (in units of the length of the magnet, 10 mm): the magnet is a
cylinder of radius 0.5 and length 1, the pipe has the inside radius 0.75 (15 mm across) and a wall of 0.1 (1.0 mm).
The B lines are computed: they are the curves of constant flux function of the magnet (magnet_flux of _e1_10, a
uniformly magnetized cylinder), with the axis turned to point down, so the north pole is at the bottom. Equal steps
of the flux put the lines close where the field is strong. The rings of induced current sit 1.5 magnet lengths below
and above the centre of the magnet. The magnet falls, so the downward flux through the ring below grows and its
current goes counterclockwise seen from above (its field points up); the flux through the ring above falls and its
current goes clockwise.

(b) The distance fallen against the time, for a pipe 1.0 m long. Plastic pipe: free fall, y = g t^2/2, which reaches
1.0 m at t = sqrt(2/g) = 0.45 s. Copper pipe: the drag is proportional to the speed, so the speed v_t (1 - e^(-t/tau))
approaches the terminal speed v_t = 0.109 m/s with tau = v_t/g = 11 ms, and y = v_t (t - tau (1 - e^(-t/tau))). The
terminal speed is the one of the lab of this chapter (about 0.11 m/s); it reaches 1.0 m at 9.2 s.
"""

import math

import numpy as np
from _e1_10 import G, loop_flux, magnet, magnet_flux, magnet_flux_max, ring

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

# ------------------------------------------------------------------------------------------ (b) the two falls
L = 1.0                        # m, the length of the pipe
VT = 0.109                     # m/s, the terminal speed in the copper pipe
TAU = VT / G                   # s
T_FREE = math.sqrt(2 * L / G)


def y_copper(t):
    return VT * (t - TAU * (1 - math.exp(-t / TAU)))


def t_copper():
    lo, hi = 0.0, 20.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if y_copper(mid) < L else (lo, mid)
    return 0.5 * (lo + hi)


T_CU = t_copper()
assert f"{T_FREE:.2f}" == "0.45" and f"{T_CU:.1f}" == "9.2" and f"{VT:.2f}" == "0.11"     # the printed numbers
assert abs(T_FREE - 0.4515) < 1e-3 and abs(T_CU - 9.185) < 0.01

# ------------------------------------------------------------------------------------------ (a) the B lines
RM, LM = 0.5, 1.0              # the magnet, in units of its length
RI, W = 0.75, 0.1              # the inside radius and the wall of the pipe
Y0, Y1 = -3.0, 3.0             # the part of the pipe that is drawn
YR = 1.5                       # the rings of current, below and above the centre
NL = 40                        # the loops of current on the side of the magnet
BOX = (-1.25, 1.25, -3.6, 3.6)
NG = 200


def psi_grid(box, n):
    """The flux function of the magnet with its north pole down on the grid of contour, computed for all points at
    once: the axial coordinate of magnet_flux is -y, the radius is |x|."""
    x0, x1, y0, y1 = box
    xs, ys = np.linspace(x0, x1, n + 1), np.linspace(y0, y1, n + 1)
    X, Y = np.meshgrid(xs, ys)
    zs = (np.arange(NL) + 0.5) / NL * LM - 0.5 * LM
    F = sum(loop_flux(RM, X, -Y - z, current=LM / NL) for z in zs)
    return xs, ys, F


XS, YS, PSI = psi_grid(BOX, NG)
for (i, j) in ((10, 30), (100, 100), (150, 20), (90, 170)):          # the grid agrees with magnet_flux
    assert abs(PSI[j, i] - magnet_flux(-YS[j], XS[i], RM, LM, NL)) < 1e-12
PMAX = magnet_flux_max(RM, LM, NL)


def psi(x, y):
    i = int(round((x - BOX[0]) / (BOX[1] - BOX[0]) * NG))
    j = int(round((y - BOX[2]) / (BOX[3] - BOX[2]) * NG))
    return PSI[j, i]


def bfield(x, y, h=1e-4):
    """The direction of B from the flux function: B_axial = dPsi/drho / (2 pi rho), B_rho = -dPsi/dz / (2 pi rho),
    with z the axial coordinate (-y here) and rho = |x|."""
    rho, z = abs(x), -y

    def f(r, zz):
        return magnet_flux(zz, r, RM, LM, NL)

    bz = (f(rho + h, z) - f(rho - h, z)) / (2 * h)
    br = -(f(rho, z + h) - f(rho, z - h)) / (2 * h)
    return np.array([math.copysign(1, x) * br, -bz])


LEVELS = [PMAX * k for k in (0.08, 0.2, 0.36, 0.55, 0.78)]
assert bfield(0.0001, -0.0)[1] < 0            # inside the magnet B points down, from S to N
assert bfield(0.0001, -0.9)[1] < 0            # below the north pole too
assert bfield(1.0, 0.0)[1] > 0                # outside, beside the magnet, B points up


def clip(pts, x0, x1):
    """The pieces of a polyline with x0 <= x <= x1."""
    out, cur = [], []
    for p in pts:
        if x0 <= p[0] <= x1 and Y0 - 0.2 <= p[1] <= Y1 + 0.2:
            cur.append(p)
        elif cur:
            out.append(np.array(cur))
            cur = []
    if cur:
        out.append(np.array(cur))
    return [q for q in out if len(q) > 1]


def heads(c, piece, ys):
    """Arrowheads along B where a piece of a B line crosses one of the heights ys (y = 0 only beside the
    magnet)."""
    for k in range(len(piece) - 1):
        (x0, y0), (x1, y1) = piece[k], piece[k + 1]
        for yh in ys:
            if (y0 - yh) * (y1 - yh) < 0 and not (yh == 0.0 and abs(x0) < RM + 0.1):
                m = np.array([x0 + (x1 - x0) * (yh - y0) / (y1 - y0), yh])
                d = bfield(*m)
                d = d / np.hypot(*d)
                c.arrow(m - 0.07 * d, m + 0.07 * d, color="accent", width=style.VECTOR)


ALT = ("Two panels. (a) A copper pipe, cut open, with a cylindrical magnet inside it, north pole down, falling with "
       "the velocity v. Its computed B lines leave the north pole, cross the wall of the pipe and come back to the "
       "south pole. A ring of current in the wall below the magnet goes counterclockwise seen from above, and a ring "
       "above it goes clockwise. (b) A graph of the distance fallen against the time for a pipe 1.0 m long. In a "
       "plastic pipe the magnet falls freely and reaches the bottom at 0.45 s. In the copper pipe it moves at a "
       "nearly constant 0.11 m/s and reaches the bottom at 9.2 s.")


@figure("e1-10-opening", size=(FULL, 3.2), panels=2, share=False, ratios=(1.0, 1.75), alt=ALT)
def opening(a, b):
    # the inside of the far half of the wall, and the two cut walls
    a.region([(-RI, Y0), (RI, Y0), (RI, Y1), (-RI, Y1)], color="muted", k=0.88)
    for s in (-1, 1):
        x0, x1 = sorted((s * RI, s * (RI + W)))
        a.polygon([(x0, Y0), (x1, Y0), (x1, Y1), (x0, Y1)], fill=tint("muted", 0.45), color="ink",
                  width=style.CTRL)
    # the B lines, both sides of the axis
    for i, lev in enumerate(LEVELS):
        for line in ph.contour(psi, BOX, lev, n=NG):
            for piece in clip(line, -RI - W - 0.25, RI + W + 0.25):
                a.path(piece, color="accent", width=style.VECTOR)
                heads(a, piece, (-1.05, 0.0, 1.05) if i % 2 else (0.0,))
    magnet(a, (0, 0), length=LM, width=2 * RM, angle=-90)
    # the falling magnet and the two rings of current
    a.arrow((RI + W + 0.35, 0.45), (RI + W + 0.35, -0.45), color="ink", label=r"\mathbf{v}", pos="right")
    ring(a, (0, -YR), RI + W / 2, axis="y", tilt=0.25, sense=1, label="I", pos="below")
    ring(a, (0, YR), RI + W / 2, axis="y", tilt=0.25, sense=-1, label="I", pos="below")
    a.text((RI + W + 0.05, 2.6), "copper", pos="right", size="small")
    a.caption = "the pipe cut open"

    f = ph.Frame(b, (0, 10), (0, 1.0), box=(0, 0, 5.0, 3.6))
    f.axes("t", "y", "s", "m", xticks=range(0, 11, 2), yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0])
    f.curve(lambda t: 0.5 * G * t * t, 0, T_FREE, color="ink", dash="dashed", n=80)
    f.curve(lambda t: y_copper(t), 0, T_CU, color="accent", n=300)
    b.text(f(T_FREE, 0.72), "plastic", pos="right", size="small")
    b.text(f(5.0, y_copper(5.0)), "copper", pos="above left", size="small", color="accent")
    f.point(T_FREE, L, color="ink")
    f.point(T_CU, L, color="accent")
    b.label(f(T_FREE, L), r"0.45\ \mathrm{s}", pos="right", gap=4)
    b.label(f(T_CU, L), r"9.2\ \mathrm{s}", pos="below right", gap=4, color="accent")
    b.caption = "distance fallen"
