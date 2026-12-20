"""M2, Chapter 4, fig:cpl-lab-setup (sec:cpl-coupled-pendulums). The set-up of the lab, to scale, for the run with
d = 0.50 m. (a) From the front: two chairs back to back with the top bars of their backs 1.00 m high and D = 1.20 m
apart, and a cord of S = 1.22 m between the ties. The knots of the threads are d = 0.50 m apart, at equal distances
from the middle, and each hangs h = 8.43 cm below the line between the ties, as the inextensible cord gives:
h = sqrt(((S - d)/2)^2 - ((D - d)/2)^2). The middle of each bottle of 0.5 L (20 cm high, 6.5 cm wide) hangs
L = 0.50 m below its knot. (b) From above, at half the scale of (a): the chairs, the cord, the two bottles with
their swings across the cord, and the phone 1.5 m from the middle of the cord at 45 degrees to it."""

import math

import numpy as np

from _m2_04 import bottle
from _m2_04_lab import D, L, S, sag
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two drawings. Part a, from the front: two chairs stand back to back, with books on their seats, and a cord "
       "is tied between the tops of their backs, D apart. Two knots on the cord, d apart, hang a distance h below "
       "the line between the ties, and the part of the cord between the knots is level. A bottle hangs on a thread "
       "from each knot, with its middle L below the knot. Part b, from above: the two chairs, the cord between "
       "them, and the two bottles on it, each with a double arrow across the cord for its swing. A phone stands in "
       "front and to the left, and two dashed lines from it to the bottles show that it looks at the cord at 45 "
       "degrees.")

d = 0.50
H = sag(d)
TOP, SEAT, DEPTH = 1.00, 0.46, 0.42      # chair: top bar, seat height, seat depth (m)


def books(c, x0, x1, y, h):
    for k, (a, b) in enumerate(((0.0, 1.0), (0.06, 0.92), (0.02, 0.96))):
        c.polygon([(x0 + a * (x1 - x0), y + k * h / 3), (x0 + b * (x1 - x0), y + k * h / 3),
                   (x0 + b * (x1 - x0), y + (k + 1) * h / 3), (x0 + a * (x1 - x0), y + (k + 1) * h / 3)],
                  fill="muted", color="ink", width=0.4)


@figure("m2-04-lab-setup", size=(FULL, 2.9), alt=ALT)
def lab_setup(c):
    c.view(0, 10.6, 0, 5.8)
    s, ox, oy = 3.0, 1.75, 0.55        # (a): units of the drawing per metre, and the foot of the left back

    def P(x, y):
        return (ox + s * x, oy + s * y)

    c.path([P(-0.55, 0), P(D + 0.55, 0)], color="ink", width=0.6)
    for x0, f in ((0.0, -1), (D, 1)):
        c.path([P(x0, 0), P(x0, TOP)], color="ink", width=0.9)
        c.path([P(x0 + f * DEPTH, 0), P(x0 + f * DEPTH, SEAT)], color="ink", width=0.9)
        c.path([P(x0, SEAT), P(x0 + f * DEPTH, SEAT)], color="ink", width=1.4)
        a, b = sorted((x0 + f * 0.05, x0 + f * 0.37))
        books(c, P(a, 0)[0], P(b, 0)[0], P(0, SEAT + 0.01)[1], 0.09 * s)
    k1, k2 = (D - d) / 2, (D + d) / 2
    c.path([P(0, TOP), P(k1, TOP - H), P(k2, TOP - H), P(D, TOP)], color="ink", width=0.7)
    c.path([P(0, TOP), P(D, TOP)], color="muted", width=0.35, dash="dotted")
    for i, x in enumerate((k1, k2)):
        mid = TOP - H - L
        top = mid + 0.12
        c.path([P(x, TOP - H), P(x, top)], color="ink", width=0.5)
        bottle(c, P(x, top), h=0.20 * s, w=0.065 * s)
        c.point(P(x, TOP - H), r=1.6)
        c.label(P(x + 0.06, mid - 0.02), str(i + 1), pos="right", math=False)
    ph.dimension(c, P(0, TOP + 0.13), P(D, TOP + 0.13), "D")
    ph.dimension(c, P(k1, TOP - H - 0.07), P(k2, TOP - H - 0.07), "d", offset=0.0)
    ph.dimension(c, P(D / 2 + 0.12, TOP), P(D / 2 + 0.12, TOP - H), "h")
    ph.dimension(c, P(k2 + 0.06, TOP - H), P(k2 + 0.06, TOP - H - L), "L")
    c.text(P(-0.55, 1.33), "(a)", pos="right")

    # (b) from above, half the scale of (a)
    t, bx, by = 1.5, 7.55, 3.85        # units per metre, and the place of the left tie

    def Q(x, y):
        return (bx + t * x, by + t * y)

    for x0, f in ((0.0, -1), (D, 1)):
        a, b = sorted((x0, x0 + f * DEPTH))
        c.polygon([Q(a, -0.2), Q(b, -0.2), Q(b, 0.2), Q(a, 0.2)], fill="light", color="ink", width=0.6)
        c.path([Q(x0, -0.2), Q(x0, 0.2)], color="ink", width=1.4)
    c.path([Q(0, 0), Q(D, 0)], color="ink", width=0.7)
    for x in (k1, k2):
        c.circle(Q(x, 0), 0.0325 * t * 1.6, fill="muted", color="ink", width=0.5)
        c.arrow(Q(x, -0.22), Q(x, 0.22), both=True, color="accent", width=0.7)
    m = np.array([D / 2, 0.0])
    ph_pos = m + 1.5 * np.array([-math.cos(math.pi / 4), -math.sin(math.pi / 4)])
    ux, uy = math.cos(math.pi / 4), math.sin(math.pi / 4)
    w, h = 0.08, 0.16
    corners = [ph_pos + a * np.array([ux, uy]) * w + b * np.array([-uy, ux]) * h
               for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    c.polygon([Q(*p) for p in corners], fill="ink", color="ink", width=0.5)
    for x in (k1, k2):
        c.path([Q(*(ph_pos + 0.1 * np.array([ux, uy]))), Q(x, 0)], color="muted", width=0.4, dash="dashed")
    c.label(Q(*ph_pos), "phone", pos="below right", math=False, gap=6)
    c.path([Q(*ph_pos), Q(*m)], color="muted", width=0.4, dash="dotted")
    a0 = math.radians(180)
    arc = [Q(*(m + 0.32 * np.array([math.cos(a), math.sin(a)]))) for a in np.linspace(a0, a0 + math.pi / 4, 20)]
    c.path(arc, color="ink", width=0.5)
    c.label(Q(*(m + 0.32 * np.array([math.cos(a0 + math.pi / 8), math.sin(a0 + math.pi / 8)]))), r"45^\circ",
            pos="below left", size="footnotesize")
    c.text((bx - 1.0, P(0, 1.33)[1]), "(b)", pos="right")
