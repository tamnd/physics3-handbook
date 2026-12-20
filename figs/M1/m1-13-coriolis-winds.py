"""M1, Chapter 13, fig:coriolis-winds. Air flows toward a low in the northern half of the Earth, seen from above. The
lines of constant pressure are circles round the low. (a) With no rotation the air would flow straight in, along the
push of the pressure. (b) A model of a parcel of air, in drawing units: a push of constant size P = 1 toward the
centre, the Coriolis acceleration f = 2 Omega sin(lambda) = 3 to the right of the velocity, and a friction k = 1.5
times the velocity. Each parcel starts at rest on the outer circle; it turns to the right, goes round the low
anticlockwise and slowly spirals in. At one point the push of the pressure (in) and the Coriolis force (at right
angles to the velocity, mostly out) are drawn."""

import math

from phb.figlib import figure, style, tint

from _m1_13 import add, rot

ALT = ("Two views from above of a low, marked L, with three circles of constant pressure round it. Left, with no "
       "rotation: grey arrows point straight in from the outer circle toward the low. Right, in the northern half "
       "of the Earth: four streams of air start on the outer circle, turn to the right and go round the low "
       "anticlockwise, slowly spiralling in. At one point on a stream, a grey arrow shows the push of the "
       "pressure, in toward the low, and an arrow of the Coriolis force points out, to the right of the motion.")

P, F, K = 1.0, 3.0, 1.5
R0 = 2.0
N_STREAM = 4


def parcel(th0, dt=0.002, t1=12.0):
    """The path of a parcel that starts at rest at the radius R0 and the angle th0; stops at the radius 0.8."""
    x, y = rot((R0, 0.0), th0)
    vx = vy = 0.0
    out = [(x, y)]
    t = 0.0
    while t < t1 and math.hypot(x, y) > 0.8:
        r = math.hypot(x, y)
        ax = -P * x / r + F * vy - K * vx          # the Coriolis term -f z x v: (f vy, -f vx), to the right
        ay = -P * y / r - F * vx - K * vy
        vx += ax * dt
        vy += ay * dt
        x += vx * dt
        y += vy * dt
        t += dt
        out.append((x, y))
    return out


def isobars(c):
    for r in (0.7, 1.35, R0):
        c.circle((0, 0), r, color="muted", width=style.CTRL, fill=None)
    c.label((0, 0), "\\mathrm{L}", pos="center")


@figure("m1-13-coriolis-winds", size=(5.3, 2.6), panels=2, alt=ALT)
def winds(a, b):
    isobars(a)
    for k in range(8):
        th = 2 * math.pi * k / 8 + math.pi / 8
        a.arrow(rot((R0 + 0.15, 0), th), rot((0.85, 0), th), color="muted", width=1.2)
    a.caption = "no rotation"
    isobars(b)
    paths = [parcel(2 * math.pi * k / N_STREAM + math.pi / 4) for k in range(N_STREAM)]
    for pts in paths:
        ang = [math.atan2(y, x) for x, y in pts]
        turn = sum(((ang[i + 1] - ang[i] + math.pi) % (2 * math.pi)) - math.pi for i in range(len(ang) - 1))
        assert turn > math.radians(100), math.degrees(turn)      # anticlockwise round the low
        rs = [math.hypot(*p) for p in pts]
        assert all(b <= a + 1e-9 for a, b in zip(rs, rs[1:]))     # always in, no loops
        b.curve(pts, color="accent", width=style.VECTOR)
        i = len(pts) * 2 // 3
        b.arrow(pts[i - 3], pts[i], color="accent", width=style.VECTOR)
    pts = paths[0]
    i = next(j for j, p in enumerate(pts) if math.hypot(*p) < 1.7)
    q = pts[i]
    r = math.hypot(*q)
    u = (q[0] / r, q[1] / r)
    vx, vy = pts[i + 1][0] - q[0], pts[i + 1][1] - q[1]
    s = math.hypot(vx, vy)
    n = (vy / s, -vx / s)                                        # to the right of the velocity
    assert n[0] * u[0] + n[1] * u[1] > 0.8                       # mostly out, away from the low
    b.arrow(q, add(q, u, -0.45), color="muted", width=1.2, label="\\text{pressure}", pos="right")
    b.arrow(q, add(q, n, 0.5), color="accent", width=1.2, label="\\text{Coriolis}", pos="right")
    b.point(q, r=1.8)
    b.caption = "northern half of the Earth"
