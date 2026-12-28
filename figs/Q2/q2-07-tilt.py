"""Q2, Chapter 7, fig:agm-tilt. The angle between the arrow and the axis on the top rung.
"""

import math

from phb.figlib import FULL, figure, style

ANGLE = {l: math.degrees(math.acos(math.sqrt(l / (l + 1)))) for l in (1, 2, 10)}
assert [f"{ANGLE[l]:.1f}" for l in (1, 2, 10)] == ["45.0", "35.3", "17.5"]
ALT = ("Three pictures with an upright axis z and a red arrow of the same length that starts at the foot of the axis. The angle "
       "between them is 45 degrees for l equal to 1, 35.3 degrees for 2 and 17.5 degrees for 10. A dashed ellipse around the "
       "axis goes through the tip of each arrow and gets smaller from left to right.")


@figure("q2-07-tilt", size=(FULL, 2.3), panels=3, share=True, alt=ALT)
def tilt(*canvases):
    for c, (l, w) in zip(canvases, ANGLE.items()):
        t, r = math.radians(w), 2.6
        x, y = r * math.sin(t), r * math.cos(t)
        c.arrow((0, 0), (0, 3.1), color="ink", width=style.AXIS)
        c.label((0, 3.1), "z", pos="right", size="footnotesize")
        c.path([(x * math.cos(a * math.pi / 40), y + 0.22 * x * math.sin(a * math.pi / 40)) for a in range(80)], color="muted",
               width=style.CTRL, dash="dashed", closed=True)
        c.arrow((0, 0), (x, y), color="accent", width=style.CURVE)
        c.arc((0, 0), 0.95, 90 - w, 90, color="ink", width=style.CTRL)
        m = math.radians(90 - w / 2)
        c.label((0, 0.95), rf"{w:.1f}^\circ" if l > 1 else r"45^\circ", pos="left", size="footnotesize", gap=4)
        assert math.sin(m) > 0
        c.view(-2.1, 2.1, -0.15, 3.45)
        c.caption = f"$l = {l}$"
