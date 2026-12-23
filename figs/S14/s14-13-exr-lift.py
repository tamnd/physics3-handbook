"""S14, Chapter 13, fig:nla-exr-lift (exr:nla-lift). A lift car with its people, 1120 kg, and a counterweight of 1000
kg hang from the two ends of one cable over a wheel at the top of the shaft (LF_* of _s14_13c.py). The model takes the
cable as light and the wheel as a light smooth pulley. A drawing, not to scale, with no forces.
"""

from _s14_13c import LF_MC, LF_MW

from phb.figlib import figure
from phb.figlib import physics as ph

assert (LF_MC, LF_MW) == (1120.0, 1000.0)

ALT = ("A lift shaft between two walls. A large wheel hangs from the ceiling at the top of the shaft. One cable runs "
       "from the top of the lift car, on the left, up over the wheel and down to the top of a narrow dark block on the "
       "right, the counterweight. The car is marked 1120 kg and the counterweight 1000 kg. The car hangs lower than "
       "the counterweight, above the floor of the shaft.")

R = 0.3
TOP = 2.75


@figure("s14-13-exr-lift", size=(4.1, 2.9), alt=ALT)
def lift(c):
    ph.ceiling(c, -0.95, 1.55, TOP)
    ph.wall(c, -0.95, 0.0, TOP, side="left")
    ph.wall(c, 1.55, 0.0, TOP, side="right")
    ph.ground(c, -0.95, 1.55, 0.0)
    pul = ph.pulley(c, (0.0, TOP - 0.45), r=R, support=(0.0, TOP))
    car = ph.block(c, (-R, 1.05), 0.8, 0.95)
    c.label((-R, 1.12), r"1120\,\mathrm{kg}", pos="center")
    c.text((-R, 0.92), "car", pos="center")
    cw = ph.block(c, (R + 0.02, 1.55), 0.22, 0.6, k=0.6)
    ph.rope_over(c, pul, tuple(car.side("top")), tuple(cw.side("top") + (-0.02, 0.0)))
    cx = float(cw.side("right")[0])
    c.label((cx, 1.66), r"1000\,\mathrm{kg}", pos="right", gap=4)
    c.text((cx, 1.44), "counterweight", pos="right", gap=4)
    c.view(-1.1, 1.7, -0.15, TOP + 0.15)
