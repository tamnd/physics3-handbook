"""S15, Chapter 1, fig:fan-drag (sec:fan-launch-angle). A sketch of the shape of a path with drag, not a measurement:
one launch at 45 degrees, without air (dashed) and with a drag that grows as the square of the speed (solid,
drag_path of _s15_01b.py, a made-up drag with a terminal speed equal to the launch speed). Both to one scale, no
numbers and no axes. The path with drag is lower and shorter, and it comes down more steeply than it went up.
"""

from _s15_01b import DRAG_PATH, DRAG_T, DRAG_V0, path

from phb.figlib import figure, style
from phb.figlib import physics as ph

NO_AIR = path(DRAG_V0, DRAG_T)

ALT = ("A sketch with no numbers. Two curves leave one point on level ground at the same angle. The dashed curve, "
       "marked no air, is a symmetric arch that lands far to the right. The solid curve, marked with drag, rises "
       "less high, has its top further right than its middle, and comes down steeply, landing at a little more "
       "than half the distance of the dashed curve.")


@figure("s15-01-drag", size=(4.5, 1.3), alt=ALT)
def drag(c):
    ph.ground(c, -1.5, NO_AIR[-1][0] + 1.5, 0.0)
    c.path([tuple(p) for p in NO_AIR], color="ink", width=style.CURVE, dash="dashed")
    c.path([tuple(p) for p in DRAG_PATH], color="accent", width=style.CURVE)
    i = max(range(len(NO_AIR)), key=lambda k: NO_AIR[k][1])
    c.text(tuple(NO_AIR[i]), "no air", pos="above", gap=3)
    j = max(range(len(DRAG_PATH)), key=lambda k: DRAG_PATH[k][1])
    c.text((DRAG_PATH[j][0], DRAG_PATH[j][1] - 2.6), "with drag", pos="center", color="accent")
