"""M1, Chapter 9, fig:exr-dumbbell-bearings (exr:dumbbell-bearings). Two balls of 0.50 kg at the ends of a light rod
of length 2a = 0.40 m, fixed at its middle to a shaft at alpha = 30 degrees; the shaft turns at 20 rad/s in two
bearings at b = 0.25 m from the middle. The bearings give the torque omega L_perp = 6.9 N m."""

import math

from phb.figlib import WIDE, figure, style, tint

M, A, B, W, ALPHA = 0.50, 0.20, 0.25, 20.0, 30.0
TAU = 2 * M * A * A * W * W * math.sin(math.radians(ALPHA)) * math.cos(math.radians(ALPHA))
assert round(TAU, 1) == 6.9 and round(TAU / (2 * B)) == 14

S = 8.0      # drawing units per metre

ALT = ("A horizontal shaft goes through two bearings, drawn as blocks on the ground, at the distance b on each side "
       "of the middle. A light rod is fixed to the shaft at its middle, at the angle alpha to the shaft, with a ball "
       "m at each end, one up and to the right, one down and to the left. A curved arrow omega round the left end of "
       "the shaft shows its turn.")


def ellipse(cx, cy, rx, ry, a0=0.0, a1=360.0, n=60):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


@figure("m1-09-exr-dumbbell-bearings", size=(3.65, 1.9), alt=ALT)
def dumbbell(c):
    b = B * S
    a = A * S
    al = math.radians(ALPHA)
    c.segment((-3.1, 0.0), (3.1, 0.0), color="ink", width=3.0)
    for x in (-b, b):
        c.rounded_rect(x - 0.18, -0.25, x + 0.18, 0.25, 0.04, color="ink", width=style.VECTOR,
                       fill=tint("muted", 0.6))
        c.segment((x, -0.25), (x, -1.05), color="ink", width=style.VECTOR)
        c.segment((x - 0.3, -1.05), (x + 0.3, -1.05), color="ink", width=style.AXIS)
    end = (a * math.cos(al), a * math.sin(al))
    c.segment((-end[0], -end[1]), end, color="ink", width=2.0)
    for s in (1, -1):
        c.circle((s * end[0], s * end[1]), 0.16, color="ink", width=style.VECTOR, fill=tint("accent", 0.5))
    c.label((end[0] + 0.2, end[1]), "m", pos="right")
    c.label((-end[0] - 0.2, -end[1]), "m", pos="left")
    c.angle((0.0, 0.0), (1.0, 0.0), end, label=r"\alpha", r=26.0)
    c.label((end[0] / 2, end[1] / 2), "a", pos="above left")
    c.point((0.0, 0.0), r=2.0)
    c.brace((b, -1.25), (0.0, -1.25), label="b")
    c.brace((0.0, -1.25), (-b, -1.25), label="b")
    c.path(ellipse(-2.75, 0.0, 0.12, 0.38, 110, 400), color="accent", width=style.VECTOR, arrow="->")
    c.label((-2.75, 0.4), r"\omega", pos="above", color="accent")
