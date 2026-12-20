"""M1, Chapter 9, fig:exr-turntable-wheel (exr:turntable-wheel). A person on a stool that turns freely holds a
spinning wheel over the head with its axle vertical: L of the wheel up and the stool at rest (a); after the wheel is
turned upside down, L of the wheel points down and the person turns at Omega = 2 I_w omega / I = 1.6 rad/s (b)."""

import math

from phb.figlib import FULL, figure, style, tint

IW, W, I = 0.12, 20.0, 3.0
assert round(2 * IW * W / I, 2) == 1.6

ALT = ("Two panels, each with a person seen from the front on a stool with one central column. The person holds a "
       "bicycle wheel over the head, level, by its vertical axle. Left: a curved arrow on the wheel shows its spin, "
       "and an arrow L points up from the wheel; the stool is at rest. Right: the wheel is upside down, its arrow L "
       "points down, and a curved arrow Omega round the column shows that the person and the stool now turn.")


def ellipse(cx, cy, rx, ry, a0=0.0, a1=360.0, n=60):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def person(c, up):
    ink = "ink"
    c.segment((-0.40, 0.0), (0.40, 0.0), color=ink, width=2.0)
    c.segment((0.0, 0.0), (0.0, 0.50), color=ink, width=3.0)
    c.rounded_rect(-0.28, 0.50, 0.28, 0.60, 0.03, color=ink, width=style.VECTOR, fill=tint("muted", 0.6))
    for s in (-1, 1):
        c.segment((s * 0.12, 0.60), (s * 0.13, 0.28), color=ink, width=2.6)
    c.rounded_rect(-0.15, 0.60, 0.15, 1.17, 0.07, color=ink, width=style.VECTOR, fill=tint("muted", 0.8))
    c.circle((0.0, 1.31), 0.11, color=ink, width=style.VECTOR, fill="white")
    hub = (0.0, 1.95)
    for s in (-1, 1):
        c.path([(s * 0.15, 1.12), (s * 0.30, 1.45), (s * 0.04, 1.78)], color=ink, width=2.6)
    c.segment((0.0, 1.76), (0.0, 2.14), color=ink, width=3.0)
    c.path(ellipse(hub[0], hub[1], 0.55, 0.13), color=ink, width=2.2, closed=True, fill=tint("muted", 0.85))
    # seen from above the wheel turns counterclockwise in (a); upside down it turns clockwise
    a0, a1 = (200, 340) if up else (340, 200)
    c.path(ellipse(hub[0], hub[1], 0.72, 0.22, a0, a1), color="accent", width=style.VECTOR, arrow="->")
    y1 = hub[1] + 0.75 if up else hub[1] - 0.75
    c.arrow((1.05, hub[1]), (1.05, y1), color="accent", width=style.CURVE, label=r"\mathbf{L}_\mathrm{w}",
            pos="right")
    c.helper((0.62, hub[1]), (1.05, hub[1]))
    c.label((0.75, hub[1] - 0.05), r"\omega", pos="right", color="accent")
    c.view(-0.8, 1.55, -0.05, 2.8)          # the same frame in both panels


@figure("m1-09-exr-turntable-wheel", size=(4.15, 2.8), panels=2, share=False, alt=ALT)
def turntable(a, b):
    person(a, True)
    a.text((0.45, 0.25), "at rest", pos="right")
    a.caption = "before"
    person(b, False)
    b.path(ellipse(0.0, 0.30, 0.35, 0.10, 200, 520), color="ink", width=style.VECTOR, arrow="->")
    b.label((0.38, 0.30), r"\Omega", pos="right")
    b.caption = "after the wheel is turned over"
