"""M1, Chapter 5, fig:crumple-zone. A car before and after a frontal crash test into a rigid wall: the front
crushes, the cabin keeps its shape."""

from phb.figlib import WIDE, figure, tint

from _m1_05 import ground

ALT = ("Two side views of a car that drives into a rigid wall at 50 km/h. Top: before the impact. Bottom: after "
       "the impact; the front of the car is crushed by about 0.6 m, and the cabin keeps its shape. A brace marks "
       "the crush distance.")


def car(c, x0, front, crushed, dy):
    """A car seen from the side, the rear at x0, the front bumper at front and the floor at dy."""
    pts = [(x0, 0.35), (x0, 1.0), (x0 + 0.5, 1.05), (x0 + 1.1, 1.6), (x0 + 2.6, 1.6), (x0 + 3.2, 1.05)]
    if not crushed:
        pts += [(front, 0.95), (front, 0.35)]
    else:
        pts += [(front - 0.15, 1.0), (front, 0.8), (front - 0.15, 0.6), (front, 0.35)]
    c.polygon([(x, y + dy) for x, y in pts], color="series1", fill=tint("series1", 0.75))
    c.polygon([(x0 + 1.25, 1.1 + dy), (x0 + 2.5, 1.1 + dy), (x0 + 2.5, 1.5 + dy), (x0 + 1.4, 1.5 + dy)],
              color="series1", fill="white", width=0.5)
    for wx in (x0 + 0.8, x0 + 3.5 if not crushed else front - 0.45):
        c.circle((wx, 0.3 + dy), 0.3, color="ink", width=0.6, fill=tint("ink", 0.55))


@figure("m1-05-crumple-zone", size=(WIDE, 2.3), alt=ALT)
def crumple(c):
    wall, L, crush = 5.0, 4.4, 0.6
    for dy, x0, crushed in ((2.3, wall - L, False), (0.0, wall - L + crush, True)):
        c.polygon([(wall, dy), (wall + 0.35, dy), (wall + 0.35, dy + 1.9), (wall, dy + 1.9)], color="ink",
                  fill=tint("ink", 0.7))
        ground(c, -0.4, wall, dy)
        car(c, x0, wall, crushed, dy)
    c.segment((wall - L, -0.1), (wall - L, 4.2), color="muted", dash="dashed", width=0.4)
    c.brace((wall - L + crush, -0.15), (wall - L, -0.15), "0.6\\,\\mathrm{m}")
    c.text((-0.6, 4.1), "before", pos="right", size="footnotesize")
    c.text((-0.6, 1.8), "after", pos="right", size="footnotesize")
