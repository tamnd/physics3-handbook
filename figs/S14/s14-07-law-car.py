"""S14, Chapter 7, fig:snd-car-forces. The car of ex:snd-car-acceleration (CAR_* in _s14_07a.py, made up): 1200 kg,
the forward push of the road 3400 N, the drag of the air 400 N, the net force 3000 N, a = 2.5 m/s^2. (a) The car on
the road with its velocity (open arrow) and its acceleration (thin arrow). (b) The car as a dot with its four forces.
The two forces along the road are to scale (K inches for each newton); the weight and the push of the road up are
equal and not to scale. The net force (dashed, ink) is drawn below at the same scale.
"""

from _s14_02a import open_arrow
from _s14_03a import acc_arrow
from _s14_05a import car_side
from _s14_07a import CAR_DRAG, CAR_NET, CAR_PUSH

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 1.3 / CAR_PUSH
UP = 0.6
assert CAR_PUSH - CAR_DRAG == CAR_NET == 3000.0

ALT = ("Two panels. (a) A car on a road, facing right. Above it an open arrow to the right marked v, and above that "
       "a thin arrow to the right marked a. (b) A dot with four solid arrows: a long one to the right marked forward "
       "push of the road, a short one to the left marked drag of the air, one down marked weight and one up of the "
       "same length marked push of the road. Below the dot a dashed arrow to the right, a little shorter than the "
       "forward push, is marked F net.")


@figure("s14-07-law-car", size=(5.2, 2.2), panels=2, ratios=(0.8, 1.65), alt=ALT)
def law_car(a, b):
    ph.ground(a, -0.2, 1.9, 0.0)
    car_side(a, 0.05, 0.16, w=1.6, h=0.6, color="muted!35")
    open_arrow(a, (0.4, 1.0), (1.3, 1.0), color="ink", w=0.035, head=0.13)
    a.label((1.3, 1.0), r"\mathbf{v}", pos="right", gap=3)
    acc_arrow(a, (0.4, 1.35), (1.1, 1.35), label=r"\mathbf{a}", pos="right")

    m = (0.0, 0.0)
    ph.force(b, m, (K * CAR_PUSH, 0.0))
    b.text((0.08, 0.03), "forward push of the road", pos="above right", gap=2)
    ph.force(b, m, (-K * CAR_DRAG, 0.0))
    b.text((-K * CAR_DRAG, 0.0), "drag of the air", pos="left", gap=4)
    ph.force(b, m, (0.0, UP))
    b.text((0.0, UP), "push of the road", pos="above", gap=2)
    ph.force(b, m, (0.0, -UP))
    b.text((0.0, -UP), "weight", pos="below", gap=2)
    b.point(m, r=1.8)
    y = -0.32
    b.arrow((0.12, y), (0.12 + K * CAR_NET, y), color="ink", width=style.VECTOR, dash="dashed")
    b.label((0.12 + K * CAR_NET, y), r"\mathbf{F}_\text{net}", pos="right", gap=3)
