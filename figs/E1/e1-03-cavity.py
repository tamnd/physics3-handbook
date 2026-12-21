"""E1, Chapter 3, fig:gau-cavity. The cut through a long metal rod (radius 2.2) with a long round hole (radius 1,
centre at x = -0.6) off its axis, and a long charged wire (line charge lambda, labelled q) in the hole at the point Q.
The rod has no net charge. In the hole the field is that of the wire and of its image -lambda at the inverse
point a^2/d, which makes the wall one equipotential (assert). The wall carries -lambda in total, crowded near
the wire (assert, by a sum over the wall); the outer surface carries +lambda, spread evenly, whatever the place of
the wire, so the field outside is that of a line charge lambda on the axis of the rod. Both sets of lines leave in
equal numbers per charge: 16 lines end on the wall, and 16 leave the outer surface."""

import math

import numpy as np
from _e1_03 import charge, draw_lines
from _e1_03b import cavity_field, trace_fn

from phb.figlib import FULL, figure, style, tint

RO, A = 2.2, 1.0
C = np.array([-0.6, 0.0])
Q = np.array([-0.15, 0.35])
D = Q - C
IMG = C + A * A * D / float(D @ D)

# the wall is one equipotential: -ln|r - Q| + ln|r - Q'| is the same all round (2k = 1, lambda = 1)
TH = np.linspace(0, 2 * math.pi, 721)[:-1]
WALL = C + A * np.stack([np.cos(TH), np.sin(TH)], axis=1)
POT = -np.log(np.hypot(*(WALL - Q).T)) + np.log(np.hypot(*(WALL - IMG).T))
assert np.ptp(POT) < 1e-9
# the charge on the wall: sigma = -eps0 E_n with E_n along the normal into the metal; eps0 = 1/(2 pi)
SIG = []
for (x, y), th in zip(WALL, TH):
    ex, ey = cavity_field(x - 1e-7 * math.cos(th), y - 1e-7 * math.sin(th), A, Q, C)
    SIG.append(-(ex * math.cos(th) + ey * math.sin(th)) / (2 * math.pi))
SIG = np.array(SIG)
assert abs(SIG.sum() * A * (TH[1] - TH[0]) + 1) < 1e-4 and (SIG < 0).all()


def wall_signs(n):
    """n points on the wall at equal steps of its charge."""
    c = np.concatenate([[0], np.cumsum(-SIG)])
    tg = (np.arange(n) + 0.5) / n * c[-1]
    return [TH[min(int(np.searchsorted(c, v)) - 1, len(TH) - 1)] for v in tg]


def hole_lines(n=16):
    out = []
    keep = lambda x, y: (x - C[0]) ** 2 + (y - C[1]) ** 2 < (A - 0.01) ** 2
    for j in range(n):
        t = 2 * math.pi * (j + 0.5) / n
        p0 = (Q[0] + 0.14 * math.cos(t), Q[1] + 0.14 * math.sin(t))
        out.append(trace_fn(lambda x, y: cavity_field(x, y, A, Q, C), p0, h=0.01, nmax=400, keep=keep))
    return out


def outer_lines(n=16):
    out = []
    for j in range(n):
        t = 2 * math.pi * (j + 0.5) / n
        rr = np.linspace(RO, 3.3, 30)
        out.append(np.stack([rr * math.cos(t), rr * math.sin(t)], axis=1))
    return out


ALT = ("The cut through a thick metal rod with a round hole off its centre. A positive charged wire sits in the hole, "
       "off the centre of the hole. Sixteen field lines leave the wire and end on the wall of the hole, where minus "
       "signs crowd on the side nearest the wire. The metal has no lines. Outside, plus signs are spread evenly round "
       "the rod and sixteen straight lines point out from its centre, as for a charge on the axis of the rod.")


@figure("e1-03-cavity", size=(FULL, 2.8), alt=ALT)
def cavity(c):
    t = np.linspace(0, 2 * math.pi, 241)
    ring = np.stack([RO * np.cos(t), RO * np.sin(t)], axis=1)
    hole = np.stack([C[0] + A * np.cos(t[::-1]), C[1] + A * np.sin(t[::-1])], axis=1)
    c.path(np.vstack([ring, hole]), color=None, closed=True, fill=tint("muted", 0.75), layer=0)
    c.path(ring, color="ink", width=style.VECTOR, closed=True)
    c.path(hole, color="ink", width=style.VECTOR, closed=True)
    draw_lines(c, hole_lines(), width=style.CTRL, heads=(0.5,))
    draw_lines(c, outer_lines(), width=style.CTRL, heads=(0.6,))
    for th in wall_signs(16):
        c.label((C[0] + 1.12 * A * math.cos(th), C[1] + 1.12 * A * math.sin(th)), "-", pos="center", gap=0)
    for j in range(16):
        th = 2 * math.pi * (j + 0.5) / 16 + math.pi / 16
        c.label((0.92 * RO * math.cos(th), 0.92 * RO * math.sin(th)), "+", pos="center", color="accent", gap=0)
    charge(c, tuple(Q), 1, r=0.11)
    c.label(tuple(Q), "q", pos="above left", gap=5, halo=True)
    c.label((1.25, -0.2), r"\mathbf{E} = 0", pos="center")
    c.text((1.25, 0.25), "metal", pos="center", color="mutedtext")
