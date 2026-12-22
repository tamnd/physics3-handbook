"""S14, Chapter 6, fig:inr-eq-car. A car at a steady 100 km/h on a straight, level road (ex:inr-car, made-up values).

(a) The car on the road with its velocity (open arrow). (b) The car as a box, with the forces on it drawn from its
centre. Along the road the arrows are to scale, from CAR_* of _s14_06b: the forward push of the road 450 N, the drag
of the air 320 N and the rolling resistance 130 N (drawn a little above and below the line through the centre, so
that they do not cover each other). Up and down: the weight and the push of the road up, 1.28e4 N each, drawn with
equal lengths but not at the scale of the forces along the road.
"""

from _s14_02a import open_arrow
from _s14_05a import car_side
from _s14_06b import CAR_DRAG, CAR_FORWARD, CAR_ROLL

from phb.figlib import figure
from phb.figlib import physics as ph

K = 1.2 / CAR_FORWARD      # units of the drawing for each newton along the road
UP = 0.62                  # the length of the up and down arrows (not to scale)
DY = 0.07                  # the offset of the two backward forces from the centre line
assert (CAR_FORWARD, CAR_DRAG, CAR_ROLL) == (450.0, 320.0, 130.0)

ALT = ("Two drawings. (a) A car on a level road, seen from the side, with an open arrow pointing forward, marked "
       "100 km/h. (b) The car as a box with five arrows from its centre. A long arrow marked forward push points "
       "forward. Two arrows point backward: drag of the air, a little shorter than the forward push, and "
       "rolling resistance, much shorter. An arrow marked push of the road points up, and an arrow of the same "
       "length marked weight points down.")


@figure("s14-06-eq-car", size=(5.1, 2.0), panels=2, ratios=(1, 1.6), share=True, alt=ALT)
def eq_car(a, b):
    ph.ground(a, -0.1, 1.5, y=0.0)
    car_side(a, 0.0, 0.11, w=1.1, h=0.42, color="muted!35")
    open_arrow(a, (0.25, 0.75), (1.05, 0.75), color="ink", w=0.035, head=0.13)
    a.label((0.65, 0.81), r"100\ \mathrm{km/h}", pos="above", gap=2)
    ph.block(b, (0.0, 0.0), w=0.36, h=0.2, fill="muted")
    fw = ph.force(b, (0.0, 0.0), (K * CAR_FORWARD, 0.0), kind="push")
    dr = ph.force(b, (0.0, DY), (-K * CAR_DRAG, 0.0), kind="drag")
    ro = ph.force(b, (0.0, -DY), (-K * CAR_ROLL, 0.0), kind="friction")
    up = ph.force(b, (0.0, 0.0), (0.0, UP), kind="normal")
    dn = ph.force(b, (0.0, 0.0), (0.0, -UP), kind="weight")
    b.text(fw, "forward push", pos="below left", gap=3)
    b.text(dr, "drag of the air", pos="above", gap=3, color="series5")
    b.text(ro, "rolling resistance", pos="below left", gap=3, color="series2")
    b.text(up, "push of the road", pos="right", gap=4, color="series3")
    b.text(dn, "weight", pos="right", gap=4, color="series1")
