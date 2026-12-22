"""S14, Chapter 6, fig:fst-voyager-coast. Voyager 1 far from the Sun, not to scale: the Sun, a long dashed line with a
break (the distance, about 166 au in 2025, is far too large to draw), the probe, its velocity away from the Sun (open
arrow) and the small pull of the Sun on it, back toward the Sun.
"""

from _s14_02a import open_arrow

from phb.figlib import figure
from phb.figlib import physics as ph

SUN, R = (0.0, 0.0), 0.28
PROBE = (3.0, 0.0)

ALT = ("A drawing not to scale. On the left, a circle marked Sun. A long dashed line with a break in it runs to the "
       "right, to a small space probe. From the probe an open arrow marked velocity points to the right, away from "
       "the Sun. A short arrow marked pull of the Sun points from the probe to the left, toward the Sun.")


@figure("s14-06-voyager-coast", size=(4.6, 1.1), alt=ALT)
def voyager_coast(c):
    c.circle(SUN, R, color="ink", fill="muted!35")
    c.text((0.0, -R), "Sun", pos="below", gap=3)
    x0, x1, xb = R + 0.08, PROBE[0] - 0.5, 1.4
    c.path([(x0, 0.0), (xb - 0.07, 0.0)], color="muted", width=0.5, dash="dashed")
    c.path([(xb + 0.07, 0.0), (x1, 0.0)], color="muted", width=0.5, dash="dashed")
    for dx in (-0.07, 0.07):
        c.path([(xb + dx - 0.05, -0.1), (xb + dx + 0.05, 0.1)], color="muted", width=0.5)
    # the probe: a body and a dish facing the Sun
    px, py = PROBE
    c.polygon([(px - 0.05, py - 0.06), (px + 0.09, py - 0.06), (px + 0.09, py + 0.06), (px - 0.05, py + 0.06)],
              fill="muted!35")
    c.path([(px - 0.05, py - 0.16), (px - 0.12, py), (px - 0.05, py + 0.16)], color="ink", closed=True,
           fill="white")
    open_arrow(c, (px + 0.2, py + 0.28), (px + 1.2, py + 0.28), color="ink", w=0.035, head=0.13)
    c.text((px + 0.7, py + 0.35), "velocity", pos="above", gap=3)
    tip = ph.force(c, (px, py), (-0.4, 0.0), kind="weight")
    c.text(tip, "pull of the Sun", pos="below left", gap=4, color="series1")
