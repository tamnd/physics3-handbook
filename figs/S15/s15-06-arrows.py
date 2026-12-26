"""S15, Chapter 6, fig:imp-arrows (ex:imp-truck-bullet). A loaded truck of 12000 kg at 1.5 m/s, the car of 1500 kg
at 20 m/s and a bullet of 10 g at 400 m/s, one above the other, all moving to the right. Each has an open arrow for
its velocity (not to scale: the arrows only grow with the speed) and, in a column on the right, its momentum to one
scale (0.05 units for each 1000 kg m/s). The momentum of the bullet, 4.0 kg m/s, would be 0.0002 units long, so it
is given as a number only.
"""

from _s15_03a import open_arrow
from _s15_06a import BULLET_P, CAR_P, TRUCK_P, bullet, crash_car, mom_arrow, truck

from phb.figlib import figure
from phb.figlib import physics as ph

KP = 0.05 / 1000
X0 = 3.0
assert TRUCK_P == 18000 and CAR_P == 30000 and f"{BULLET_P:.1f}" == "4.0" and KP * BULLET_P < 0.001

ALT = ("Three bodies move to the right, one above the other: a loaded truck, a car and a bullet. Each has an open "
       "velocity arrow, short for the truck at 1.5 m/s, longer for the car at 20 m/s and longest for the bullet at "
       "400 m/s. On the right, arrows with hollow heads give their momenta to one scale: 18 000 kg m/s for the "
       "truck, a longer arrow of 30 000 kg m/s for the car, and only the number 4.0 kg m/s for the bullet.")


@figure("s15-06-arrows", size=(4.6, 2.1), alt=ALT)
def arrows(c):
    rows = ((1.8, "truck", r"1.5\,\mathrm{m/s}", 0.3, TRUCK_P, r"18\,000\,\mathrm{kg\,m/s}"),
            (0.95, "car", r"20\,\mathrm{m/s}", 0.6, CAR_P, r"30\,000\,\mathrm{kg\,m/s}"),
            (0.0, "bullet", r"400\,\mathrm{m/s}", 1.2, BULLET_P, r"4.0\,\mathrm{kg\,m/s}"))
    for y, kind, v, lv, p, plab in rows:
        if kind == "truck":
            ph.ground(c, -0.1, 2.6, y)
            truck(c, 1.5, y, s=1.5)
            front, h = 1.5, 0.25
        elif kind == "car":
            ph.ground(c, -0.1, 2.6, y)
            front = crash_car(c, 0.2, y, s=1.3, zone=None)
            h = 0.3
        else:
            bullet(c, 0.55, y + 0.2, s=0.35)
            front, h = 0.55, 0.2
        open_arrow(c, (front + 0.1, y + h), (front + 0.1 + lv, y + h))
        c.label((front + 0.1 + lv, y + h), v, pos="right", gap=4)
        if kind == "bullet":
            c.label((X0, y + h), plab, pos="right", gap=0, color="accent")
        else:
            mom_arrow(c, (X0, y + h), (X0 + KP * p, y + h))
            c.label((X0 + KP * p / 2, y + h + 0.05), plab, pos="above", gap=3, color="accent")
