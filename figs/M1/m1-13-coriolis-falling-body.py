"""M1, Chapter 13, fig:coriolis-falling-body. A stone falls from a tower on the equator. (a) The frame of the ground:
the Coriolis force pushes the stone to the east, and it lands east of the foot of the plumb line. The deflection is
drawn far larger than the true 22.0 mm for a tower of 100 m. (b) The frame of the stars, seen from above the North
Pole: the Earth turns anticlockwise. The stone starts with the speed Omega (R + h) of the top of the tower, falls
under a pull of constant size toward the centre, and keeps its angular momentum, so it turns faster than the tower
and lands ahead of its foot. The model of (b) is not to scale: R = 1, h = 0.45, g = 1.2 and Omega = 0.55 in drawing
units, so that the turn of the Earth during the fall shows."""

import math

from phb.figlib import figure, style, tint

from _m1_13 import TOWER_H, add, ball, east_shift, ground, rot

ALT = ("Two panels. Left, the frame of the ground: a tower with west on the left and east on the right. A stone "
       "let go at the top falls along a dotted curve that bends to the east, away from a dashed plumb line, and "
       "lands east of its foot; an arrow on the stone marks the Coriolis force to the east. Right, the frame of the "
       "stars, seen from above the North Pole: the Earth is a circle that turns anticlockwise, and a tower stands "
       "on it. A grey copy shows the tower when the stone is let go, a black one the tower when it lands. The "
       "dotted path of the stone curves from the top of the first tower to the ground ahead of the foot of the "
       "second.")

# the model of panel (b), in drawing units
RB, HB, GB, WB = 1.0, 0.45, 1.2, 0.55
TH0 = math.radians(25)


def fall_stars(dt=1e-4):
    """The path of the stone in the frame of the stars: a list of (t, x, y), until it reaches the radius RB."""
    x, y = rot((RB + HB, 0.0), TH0)
    vx, vy = rot((0.0, WB * (RB + HB)), TH0)
    t, out = 0.0, [(0.0, x, y)]
    while math.hypot(x, y) > RB:
        r = math.hypot(x, y)
        ax, ay = -GB * x / r, -GB * y / r
        vx += ax * dt
        vy += ay * dt
        x += vx * dt
        y += vy * dt
        t += dt
        out.append((t, x, y))
    return out


@figure("m1-13-coriolis-falling-body", size=(5.3, 2.9), panels=2, share=False, alt=ALT)
def falling(a, b):
    assert abs(east_shift(0, TOWER_H) * 1e3 - 21.95) < 0.01   # printed as 22.0 mm
    # (a) the frame of the ground, the deflection drawn larger by a large factor
    ground(a, -1.4, 2.0, 0.0)
    a.path([(-0.55, 0), (-0.4, 4.0), (0.0, 4.0), (0.0, 0)], color="ink", closed=True, fill=tint("muted", 0.85))
    x0, top, d = 0.18, 4.0, 0.55
    a.helper((x0, top - 0.15), (x0, 0.02))

    def p(s):
        return (x0 + d * s ** 3, top * (1 - s * s))

    a.curve([p(i / 80) for i in range(81)], color="accent", width=style.CTRL, dash="dashed")
    for i in range(9):
        a.point(p(i / 8), color="accent", r=1.6)
    ball(a, p(0), 0.09)
    q = p(0.72)
    a.arrow(q, add(q, (0.6, 0.0)), color="accent", width=1.2, label="\\text{Coriolis}", pos="above right")
    a.arrow((x0, -0.3), (x0 + d, -0.3), color="ink", width=style.CTRL, both=True)
    a.label((x0 + d / 2, -0.3), "22.0\\ \\mathrm{mm}", pos="below")
    a.text((-1.0, 0.3), "west", color="mutedtext")
    a.text((1.6, 0.3), "east", color="mutedtext")
    a.label((-0.6, 2.4), "100\\ \\mathrm{m}", pos="left")
    a.caption = "frame of the ground"
    # (b) the frame of the stars
    path = fall_stars()
    tf = path[-1][0]
    land = math.atan2(path[-1][2], path[-1][1])
    foot = TH0 + WB * tf
    assert land > foot + math.radians(3), (math.degrees(land), math.degrees(foot))
    b.circle((0, 0), RB, color="ink", width=style.VECTOR, fill=tint("muted", 0.9))
    b.point((0, 0), r=1.6)
    b.label((0, 0), "\\text{North Pole}", pos="below", gap=3)
    b.arc((0, 0), 0.45, 200, 290, color="ink", width=style.CTRL, arrow="->")
    b.label(rot((0.45, 0), math.radians(245)), "\\boldsymbol{\\Omega}", pos="below left")
    for th, col, w in ((TH0, "muted", style.VECTOR), (foot, "ink", 1.6)):
        b.segment(rot((RB, 0), th), rot((RB + HB, 0), th), color=col, width=w)
    b.label(rot((RB + HB, 0), TH0), "\\text{start}", pos="right", color="mutedtext")
    b.label(rot((RB + HB, 0), foot), "\\text{tower at the landing}", pos="above", gap=3)
    b.curve([(x, y) for _, x, y in path], color="accent", width=style.CTRL, dash="dashed")
    n = len(path) - 1
    for i in range(9):
        _, x, y = path[round(n * i / 8)]
        b.point((x, y), color="accent", r=1.6)
    b.arc((0, 0), RB - 0.08, math.degrees(foot), math.degrees(land), color="accent", width=style.CTRL, arrow="->")
    b.label(rot((RB - 0.08, 0), (foot + land) / 2), "\\text{ahead}", pos="below", gap=3, color="accent")
    b.caption = "frame of the stars"
