"""S15, Chapter 6, fig:imp-opening. The 2018 Toyota Camry of NHTSA test 10146 (data/M1/nhtsa-crash-pulse) seen
from the side. (a) Before: the car moves at 57.09 km/h toward a rigid barrier, its front part (the crumple zone of
the drawing) shaded. (b) After: the front is folded, shorter by the static crush of 0.518 m; a dashed line gives the
front before the test. The car is drawn to the scale of its length, 4.896 m, so the crush is to scale (CRUSH_FRAC).
In (b) the car stands a little back from the barrier so that the dashed front can be seen.
"""

from _s15_03a import open_arrow
from _s15_06a import CAMRY_CRUSH, CAMRY_KMH, CAMRY_M, CRUSH_FRAC, crash_car

from phb.figlib import figure
from phb.figlib import physics as ph

assert f"{CAMRY_KMH:.2f}" == "57.09" and round(CAMRY_M) == 1719 and f"{CAMRY_CRUSH:.3f}" == "0.518"

S = 1.9          # the length of the car in the drawing

ALT = ("Two drawings of a car seen from the side. (a) Before: a car marked 1719 kg moves to the right toward a rigid "
       "barrier, with an open arrow marked 57.09 km/h in front of it. Its front part, marked crumple zone, is "
       "shaded. (b) After: the same car stands at the barrier with its shaded front folded up and shorter. A dashed "
       "line shows where the front was before, and a dimension between the two fronts reads 0.518 m.")


@figure("s15-06-opening", size=(5.0, 1.6), panels=2, ratios=(3.15, 2.45), alt=ALT)
def opening(a, b):
    a.caption = "before"
    b.caption = "after"
    ph.ground(a, -0.1, 3.0, 0.0)
    front = crash_car(a, 0.0, 0.0, S)
    ph.wall(a, 2.85, 0.0, 0.95, side="right")
    a.text((2.85, 0.95), "rigid barrier", pos="above", gap=3)
    a.label((0.86, 0.95), r"1719\,\mathrm{kg}", pos="above", gap=3)
    open_arrow(a, (front + 0.1, 0.36), (front + 0.75, 0.36))
    a.label((front + 0.42, 0.42), r"57.09\,\mathrm{km/h}", pos="above", gap=3)
    a.text((1.87, 0.84), "crumple zone", pos="center")
    a.construction((1.72, 0.77), (1.72, 0.5))

    ph.ground(b, -0.1, 2.3, 0.0)
    rear = 0.1
    f1 = crash_car(b, rear, 0.0, S, crush=CRUSH_FRAC, ghost=True)
    f0 = rear + S
    ph.wall(b, f0 + 0.12, 0.0, 0.95, side="right")
    top = 1.08
    for x in (f1, f0):
        b.construction((x, 0.52), (x, top + 0.06))
    ph.dimension(b, (f1, top), (f0, top), r"0.518\,\mathrm{m}")
