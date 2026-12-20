"""E1, Chapter 9, fig:mmt-dia-orbit. Two electrons on circular orbits of the same radius r, in a field B that points
out of the page (the small dots). (a) The electron goes counterclockwise. The magnetic force -e v x B on it points to
the centre, adds to the pull of the nucleus, and, at the same r, the electron must go faster. Its moment points into
the page, so the moment grows into the page. (b) The electron goes clockwise. The magnetic force points out, the
electron goes slower, and its moment, which points out of the page, becomes smaller. In both cases the change of the
moment, Delta m, points into the page: against B."""

import math

from _e1_09 import into, outof

from phb.figlib import FULL, figure, style

ALT = ("Two circular orbits seen from above, in a field B that points out of the page, shown by small dots. (a) The "
       "electron goes counterclockwise; the magnetic force on it points to the centre, and the electron speeds up. "
       "(b) The electron goes clockwise; the magnetic force points away from the centre, and the electron slows "
       "down. At the centre of both orbits a cross in a circle marks the change of the moment, which points into "
       "the page, against B.")

RO = 1.0


@figure("e1-09-dia-orbit", size=(FULL, 2.2), panels=2, alt=ALT)
def dia(a, b):
    for c, ccw in ((a, True), (b, False)):
        c.view(-1.8, 1.8, -1.55, 1.55)
        for i in range(-3, 4):
            for j in range(-2, 3):
                x, y = 0.5 * i, 0.55 * j + 0.1
                if abs(math.hypot(x, y) - RO) > 0.18 and math.hypot(x, y) > 0.3:
                    c.circle((x, y), 0.025, color="muted", fill="muted", width=style.GRID, layer=0)
        c.circle((0, 0), RO, color="ink", width=style.CTRL)
        th = [math.radians(t) for t in range(-30, 31, 5)]
        arc = [(RO * math.cos(t), RO * math.sin(t)) for t in (th if ccw else th[::-1])]
        c.path(arc, color="ink", width=style.VECTOR)
        c.arrow(arc[-2], arc[-1], color="ink", width=style.VECTOR)
        c.label(arc[-1], r"\mathbf{v}", pos="above right" if ccw else "below right")
        e = (RO, 0)
        c.circle(e, 0.09, color="ink", fill="white", width=style.CTRL, layer=3)
        c.label(e, "-", pos="center", gap=0)
        c.arrow((RO - 0.12, 0), (0.55, 0), color="ink", width=style.VECTOR)
        c.label((0.62, 0), r"F_\mathrm{e}", pos="below")
        if ccw:
            c.arrow((RO - 0.12, 0.12), (0.7, 0.12), color="accent", width=style.CURVE)
            c.label((0.75, 0.12), r"F_\mathrm{B}", pos="above", color="accent")
        else:
            c.arrow((RO + 0.12, 0.0), (RO + 0.45, 0.0), color="accent", width=style.CURVE)
            c.label((RO + 0.45, 0.0), r"F_\mathrm{B}", pos="above", color="accent")
        into(c, (0, 0), r=0.12, color="accent")
        c.label((0, -0.12), r"\Delta\mathbf{m}", pos="below", color="accent")
        c.label((-1.5, 1.3), r"\mathbf{B}\ \odot", pos="right")
        c.caption = "speeds up" if ccw else "slows down"
