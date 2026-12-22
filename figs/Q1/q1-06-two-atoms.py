"""Q1, Chapter 6, fig:rth-two-atoms. The same beam on Thomson's atom and on Rutherford's atom, a scheme not to scale.
Left: nine lines cross a uniform sphere and are turned by eq:rth-thomson-deflection with theta_max drawn as 4
degrees, hundreds of times larger than for gold. Right: the same lines pass a point nucleus 0.02 below the middle
line, on the hyperbolas of eq:rth-orbit with a distance of closest approach of 0.12 (the radius of the dashed circle
is 1.8); the middle line turns back through 143 degrees and its two neighbours are turned through about 17 degrees.
The moving figure thomson-vs-rutherford switches between the two atoms."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_06 import orbit  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402

ALT = ("Two panels side by side, each with nine horizontal lines of alpha particles coming in from the left at even "
       "heights. In the left panel, labelled Thomson, a large shaded circle fills the middle, and all nine lines "
       "cross it and leave on the right almost straight. In the right panel, labelled Rutherford, a small dot sits in "
       "the middle of a dashed circle of the same size. The line that heads at the dot turns back towards the left. "
       "The two lines next to it are bent away from the dot by about 17 degrees, and the outer lines pass almost "
       "straight.")

RS, HALF = 1.8, 2.1                         # the radius of the atom and the half width of a panel
YS = [-1.6 + 0.4 * i for i in range(9)]     # the heights of the lines
D, DY = 0.12, -0.02                         # the distance of closest approach and the height of the nucleus
TS = math.radians(4.0)                      # the drawn theta_max of the left panel
XE = 1.45                                   # where the forward lines of the right panel end


def turn(b: float) -> float:
    return 2 * math.degrees(math.atan(D / (2 * abs(b))))


assert f"{turn(0 - DY):.0f}" == "143" and [f"{turn(y - DY):.0f}" for y in (-0.4, 0.4)] == ["18", "16"]


def thomson_path(cx: float, y: float) -> list:
    """Straight, a parabola inside the sphere, then straight; turned away from the centre."""
    if abs(y) >= RS:
        return [(cx - HALF, y), (cx + HALF, y)]
    L = math.sqrt(RS * RS - y * y)
    th = TS * 2 * (abs(y) / RS) * math.sqrt(1 - (y / RS) ** 2) * (1 if y >= 0 else -1)
    pts = [(cx - HALF, y)]
    for i in range(41):
        x = -L + 2 * L * i / 40
        pts.append((cx + x, y + (x + L) ** 2 * math.tan(th) / (4 * L)))
    ex = pts[-1]
    pts.append((cx + HALF, ex[1] + (cx + HALF - ex[0]) * math.tan(th)))
    return pts


@figure("q1-06-two-atoms", size=(FULL, 2.4), alt=ALT)
def two_atoms(c):
    lx, rx = -HALF - 0.2, HALF + 0.2
    c.region([(lx + RS * math.cos(a), RS * math.sin(a)) for a in [2 * math.pi * i / 120 for i in range(120)]],
             color="accent", k=0.85)
    c.circle((lx, 0), RS, color="accent", width=style.VECTOR)
    c.text((lx, RS + 0.25), "Thomson", pos="above")
    for y in YS:
        pts = thomson_path(lx, y)
        c.path(pts[:-1], color="ink", width=style.VECTOR)
        c.arrow(pts[-2], pts[-1], color="ink", width=style.VECTOR)
    c.circle((rx, 0), RS, color="muted", width=style.CTRL, dash="dashed")
    c.point((rx, DY), color="accent", r=2.2)
    c.text((rx, RS + 0.25), "Rutherford", pos="above")
    for y in YS:
        b = y - DY
        pts = orbit(abs(b), D, rmax=8.0, n=2400)
        pts = [(x, yy if b > 0 else -yy) for x, yy in pts]
        k = min(range(len(pts)), key=lambda i: math.hypot(*pts[i]))
        back = turn(b) > 90
        inc = [p for p in pts[:k] if p[0] >= -HALF]
        out = [p for p in pts[k:] if (math.hypot(*p) <= 1.6 if back else p[0] <= XE)]
        pts = [(rx + x, DY + yy) for x, yy in inc + out]
        c.path(pts[:-1], color="ink", width=style.VECTOR)
        c.arrow(pts[-2], pts[-1], color="ink", width=style.VECTOR)
