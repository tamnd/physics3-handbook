"""F5, Chapter 7, fig:ham-phase. Phase space of the pendulum, and the area of a patch carried by three methods.

(a) The pendulum H = p^2/2 - cos q for q from -pi to pi and p from -2.6 to 2.6: the level curves H = -0.6, 0, 0.5
(closed, ink, thin), H = 1.6 and 2.3 (open, above and below), and the separatrix H = 1, p = 2 cos(q/2), thick. A disk
of radius 0.35 about (1.2, 0), 720 states on its edge, carried by RK4 with h = 0.01 (swing_rk4 and patch of _f5_07),
drawn as tinted regions at t = 0, 2, 10 and 19. The states turn clockwise. (b) The area of the patch, by the shoelace
formula, at t = 0, 1, ..., 10: the exact motion (ink line, 0.38484 throughout), the leapfrog with h = 0.1 (accent dots,
0.38484) and Euler's method with h = 0.1 (ink, dashed, 0.46995 at t = 3, 0.55027 at t = 6 and 0.64243 at t = 10).
"""

import math

from _f5_07 import area, disk, patch, swing_euler, swing_leapfrog, swing_rk4

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TIMES = list(range(1, 11))
EXACT = patch(swing_rk4, 0.01, TIMES + [19])
EXACT[0] = disk()
EULER = patch(swing_euler, 0.1, TIMES)
LEAP = patch(swing_leapfrog, 0.1, TIMES)
A_EXACT = [area(EXACT[t]) for t in [0] + TIMES]
A_EULER = [A_EXACT[0]] + [area(EULER[t]) for t in TIMES]
A_LEAP = [A_EXACT[0]] + [area(LEAP[t]) for t in TIMES]
assert f"{A_EXACT[0]:.5f}" == "0.38484" and f"{math.pi * 0.35 ** 2:.5f}" == "0.38485"
assert all(f"{x:.5f}" == "0.38484" for x in A_EXACT + A_LEAP) and f"{area(EXACT[19]):.5f}" == "0.38483"
assert [f"{A_EULER[t]:.5f}" for t in (3, 6, 10)] == ["0.46995", "0.55027", "0.64243"]
_Q19 = [q for q, _ in EXACT[19]]
assert f"{min(_Q19):.2f} {max(_Q19):.2f}" == "-1.42 0.75"

LEVELS = [-0.6, 0.0, 0.5]
OPEN = [1.6, 2.3]
SPOTS = {0: "right", 2: "below", 10: "left", 19: "above"}
PICK = {"right": lambda s: s[0], "left": lambda s: -s[0], "below": lambda s: -s[1], "above": lambda s: s[1]}


def closed(e, n=160):
    """The level curve H = e < 1 as one closed polygon, with q = qmax sin s so that the points crowd at the turns."""
    qmax = math.acos(-e)
    pts = []
    for k in range(n):
        s = 2 * math.pi * k / n
        q = qmax * math.sin(s)
        p = math.sqrt(max(0.0, 2 * (e + math.cos(q))))
        pts.append((q, p if math.cos(s) >= 0 else -p))
    return pts


ALT = ("Two panels. Left: the phase plane of the pendulum, angle q across from minus pi to pi and momentum p up from "
       "about -2.6 to 2.6. Three closed thin ovals sit inside each other about the origin. A thick curve shaped like "
       "an eye passes through q = minus pi and pi at p = 0 and reaches p = 2 and -2 at q = 0. Two thin wavy curves "
       "above it and two below run across the whole width. Four tinted patches are labelled with times. At 0 a round "
       "disk sits on the right on the axis near q = 1.2. At 2 a slightly tilted oval sits at the bottom near q = "
       "-0.3. At 10 a longer patch sits on the left. At 19 a long thin curved strip runs along the top from about q "
       "= -1.4 to 0.75. Right: the area against time t from 0 to 10, the area from 0.3 to 0.7. A flat black line at "
       "about 0.385 is labelled exact, with accent dots on it labelled leapfrog. A dashed black curve labelled Euler "
       "starts at the same value and rises steadily to about 0.64 at t = 10.")


@figure("f5-07-phase", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def phase_fig(a, b):
    g = ph.Frame(a, (-math.pi, math.pi), (-2.6, 2.6), box=(0, 0, 2.3, 1.9))
    g.axes("q", "p", "", "", xticks=[-math.pi, 0, math.pi], xticklabels=["-\\pi", "0", "\\pi"],
           yticks=[-2, 0, 2], grid=False, xat=-2.6, yat=-math.pi)
    for e in LEVELS:
        a.path(g.pts(*zip(*closed(e))), color="ink", width=style.CONSTR, closed=True)
    for e in OPEN:
        for sign in (1, -1):
            g.curve(lambda q, e=e, sign=sign: sign * math.sqrt(2 * (e + math.cos(q))), -math.pi, math.pi,
                    color="ink", width=style.CONSTR)
    for sign in (1, -1):
        g.curve(lambda q, sign=sign: sign * 2 * math.cos(q / 2), -math.pi, math.pi, color="ink", width=style.CURVE)
    for t, pos in SPOTS.items():
        pts = EXACT[t]
        a.region(g.pts([q for q, _ in pts], [p for _, p in pts]), edge="accent", width=style.CTRL)
        a.label(g(*max(pts, key=PICK[pos])), f"{t}" if t else "t = 0", pos=pos, color="accent", halo=True)
    a.caption = "the disk carried"
    h = ph.Frame(b, (0, 10), (0.3, 0.7), box=(0, 0, 2.2, 1.9))
    h.axes("t", "A", "", "", xticks=[0, 5, 10], yticks=[0.3, 0.4, 0.5, 0.6, 0.7], grid=False)
    ts = [0] + TIMES
    h.curve((ts, A_EXACT), color="ink", width=style.CURVE)
    for t, x in zip(ts, A_LEAP):
        h.point(t, x, r=1.6, color="accent")
    h.curve((ts, A_EULER), color="ink", width=style.VECTOR, dash="dashed")
    b.text(h(10, A_EULER[-1]), "Euler", pos="left")
    b.text(h(6, A_EXACT[6]), "exact", pos="above")
    b.text(h(6, A_EXACT[6]), "leapfrog", pos="below", color="accent")
    b.caption = "the area"
