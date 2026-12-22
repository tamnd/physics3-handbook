"""F1, Chapter 6, fig:smy-wakes. Sketches of the flow past a long cylinder, seen along its axis, at four Reynolds
numbers: attached flow at Re = 1, two fixed eddies behind the cylinder at Re = 20, a street of vortices that leave
the cylinder in turn at Re = 100, and a wide turbulent wake at Re = 10^4. The ranges of the regimes are those of
Williamson (1996). The streamlines of the first two panels are those of the flow without viscosity past a circle and
past an oval that holds the circle and the eddies; they show the pattern only. Not to scale between the panels.
"""

import math

from phb.figlib import FULL, figure, tint

R = 0.16                                   # the radius of the cylinder on the page
W, H = 2.45, 1.0                           # the size of a panel
PANELS = [((0.0, 1.4), r"$\mathrm{Re} = 1$"), ((2.75, 1.4), r"$\mathrm{Re} = 20$"),
          ((0.0, 0.0), r"$\mathrm{Re} = 100$"), ((2.75, 0.0), r"$\mathrm{Re} = 10^{4}$")]

ALT = ("Four panels, each with a small circle, the end of a cylinder, in a flow from left to right. Upper left, "
       "marked Re = 1: thin lines of flow pass around the circle and close behind it in the same pattern as in "
       "front. Upper right, marked Re = 20: behind the circle two small eddies turn in opposite senses, and the "
       "lines pass around the circle and the eddies. Lower left, marked Re = 100: behind the circle a row of curls "
       "turns one way above the centre line and another row turns the other way below it, in turn, and the lines "
       "wave. Lower right, marked Re = 10 to the 4: the lines leave the circle near its top and bottom and a wide "
       "band of small irregular curls fills the region behind it.")


def frame(c, x0, y0, title):
    c.rounded_rect(x0, y0, x0 + W, y0 + H, 0.05, color="light", width=0.5)
    c.label((x0 + 0.05, y0 + H), title, pos="above right", gap=2, math=False)


def cyl(c, p):
    c.circle(p, R, color="ink", width=0.8, fill=tint("ink", 0.75))


def contour(psi, x0, x1, ymax, f, n=90):
    """The points of the line f(x, y) = psi in the upper half plane, by bisection in y at each x."""
    pts = []
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n
        lo, hi = 1e-4, ymax
        if (f(x, lo) - psi) * (f(x, hi) - psi) > 0:
            continue
        for _ in range(50):
            mid = (lo + hi) / 2
            if (f(x, lo) - psi) * (f(x, mid) - psi) <= 0:
                hi = mid
            else:
                lo = mid
        pts.append((x, (lo + hi) / 2))
    return pts


def flow_lines(c, cx, cy, f, body, psis):
    for psi in psis:
        for sgn in (1, -1):
            pts = [(cx + x, cy + sgn * y) for x, y in contour(psi, -1.1, 1.1, 0.48, f) if not body(x, y)]
            if len(pts) > 1:
                c.path(pts, color="muted", width=0.5)


def circle_psi(x, y):
    r2 = x * x + y * y
    return y * (1 - R * R / r2)


def oval_psi(x, y, xs=0.1, xk=0.52, m=0.03):
    """The circle with a source at xs and a sink at xk behind it: the line psi = 0 holds the circle and the eddies."""
    return circle_psi(x, y) + m * (math.atan2(y, x - xs) - math.atan2(y, x - xk))


def curl(c, p, r, sense, color="accent"):
    """A curl of radius r about p: counterclockwise for sense > 0, clockwise for sense < 0, with an arrow head."""
    angs = [math.radians(30 + 270 * k / 30) for k in range(31)]
    if sense < 0:
        angs = [math.pi - a for a in angs]
    c.path([(p[0] + r * math.cos(a), p[1] + r * math.sin(a)) for a in angs], color=color, width=0.7, arrow="->")


@figure("f1-06-wakes", size=(FULL, 2.7), alt=ALT)
def wakes(c):
    for (x0, y0), title in PANELS:
        frame(c, x0, y0, title)
    # Re = 1: attached flow, the same pattern in front and behind
    cx, cy = 1.25, 1.9
    flow_lines(c, cx, cy, circle_psi, lambda x, y: x * x + y * y < R * R, (0.05, 0.13, 0.24, 0.36))
    cyl(c, (cx, cy))
    # Re = 20: two fixed eddies inside an oval behind the cylinder
    cx = 4.0 - 0.15
    flow_lines(c, cx, cy, oval_psi, lambda x, y: oval_psi(x, y) < 0.0, (0.05, 0.13, 0.24, 0.36))
    for sgn in (1, -1):
        curl(c, (cx + R + 0.15, cy + sgn * 0.07), 0.055, -sgn)
    cyl(c, (cx, cy))
    # Re = 100: a street of vortices
    cx, cy = 0.45, 0.5
    for k in range(5):
        x = cx + 0.45 + 0.4 * k
        sgn = 1 if k % 2 == 0 else -1
        curl(c, (x, cy + sgn * 0.13), 0.075, -sgn)
    for y0 in (-0.36, -0.22, 0.22, 0.36):
        pts = [(cx - 0.4 + 0.02 * k, cy + y0 + (0.05 * math.sin(2 * math.pi * (0.02 * k - 0.85) / 0.8)
                                               * min(1.0, max(0.0, (0.02 * k - 0.5) / 0.4))))
               for k in range(int(2.35 / 0.02))]
        c.path([p for p in pts if (p[0] - cx) ** 2 + (p[1] - cy) ** 2 > (R + 0.04) ** 2], color="muted", width=0.5)
    cyl(c, (cx, cy))
    # Re = 10^4: a wide turbulent wake
    cx = 3.2
    for sgn in (1, -1):
        c.path([(cx - 0.4, cy + sgn * 0.3), (cx - 0.15, cy + sgn * 0.28), (cx, cy + sgn * (R + 0.02)),
                (cx + 0.6, cy + sgn * 0.3), (cx + 1.95, cy + sgn * 0.4)], color="muted", width=0.5, smooth=True)
    seeds = [(0.35, 0.08, 1), (0.55, -0.12, -1), (0.75, 0.18, 1), (0.9, -0.02, -1), (1.1, 0.22, -1),
             (1.2, -0.25, 1), (1.4, 0.05, 1), (1.55, -0.15, -1), (1.75, 0.25, 1), (1.85, -0.05, -1),
             (0.45, -0.02, 1), (1.0, 0.08, 1), (1.6, 0.15, -1)]
    for x, y, s in seeds:
        curl(c, (cx + x, cy + y), 0.035 + 0.012 * ((x * 10) % 3), s)
    cyl(c, (cx, cy))
