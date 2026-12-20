"""M2, Chapter 5, fig:chn-lab-setup (sec:chn-beaded-string). The set-up of the lab. (a) From the front, to scale: two
chairs back to back with the top bars of their backs 1.00 m high and the clamps D = 1.20 m apart, and the cord with
five beads a = 0.20 m apart. The beads hang 2.5 a theta, 4 a theta and 4.5 a theta below the line of the clamps, with
theta = s/(4.5 a) from the simulated sag s = 7.3 cm (_m2_05_lab); the middle bead hangs s below it. (b) From above, at
about half the scale of (a): the chairs, the cord and the beads, and the phone 1 m in front of the middle bead, with
dashed lines to the end beads. (c) One bead, about 4 times larger than life, from the side: two M10 nuts (8 mm thick,
17 mm across the flats, a hole of 10 mm) hang on the cord of 2 mm, held by a cable tie on each side; the safety line
runs through the holes of the nuts below the cord and outside the ties. The parts inside the nuts are dashed."""

import numpy as np

from _m2_05_lab import A, D, THETA
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three drawings. Part a, from the front: two chairs stand back to back, with books on their seats, and an "
       "elastic cord is clamped to the tops of their backs, D apart. Five beads sit on the cord, a apart, and the cord "
       "sags a little, so that the middle bead hangs a distance s below the dotted line between the clamps. Part b, "
       "from above: the two chairs, the cord between them with the five beads, and a phone in front of the middle "
       "bead, 1 metre away, with two dashed lines from it to the end beads. Part c, one bead from the side, much "
       "larger: two nuts side by side hang on the cord, a cable tie is pulled tight around the cord on each side of "
       "them, and a thin safety line runs through the nuts below the cord and passes outside the ties.")

TOP, SEAT, DEPTH = 1.00, 0.46, 0.42      # chair: top bar, seat height, seat depth (m)
DEPTHS = [0, 2.5, 4.0, 4.5, 4.0, 2.5, 0]


def books(c, x0, x1, y, h):
    for k, (a, b) in enumerate(((0.0, 1.0), (0.06, 0.92), (0.02, 0.96))):
        c.polygon([(x0 + a * (x1 - x0), y + k * h / 3), (x0 + b * (x1 - x0), y + k * h / 3),
                   (x0 + b * (x1 - x0), y + (k + 1) * h / 3), (x0 + a * (x1 - x0), y + (k + 1) * h / 3)],
                  fill="muted", color="ink", width=0.4)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


@figure("m2-05-lab-setup", size=(FULL, 2.9), alt=ALT)
def lab_setup(c):
    c.view(0, 10.6, 0, 5.8)
    s, ox, oy = 3.0, 1.6, 0.55         # (a): units of the drawing per metre, and the foot of the left back

    def P(x, y):
        return (ox + s * x, oy + s * y)

    c.path([P(-0.5, 0), P(D + 0.5, 0)], color="ink", width=0.6)
    for x0, f in ((0.0, -1), (D, 1)):
        c.path([P(x0, 0), P(x0, TOP)], color="ink", width=0.9)
        c.path([P(x0 + f * DEPTH, 0), P(x0 + f * DEPTH, SEAT)], color="ink", width=0.9)
        c.path([P(x0, SEAT), P(x0 + f * DEPTH, SEAT)], color="ink", width=1.4)
        a, b = sorted((x0 + f * 0.05, x0 + f * 0.37))
        books(c, P(a, 0)[0], P(b, 0)[0], P(0, SEAT + 0.01)[1], 0.09 * s)
        cx, cy = P(x0, TOP)
        rect(c, cx - 0.09, cy - 0.16, cx + 0.09, cy + 0.08, fill="muted", color="ink", width=0.4)
    pts = [P(j * A, TOP - d * A * THETA) for j, d in enumerate(DEPTHS)]
    c.path([pts[0], pts[-1]], color="muted", width=0.35, dash="dotted")
    c.path(pts, color="ink", width=0.6)
    for p in pts[1:-1]:
        c.point(p, r=1.8)
    ph.dimension(c, P(0, TOP + 0.13), P(D, TOP + 0.13), "D")
    ph.dimension(c, P(A, TOP - 0.2), P(2 * A, TOP - 0.2), "a")
    ph.dimension(c, P(D / 2 + 0.08, TOP), P(D / 2 + 0.08, TOP - 4.5 * A * THETA), "s")
    c.text(P(-0.5, 1.33), "(a)", pos="right")

    # (b) from above, at about half the scale of (a)
    t, bx, by = 1.6, 7.5, 5.0          # units per metre, and the place of the left clamp

    def Q(x, y):
        return (bx + t * x, by + t * y)

    for x0, f in ((0.0, -1), (D, 1)):
        a, b = sorted((x0, x0 + f * DEPTH))
        c.polygon([Q(a, -0.2), Q(b, -0.2), Q(b, 0.2), Q(a, 0.2)], fill="light", color="ink", width=0.6)
        c.path([Q(x0, -0.2), Q(x0, 0.2)], color="ink", width=1.4)
    c.path([Q(0, 0), Q(D, 0)], color="ink", width=0.6)
    for j in range(1, 6):
        c.point(Q(j * A, 0), r=1.8)
    phone = np.array([D / 2, -1.0])
    rect(c, *Q(D / 2 - 0.08, -1.04), *Q(D / 2 + 0.08, -1.0), fill="ink", color="ink", width=0.5)
    for x in (A, 5 * A):
        c.path([Q(*phone), Q(x, 0)], color="muted", width=0.4, dash="dashed")
    c.label(Q(D / 2 + 0.1, -1.02), "phone", pos="right", math=False)
    c.arrow(Q(D / 2, -0.03), Q(D / 2, -0.97), both=True, color="muted", width=style.CONSTR)
    c.label(Q(D / 2, -0.3), r"1\ \mathrm{m}", pos="right", gap=2, halo=True)
    c.text((6.75, 5.55), "(b)", pos="right")

    # (c) one bead from the side, 0.8 units of the drawing per centimetre
    u, cx, cy = 0.8, 8.75, 1.75        # units per cm, the middle of the bead on the cord

    def R(x, y):
        return (cx + u * x, cy + u * y)

    nut_y = -0.5 + 0.1                 # the middle of the nuts: the cord rests on the top of the hole
    for x0 in (-0.8, 0.0):
        rect(c, *R(x0, nut_y - 0.85), *R(x0 + 0.8, nut_y + 0.85), fill="light", color="ink", width=0.6)
        for yy in (nut_y - 0.42, nut_y + 0.42):
            c.path([R(x0, yy), R(x0 + 0.8, yy)], color="ink", width=0.35)
        for yy in (nut_y - 0.5, nut_y + 0.5):
            c.path([R(x0, yy), R(x0 + 0.8, yy)], color="muted", width=0.35, dash="dashed")
    c.path([R(-0.8, 0), R(0.8, 0)], color="ink", width=1.6, dash="dashed")
    c.path([R(-0.8, -0.3), R(0.8, -0.3)], color="accent", width=0.4, dash="dashed")
    for f in (-1, 1):
        c.path([R(f * 0.8, 0), R(f * 2.2, 0)], color="ink", width=1.6)
        xs = np.linspace(0.8, 2.2, 30)
        c.path([R(f * x, -0.3 - 0.35 * np.sin(np.pi * (x - 0.8) / 2.8)) for x in xs], color="accent", width=0.4)
        x0, x1 = sorted((f * 0.8, f * 1.1))
        rect(c, *R(x0, -0.16), *R(x1, 0.16), fill="ink", color="ink", width=0.3)
        rect(c, *R(x0 - 0.05, 0.16), *R(x1 + 0.05, 0.55), fill="muted", color="ink", width=0.4)
    c.label(R(-2.0, 0.05), "cord", pos="above", math=False, gap=3)
    c.path([R(-1.0, 0.6), R(-1.55, 1.05)], color="muted", width=style.CONSTR)
    c.label(R(-1.55, 1.05), "cable tie", pos="left", math=False, gap=2)
    c.path([R(0.4, nut_y + 0.85), R(0.85, 1.05)], color="muted", width=style.CONSTR)
    c.label(R(0.85, 1.05), "nut", pos="right", math=False, gap=2)
    c.path([R(1.7, -0.62), R(1.9, -1.15)], color="muted", width=style.CONSTR)
    c.label(R(1.9, -1.15), "safety line", pos="below", math=False, gap=2)
    c.text((6.75, 2.95), "(c)", pos="right")
