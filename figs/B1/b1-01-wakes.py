"""B1, Chapter 1, fig:kck-wakes. The flow past a ball below and above the drag crisis, drawn, not computed. The
separation points are at 75 degrees from the front (a, laminar boundary layer) and at 135 degrees (b, turbulent),
the angles of a smooth sphere that the text gives. The wake behind each ball is a shaded region; the streamlines
outside are sketches."""

import math

from phb.figlib import FULL, figure

R = 0.42                                         # inches, the radius of each ball


def sep(phi):
    return (-R * math.cos(math.radians(phi)), R * math.sin(math.radians(phi)))


ALT = ("Two balls side by side, with the air coming from the left. In the left drawing, marked laminar, the flow "
       "leaves the ball at dots 75 degrees from the front, a little before the top and the bottom, and a wide shaded "
       "wake trails behind the ball. In the right drawing, marked turbulent, the flow leaves at dots 135 degrees "
       "from the front, on the back of the ball, and the shaded wake behind it is narrower.")


@figure("b1-01-wakes", size=(FULL, 1.6), panels=2, alt=ALT)
def wakes(a, b):
    for c, phi, spread, name in ((a, 75, 0.08, "laminar"), (b, 135, -0.02, "turbulent")):
        x0, y0 = sep(phi)
        x1 = 1.6
        top = [(x0 + (x1 - x0) * t, y0 + spread * (x1 - x0) * t + 0.04 * math.sin(6 * t)) for t in
               [k / 20 for k in range(21)]]
        bot = [(x, -y) for x, y in top]
        c.region(top + bot[::-1], color="muted", k=0.78)
        c.circle((0, 0), R, color="ink", fill="white")
        for p in (top, bot):
            c.path(p, color="muted", width=0.6)
        for s in (1, -1):
            c.point((x0, s * y0), color="accent", r=2.2)
        # the arc from the front to the upper separation point, with its angle
        c.angle((0, 0), (x0, y0), (-1, 0), label=rf"{phi}^\circ", r=9)
        c.segment((0, 0), (-R, 0), color="muted", width=0.4)
        c.segment((0, 0), (x0, y0), color="muted", width=0.4)
        for h in (0.62, -0.62):
            c.path([(-1.2, h), (-0.4, h * 1.05), (0.1, h * 1.12), (x1, h * (1.15 if phi == 75 else 1.08))],
                   color="ink", width=0.5, smooth=True, arrow="->")
        c.caption = name
