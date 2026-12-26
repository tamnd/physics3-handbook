"""B1, Chapter 12, fig:saf-impact, Section 1 (stopping). The speed of two cars against the distance from the point
where the drivers see the child, on a dry road (t_r = 1.5 s, mu = 0.8, a = 7.85 m/s^2). The car at 50 km/h goes
20.8 m at its speed and brakes to a stop at D = 33.1 m, where the child is. The car at 60 km/h goes 25.0 m at its
speed and is still braking at D: by eq:saf-impact it hits at 12.3 m/s = 44 km/h. Past D its braking curve goes on,
dashed, to a stop at 42.7 m. While braking, v^2 falls by 2a for each metre."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_12 import G, MU, T_R

ACC = MU["dry"] * G
V1, V2 = 50 / 3.6, 60 / 3.6
D = V1 * T_R + V1 ** 2 / (2 * ACC)
VI = math.sqrt(V2 ** 2 - 2 * ACC * (D - V2 * T_R))
STOP2 = V2 * T_R + V2 ** 2 / (2 * ACC)
assert round(D, 1) == 33.1 and round(VI, 1) == 12.3 and round(VI * 3.6) == 44 and round(STOP2, 1) == 42.7


def speed(v0, x):
    """The speed in km/h at the distance x of a car that drove at v0 (m/s) and reacted in T_R."""
    r = v0 * T_R
    if x <= r:
        return v0 * 3.6
    return 3.6 * math.sqrt(max(v0 ** 2 - 2 * ACC * (x - r), 0.0))


ALT = ("A graph of the speed in km/h, 0 to 70, against the distance in metres, 0 to 45. One line stays at 50 to "
       "about 21 m and then curves down, slowly at first and steeply at the end, to zero at 33.1 m. A second line "
       "stays at 60 to 25 m and curves down; at 33.1 m, where a dashed vertical line is labelled child, it is "
       "still at 44 km/h, marked with a dot. Beyond the dashed line it goes on, dashed, to zero at about 43 m.")


@figure("b1-12-impact", size=(4.7, 2.5), aspect="auto", alt=ALT)
def impact(c):
    ph.plot_frame(c, 0, 45, 0, 70, x="x", y="v", xunit="m", yunit="km/h", xticks=[0, 10, 20, 30, 40],
                  yticks=[0, 20, 40, 60], grid=False)
    c.segment((D, 0), (D, 66), color="muted", width=0.6, dash="dashed")
    c.text((D, 66), "child", pos="above", halo=True)
    c.function(lambda x: speed(V1, x), 0, D, n=400, color="ink", width=1.2)
    c.function(lambda x: speed(V2, x), 0, D, n=400, color="accent", width=1.2)
    c.function(lambda x: speed(V2, x), D, STOP2, n=200, color="accent", width=0.8, dash="dashed")
    c.point((D, VI * 3.6), r=1.8)
    c.label((D, VI * 3.6), r"44\ \mathrm{km/h}", pos="above right", halo=True)
    c.text((8, 50), "50 km/h", pos="below", halo=True)
    c.text((8, 60), "60 km/h", pos="above", color="accent", halo=True)
