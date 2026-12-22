"""Q1, Chapter 1, fig:cri-larmor. The power per unit solid angle of an accelerated charge against the angle theta from
the acceleration: proportional to sin^2 theta. The program checks that it is zero along a and largest at right
angles to it, and that the total, the integral over the sphere, is 8 pi / 3 times the peak value.
"""

import math

from phb.figlib import figure, style

N = 360
SH = [math.sin(2 * math.pi * k / N) ** 2 for k in range(N + 1)]
assert SH[0] == 0 and abs(SH[N // 4] - 1) < 1e-12
TOTAL = sum(2 * math.pi * math.sin(t) ** 3 for t in (math.pi * (k + 0.5) / 20000 for k in range(20000))) * math.pi / 20000
assert abs(TOTAL - 8 * math.pi / 3) < 1e-6

ALT = ("A polar plot about a charge at the centre. An arrow up marks the acceleration a. The curve of the power "
       "against the angle is two round lobes to the left and to the right, the shape of sine squared theta, with"
       " zero power along the arrow and the most power at right angles to it.")


@figure("q1-01-larmor", size=(3.1, 2.2), alt=ALT)
def larmor(c):
    pts = []
    for k in range(N + 1):
        th = 2 * math.pi * k / N
        r = math.sin(th) ** 2
        pts.append((r * math.sin(th), r * math.cos(th)))
    c.region(pts, color="accent", k=0.85, edge="accent", width=style.CURVE)
    c.segment((0, -1.0), (0, 1.0), color="muted", width=style.CTRL, dash="dashed")
    c.arrow((0, 0), (0, 0.85), color="ink", width=style.VECTOR, label=r"\boldsymbol{a}", pos="right")
    c.circle((0, 0), 0.05, color="ink", fill="ink", width=style.CTRL)
    th = math.radians(55)
    r = math.sin(th) ** 2
    c.segment((0, 0), (1.05 * math.sin(th), 1.05 * math.cos(th)), color="ink", width=style.CTRL)
    c.arc((0, 0), 0.3, 90 - 55, 90, color="ink", width=style.CTRL)
    c.label((0.32 * math.sin(th / 2), 0.32 * math.cos(th / 2)), r"\theta", pos="above right", size="footnotesize")
    c.point((r * math.sin(th), r * math.cos(th)), color="ink", r=1.8)
