"""B1, Chapter 11, fig:wth-typhoon, Section 5 (fronts and storms). A typhoon in cross-section, drawn: air spirals in
along the sea surface, rises in the tall cloud of the eyewall and flows out at the top, near the tropopause; in the
clear eye at the centre the air sinks; rain bands lie outside the eyewall. Not to scale."""

import math

from phb.figlib import figure

ALT = ("A drawing, not to scale, of a typhoon seen from the side, over a wavy sea. At the centre a narrow clear gap, "
       "labelled eye, with a dashed arrow pointing down. On each side of it a tall cloud wall, labelled eyewall, "
       "with an arrow rising inside it. Lower clouds farther out on both sides are labelled rain bands. A flat "
       "layer of cloud spreads out at the top on both sides, with arrows pointing outward, labelled outflow. "
       "Arrows along the sea surface point in toward the centre, labelled air spirals in. A dashed line at the top"
       " is labelled tropopause.")


def tower(c, x0, x1, base, bumps):
    top = []
    for k in range(81):
        x = x0 + (x1 - x0) * k / 80
        y = base
        for cx, cy, r in bumps:
            if abs(x - cx) < r:
                y = max(y, cy + math.sqrt(r * r - (x - cx) ** 2))
        top.append((x, y))
    c.region([(x0, base), (x1, base)] + top[::-1], color="muted", k=0.85, edge="ink", width=0.6)


@figure("b1-11-typhoon", size=(5.3, 2.8), alt=ALT)
def typhoon(c):
    c.curve([(-6.0 + k * 0.1, 0.06 * math.sin(k * 0.9)) for k in range(121)], color="accent", width=0.9)
    c.segment((-6.0, 4.05), (6.0, 4.05), color="ink", width=0.5, dash="dashed")
    c.text((-6.0, 4.1), "tropopause", pos="above right")
    for s in (-1, 1):
        c.region([(s * 0.8, 0.3), (s * 1.8, 0.3), (s * 2.0, 3.0), (s * 5.4, 3.05), (s * 5.6, 3.25), (s * 0.95, 3.3)],
                 color="muted", k=0.85, edge="ink", width=0.6)
        for x0 in (2.6, 3.9):
            tower(c, s * x0 - 0.5, s * x0 + 0.5, 0.35, [(s * x0, 0.8 + 0.25 * (x0 < 3), 0.45)])
        c.arrow((s * 5.6, 0.2), (s * 2.0, 0.2), color="ink", width=1.0)
        c.arrow((s * 1.3, 0.6), (s * 1.35, 2.6), color="accent", width=1.2)
        c.arrow((s * 2.6, 3.4), (s * 4.6, 3.4), color="ink", width=1.0)
    c.arrow((0.0, 3.0), (0.0, 1.2), color="ink", width=0.9, dash="dashed")
    c.text((0.0, 0.75), "eye", pos="center", halo=True)
    c.text((-2.15, 2.2), "eyewall", pos="left", halo=True)
    c.text((3.25, 1.55), "rain bands", pos="above", halo=True)
    c.text((3.6, 3.45), "outflow", pos="above")
    c.text((-3.8, -0.1), "air spirals in", pos="below")
    c.view(-6.2, 6.2, -0.2, 4.6)
