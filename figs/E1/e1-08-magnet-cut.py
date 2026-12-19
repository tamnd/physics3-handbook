"""E1, Chapter 8, fig:bsv-magnet-cut. A bar magnet modelled as a short solenoid of radius 0.5 and length 2 with 12
turns (coil: the exact loop fields). (a) Its field lines, traced with RK4 from flux-equal radii on the middle plane:
they leave the north end, go round outside, enter the south end and close inside. (b) The magnet cut in two and the
halves pulled apart (two solenoids of 6 turns, centres 3.2 apart). Each half has a north and a south end. A dashed
circle stands for a closed sphere round one end; the flux of B out of that sphere, summed over its surface, is zero
to 1e-3 of the flux inside the magnet (assert)."""

import math

import numpy as np
from _e1_08 import coil, flux_starts, line_rz, side_view

from phb.figlib import FULL, figure, style

RA = 0.5


def turns(z0, length, n):
    return [z0 - length / 2 + length / n * (k + 0.5) for k in range(n)]


F1 = coil(turns(0.0, 2.0, 12), a=RA)
Z2 = turns(-1.6, 1.0, 6) + turns(1.6, 1.0, 6)
F2 = coil(Z2, a=RA)
BOX = (0.0, 2.6, -3.6, 3.6)


def lines(f, zc, n, rmax=0.45):
    st = flux_starts(lambda r, z: np.array([f(float(x), zc)[1] for x in r]), rmax, n, z=zc, steps=150)
    return [line_rz(f, (s, zc), BOX, h=0.03, nmax=3000, wires=[(RA, z) for z in (Z2 if f is F2 else turns(0, 2, 12))],
                    stop_wire=0.03) for s in st]


L1 = lines(F1, 0.0, 6)
L2 = lines(F2, -1.6, 5) + lines(F2, 1.6, 5)
# the flux out of a sphere of radius 0.8 round the north end of the left half, at z = -1.1
SC, SR = -1.1, 0.8
th = np.linspace(0, math.pi, 2001)
tm = 0.5 * (th[1:] + th[:-1])
out = 0.0
for t, dt in zip(tm, np.diff(th)):
    rho, z = SR * math.sin(t), SC + SR * math.cos(t)
    br, bz = F2(rho, z)
    out += (br * math.sin(t) + bz * math.cos(t)) * 2 * math.pi * rho * SR * dt
r = np.linspace(0, RA * 0.999, 2000)
inside = float(np.sum([F2(float(x), -1.6)[1] * 2 * math.pi * float(x) for x in r]) * (r[1] - r[0]))
assert abs(out) < 1e-3 * inside, (out, inside)

ALT = ("(a) A bar magnet drawn as a grey bar, marked S at the left end and N at the right end, with closed field "
       "lines that run through it from S to N and round outside from N back to S. (b) The same magnet cut in two and "
       "the halves pulled apart. Each half is marked S on the left and N on the right and has its own field lines. "
       "A dashed circle goes round the N end of the left half.")


def magnet(c, z0, length, labels=True):
    c.region([(z0 - length / 2, -RA), (z0 + length / 2, -RA), (z0 + length / 2, RA), (z0 - length / 2, RA)], "muted",
             k=0.75, edge="ink")
    c.label((z0 - length / 2 + 0.22, 0.0), r"\mathrm{S}", pos="center", size="small")
    c.label((z0 + length / 2 - 0.22, 0.0), r"\mathrm{N}", pos="center", size="small")


def draw(c, ls):
    for pts in ls:
        for flip in (False, True):
            q = side_view(pts, flip)
            c.path(q, color="accent", width=0.6)
            k = int(np.argmax(np.abs(q[:, 1]) * (np.abs(q[:, 1]) > 0)))
            if 0 < k < len(q) - 1 and abs(q[k, 1]) > 0.7:
                d = q[k + 1] - q[k - 1]
                d = d / np.linalg.norm(d)
                c.arrow(q[k] - 0.1 * d, q[k] + 0.1 * d, color="accent", width=0.6)


@figure("e1-08-magnet-cut", size=(FULL, 2.0), panels=2, alt=ALT)
def magcut(a, b):
    a.view(-3.4, 3.4, -2.4, 2.4)
    draw(a, L1)
    magnet(a, 0.0, 2.0)
    a.caption = "a bar magnet"

    b.view(-3.4, 3.4, -2.4, 2.4)
    draw(b, L2)
    magnet(b, -1.6, 1.0)
    magnet(b, 1.6, 1.0)
    b.circle((SC, 0.0), SR, color="ink", width=style.CTRL, dash="dashed")
    b.caption = "cut in two"
