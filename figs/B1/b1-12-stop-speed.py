"""B1, Chapter 12, fig:saf-stop-speed, Section 1 (stopping). The stopping distance of eq:saf-stopping against the
speed, 0 to 100 km/h, with t_r = 1.5 s, on a dry road (mu = 0.8) and a wet road (mu = 0.5); the dashed straight line
is the reaction distance v t_r. At 50 km/h: 20.8 m of reaction, 33.1 m dry, 40.5 m wet. At 100 km/h: 41.7 m of
reaction, 90.8 m dry, 120.3 m wet."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_12 import MU, T_R, stop_parts


def total(v, road):
    return sum(stop_parts(v, MU[road]))


assert [round(total(50, r), 1) for r in ("dry", "wet")] == [33.1, 40.5]
assert [round(total(100, r), 1) for r in ("dry", "wet")] == [90.8, 120.3]
assert round(100 / 3.6 * T_R, 1) == 41.7

ALT = ("A graph of the stopping distance in metres, 0 to 120, against the speed in km/h, 0 to 100. A dashed "
       "straight line through the origin, labelled reaction, reaches about 42 m at 100 km/h. Above it two curves "
       "start at the origin and bend upward: dry reaches about 91 m and wet about 120 m at 100 km/h. Dots on the "
       "curves at 50 km/h mark 33.1 m and 40.5 m.")


@figure("b1-12-stop-speed", size=(4.7, 2.6), aspect="auto", alt=ALT)
def stop_speed(c):
    ph.plot_frame(c, 0, 100, 0, 125, x="v", y="d", xunit="km/h", yunit="m", xticks=[0, 20, 40, 60, 80, 100],
                  yticks=[0, 20, 40, 60, 80, 100, 120], grid=True)
    c.function(lambda v: v / 3.6 * T_R, 0, 100, color="ink", width=0.9, dash="dashed")
    c.function(lambda v: total(v, "dry"), 0, 100, color="accent", width=1.2)
    c.function(lambda v: total(v, "wet"), 0, 100, color="ink", width=1.2)
    for road in ("dry", "wet"):
        c.point((50, total(50, road)), r=1.8)
    c.text((84, 57), "dry", pos="right", color="accent", halo=True)
    c.text((65, 92), "wet", pos="right", halo=True)
    c.text((90, 37.5), "reaction", pos="below", halo=True)
