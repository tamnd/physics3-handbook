"""S15, Chapter 5, fig:pwr-force (ex:pwr-force). The car of the example on a level road at 25 m/s, speeding up, with
only the forces along the road, to scale (CF_* of _s15_05a.py) and drawn from the middle of the car: the forward
push of the road, 2.0 kN, and the drag of the air, 250 N; an open arrow above the car for its velocity.
"""

from _s15_03a import car, open_arrow
from _s15_05a import CF_D, CF_F

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 1.6 / CF_F  # units of the drawing for each newton
assert (CF_F, round(CF_D)) == (2000.0, 250)

ALT = ("A car on a level road, seen from the side, facing right. An open arrow above it points forward, marked v = "
       "25 m/s. From the middle of the car a long arrow points forward, marked F = 2.0 kN, and a short arrow, an "
       "eighth as long, points backward, marked F_D = 250 N.")


@figure("s15-05-force", size=(4.0, 1.3), alt=ALT)
def force(c):
    ph.ground(c, -0.3, 3.9, 0.0)
    xf = 1.6
    car(c, xf, 0.0, s=1.4, fill="muted!25")
    open_arrow(c, (0.2, 0.95), (1.2, 0.95))
    c.label((0.7, 1.0), r"v = 25\,\mathrm{m/s}", pos="above", gap=4)
    cx = xf - 0.7  # the middle of the car
    tip = ph.force(c, (cx, 0.24), (K * CF_F, 0.0), kind="push")
    c.label(tip, r"F = 2.0\,\mathrm{kN}", pos="above left", gap=3)
    tip = ph.force(c, (cx, 0.36), (-K * CF_D, 0.0), kind="drag")
    c.label(tip, r"F_D = 250\,\mathrm{N}", pos="left", gap=3, color="series5", halo=True)
