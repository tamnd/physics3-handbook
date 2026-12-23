"""E3, Chapter 1, fig:lit-lab-setup. The set-up of the torch lab (lab:lit-torch-inverse-square). Not to scale.

(a) From the side: the torch phone stands on a stack of books at the zero of a tape measure, its LED at the height of
the light sensor of a second phone, which stands on books at the distance r and faces it. The effective source point
lies r0 behind the glass of the torch. (b) From above: the sensor phone turns about its sensor by theta = 40 degrees on
a protractor printed on paper, with marks every 15 degrees; theta is the angle between the normal of the screen and the
line to the torch.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) A side view. On a table, at the left, a phone stands on a stack of books with its torch facing right; at "
       "the right, a second phone stands on another stack and faces it, its light sensor at the same height. A tape "
       "measure runs along the table. The distance r runs from the glass of the torch to the sensor, and a short "
       "distance r zero runs from a point inside the torch to its glass. (b) A view from above. The torch is at the "
       "left. The sensor phone at the right is turned by the angle theta about its sensor, over a half circle of a "
       "protractor with marks every 15 degrees.")


def books(c, x0, x1, y0, n=3, h=0.22):
    for k in range(n):
        d = 0.06 * (-1) ** k
        c.polygon([(x0 + d, y0 + k * h), (x1 + d, y0 + k * h), (x1 + d, y0 + (k + 1) * h), (x0 + d, y0 + (k + 1) * h)],
                  fill="light", color="ink", width=style.CTRL)
    return y0 + n * h


@figure("e3-01-lab-setup", size=(FULL - 0.1, 2.0), panels=2, ratios=(1.5, 1.0), share=False, alt=ALT)
def lab_setup(a, b):
    a.view(-0.6, 6.2, -0.7, 2.9)
    ph.ground(a, -0.5, 6.1, 0.0)
    top = books(a, -0.3, 0.5, 0.0)
    a.rounded_rect(0.0, top, 0.14, top + 1.1, 0.04, color="ink", width=style.VECTOR, fill="white")
    led = top + 0.75
    a.point((0.14, led), None, r=2.0, color="accent")
    a.point((0.08, led), None, r=1.2, color="ink", hollow=True)
    xr = 4.8
    top2 = books(a, xr - 0.1, xr + 0.7, 0.0)
    a.rounded_rect(xr, top2, xr + 0.14, top2 + 1.1, 0.04, color="ink", width=style.VECTOR, fill="white")
    a.region([(0.14, led), (xr, led + 0.45), (xr, led - 0.45)], color="accent", k=0.85)
    a.point((xr, led), None, r=1.8, color="ink")
    a.polygon([(-0.2, 0.0), (5.9, 0.0), (5.9, 0.08), (-0.2, 0.08)], fill="white", color="muted", width=style.CTRL)
    for k in range(13):
        a.segment((0.14 + 0.4 * k, 0.0), (0.14 + 0.4 * k, 0.08), color="muted", width=style.CTRL)
    a.segment((0.14, led + 1.05), (xr, led + 1.05), color="ink", width=style.CONSTR)
    a.label(((0.14 + xr) / 2, led + 1.05), "r", pos="above")
    for x in (0.14, xr):
        a.segment((x, led + 0.95), (x, led + 1.15), color="ink", width=style.CONSTR)
    a.label((0.11, led), "r_0", pos="below left")
    a.text((0.07, top + 1.1), "torch", pos="above")
    a.text((xr + 0.07, top2 + 1.1), "sensor", pos="above")
    a.text((3.0, 0.0), "tape measure", pos="below")
    a.caption = "from the side"

    b.view(-0.5, 4.3, -1.7, 1.9)
    b.rounded_rect(-0.3, -0.45, 0.0, 0.45, 0.06, color="ink", width=style.VECTOR, fill="white")
    b.point((0.0, 0.0), None, r=2.0, color="accent")
    o = (3.0, 0.0)
    b.arc(o, 1.2, 90, 270, color="muted", width=style.CTRL)
    b.segment((o[0], -1.2), (o[0], 1.2), color="muted", width=style.CTRL)
    for k in range(13):
        t = math.radians(90 + 15 * k)
        b.segment((o[0] + 1.1 * math.cos(t), 1.1 * math.sin(t)), (o[0] + 1.2 * math.cos(t), 1.2 * math.sin(t)),
                  color="muted", width=style.CTRL)
    th = math.radians(40.0)
    n = (-math.cos(th), -math.sin(th))                    # the normal of the screen, toward the light side
    t = (-n[1], n[0])
    corners = [(o[0] + s * 0.75 * t[0] + d * n[0], o[1] + s * 0.75 * t[1] + d * n[1]) for s, d in
               ((-1, 0.0), (1, 0.0), (1, -0.16), (-1, -0.16))]
    b.polygon(corners, fill="white", color="ink", width=style.VECTOR)
    b.segment((0.0, 0.0), o, color="accent", width=style.CONSTR)
    b.segment(o, (o[0] + 1.0 * n[0], o[1] + 1.0 * n[1]), color="ink", width=style.CONSTR, dash="dashed")
    b.point(o, None, r=1.8, color="ink")
    b.angle(o, (o[0] - 1.0, 0.0), (o[0] + n[0], o[1] + n[1]), r"\theta", r=20.0)
    b.text((-0.15, -0.45), "torch", pos="below")
    b.text((o[0], -1.2), "protractor", pos="below")
    b.caption = "from above"
