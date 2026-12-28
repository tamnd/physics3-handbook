"""Q2, Chapter 7, fig:agm-ring. The real part of exp(i m phi) around a circle, for m = 3 and m = 2.5.
"""

import math

from phb.figlib import FULL, figure, style

ALT = ("Two dotted circles with a red wave around each. a: three hills lie outside the circle and three valleys inside, and the "
       "wave closes. b: two and a half waves. At the right end of the circle the wave begins outside, and after one turn it "
       "comes back inside. A gap stays between the two ends, which are marked with dots.")
assert math.cos(3 * 2 * math.pi) > 0.999 and math.cos(2.5 * 2 * math.pi) < -0.999


@figure("q2-07-ring", size=(FULL, 2.2), panels=2, share=True, alt=ALT)
def ring(*canvases):
    for c, m, n in zip(canvases, (3, 2.5), ("$m = 3$ closes", "$m = 2.5$ does not")):
        c.circle((0, 0), 1.5, color="muted", width=style.CTRL, dash="dotted")
        pts = []
        for i in range(241):
            t = 2 * math.pi * i / 240
            r = 1.5 + 0.42 * math.cos(m * t)
            pts.append((r * math.cos(t), r * math.sin(t)))
        c.path(pts, color="accent", width=style.CURVE)
        if math.dist(pts[0], pts[-1]) > 0.01:
            c.point(pts[0], color="ink", r=2.2)
            c.point(pts[-1], color="ink", r=2.2)
        c.view(-2.1, 2.1, -2.0, 2.0)
        c.caption = n
