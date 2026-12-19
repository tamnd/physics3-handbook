"""E1, Chapter 12, fig:mxw-charging. A capacitor with round plates of radius R = 1 while a current charges it.
(a) The side view: the plates, the field lines of E between them, and a circle of radius r = 0.6 in the middle plane,
seen at a slant. (b) The view along the axis in the middle plane: E points into the page (crosses), and the circles of
B go clockwise, as the right-hand rule gives for a current that flows into the page. The radii of the circles are
_e1_12.flux_level_radii(0.25, 2.3), so that equal flux of B passes between two neighbours: closer near the edge."""

from _e1_12 import flux_level_radii, loop_arrow, otimes

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A side view of a capacitor with two round plates, the left one positive and the right one "
       "negative. Wires bring the current I in from the left and take it out on the right. Straight field lines of "
       "E go from the left plate to the right one. A circle of radius r lies in the middle plane of the gap, seen at "
       "a slant. (b) The view along the axis: crosses fill the disc of the plates, because the field E points into "
       "the page and grows. Circles of the magnetic field B go clockwise round the centre. They are closest together "
       "near the edge of the plates and spread out inside and outside.")


@figure("e1-12-charging", size=(FULL, 2.5), panels=2, ratios=(1.15, 1), alt=ALT)
def charging(a, b):
    a.view(-2.1, 2.1, -1.35, 1.35)
    ph.wire(a, [(-2.0, 0), (-0.3, 0)])
    ph.wire(a, [(0.3, 0), (2.0, 0)])
    a.segment((-0.3, -1), (-0.3, 1), color="accent", width=2.2)
    a.segment((0.3, -1), (0.3, 1), color="ink", width=2.2)
    a.label((-0.3, 1), "+Q", pos="above left", color="accent")
    a.label((0.3, 1), "-Q", pos="above right")
    for y in (-0.85, -0.55, -0.25, 0.25, 0.55, 0.85):
        a.arrow((-0.26, y), (0.26, y), color="ink", width=style.CTRL)
    a.label((0.0, 0.85), r"\mathbf{E}", pos="above")
    ph.ellipse(a, (0, 0), 0.13, 0.6, color="accent", width=style.VECTOR, dash="dashed")
    ph.dimension(a, (0.55, 0.6), (0.55, 0), "r", offset=0)
    a.helper((0.13, 0.6), (0.55, 0.6))
    ph.current(a, (-2.0, 0), (-0.5, 0), label="I", side=1, length=0.5)
    ph.current(a, (0.5, 0), (2.0, 0), label="I", side=1, length=0.5)
    a.caption = "from the side"

    b.view(-2.4, 2.4, -2.4, 2.4)
    b.circle((0, 0), 1.0, color="muted", width=style.CTRL, dash="dashed")
    for i in range(-3, 4):
        for j in range(-3, 4):
            x, y = 0.3 * i, 0.3 * j
            if x * x + y * y < 0.9 ** 2 and (i, j) != (0, 0):
                otimes(b, (x, y), r=0.06)
    for k, r in enumerate(flux_level_radii(0.25, 2.3)):
        b.circle((0, 0), r, color="accent", width=style.VECTOR)
        loop_arrow(b, (0, 0), r, 90 - 25 * k, cw=True, span=min(40, 30 / r))
    b.label((1.0 * 0.707, -1.0 * 0.707), "R", pos="below right", color="mutedtext")
    b.label((1.95, 1.0), r"\mathbf{B}", pos="right", color="accent")
    b.caption = "along the axis"
