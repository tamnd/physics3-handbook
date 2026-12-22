"""B1, Chapter 5, fig:bik-contact-line, Section 1 (balance by steering). Balance by steering in three frames, from
above (top) and from behind (bottom). (a) The bicycle leans 12 degrees to the left: the centre of mass, drawn from
above at h sin(phi) to the left of the frame, is to the left of the contact line. (b) The rider steers to the left
(the steer angle drawn at 15 degrees), the bicycle runs on a curve to the left (dashed), and the contacts move to
the left; the lean is 6 degrees. (c) The bicycle is upright. h = 1.1 m; the angles are chosen to be seen."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_05 import H, W, rear, rot, top

FRAMES = ((12.0, 0.0, 0.0, 0.0), (6.0, 15.0, 10.0, -0.12), (0.0, 0.0, 0.0, -0.12))   # phi, delta, psi, x
YT = 2.35

ALT = ("Three frames side by side, labelled a, b and c. In each, the top shows a bicycle from above, going up the "
       "page, and the bottom shows the bicycle and its rider from behind on a hatched ground. In a, the bicycle "
       "leans to the left; from above, the centre of mass is to the left of a dashed line through the two wheels. "
       "In b, the front wheel is turned to the left and a dashed curve ahead bends to the left; from behind, the "
       "bicycle leans less, and an arrow on the ground points to the left. In c, the bicycle is upright, with the "
       "centre of mass over the wheels.")


@figure("b1-05-contact-line", size=(4.5, 3.0), panels=3, alt=ALT)
def contact_line(a, b, c):
    for cv, (phi, delta, psi, x), cap in zip((a, b, c), FRAMES, ("leaning", "steering", "upright")):
        cv.caption = cap
        p = (x, YT)
        top(cv, p, psi, delta)
        cmx = x - H * math.sin(math.radians(phi))
        u = rot((0, 1), psi)
        ph.cm_mark(cv, (cmx + 0.35 * W * u[0], YT + 0.35 * W * u[1]), r=0.05)
        if delta == 0:
            cv.segment((x, YT - 0.45), (x, YT + W + 0.45), color="muted", width=0.6, dash="dashed")
        else:
            f = (x - W * math.sin(math.radians(psi)), YT + W * math.cos(math.radians(psi)))
            r = W / math.radians(delta) / 3
            ctr = (f[0] - r * math.cos(math.radians(psi + delta)), f[1] - r * math.sin(math.radians(psi + delta)))
            a0 = math.degrees(math.atan2(f[1] - ctr[1], f[0] - ctr[0]))
            cv.arc(ctr, r, a0, a0 + 35, color="muted", width=0.8, dash="dashed")
        ph.ground(cv, -0.7, 0.6, 0.0)
        pts = rear(cv, (x, 0), phi)
        cv.helper(pts["cm"], (pts["cm"][0], 0))
        cv.point((x, 0), r=2.0)
        if delta:
            cv.arrow((x + 0.05, -0.3), (x - 0.4, -0.3), color="ink")
        cv.view(-0.9, 0.75, -0.45, YT + W + 0.6)
