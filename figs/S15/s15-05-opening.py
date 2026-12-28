"""S15, Chapter 5, fig:pwr-opening. On the left a car under a sign of an advert that gives the power of its engine,
110 kW; on the right a sprinter in full stride with a smaller sign, about 1.8 kW, the mean power into his kinetic
energy over his first second (BO_P of _s15_05a.py). The signs are drawn as the same kind of plate so that the two
numbers can be compared; nothing is drawn to a scale of power.
"""

from _s15_03a import car, open_arrow
from _s15_05a import BO_P, CAR_P, plate, runner

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert round(CAR_P / 1e3) == 110 and f"{BO_P / 1e3:.1f}" == "1.8"

ALT = ("A car seen from the side stands on the ground on the left, below a sign that reads engine power 110 kW. On "
       "the right a sprinter runs to the right in full stride, with an open arrow ahead of him for his velocity, "
       "below a smaller sign that reads about 1.8 kW.")


@figure("s15-05-opening", size=(5.0, 1.75), alt=ALT)
def opening(c):
    ph.ground(c, -0.1, 5.6, 0.0)
    car(c, 2.3, 0.0, s=2.0, fill="accent!20")
    plate(c, 1.3, 1.55, 1.5, 0.5)
    c.text((1.3, 1.67), "engine power", pos="center")
    c.label((1.3, 1.45), r"110\,\mathrm{kW}", pos="center", gap=0)
    runner(c, (3.75, 0.0), 1.15)
    open_arrow(c, (4.65, 0.62), (5.35, 0.62))
    c.label((5.0, 0.68), "v", pos="above", gap=4)
    plate(c, 4.3, 1.62, 1.05, 0.3)
    c.label((4.3, 1.62), r"\approx 1.8\,\mathrm{kW}", pos="center", gap=0)
