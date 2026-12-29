"""R1, Chapter 12, fig:eqv-orbit. The daily gain of a clock in a circular orbit over a clock on the ground.

The Earth is a sphere of radius R = 6371 km that does not turn, with GM = 3.986004418e14 m^3/s^2. Against the height
of the orbit above the ground, in thousands of km: the gain from the height, (GM/c^2)(1/R - 1/r) (eq:eqv-potential),
which rises toward GM/(Rc^2) = 60.1 us a day far away (dotted); the loss from the speed, -GM/(2rc^2), which is
-30.1 us a day at the ground; and their sum, eq:eqv-orbit (accent), which is zero at the height R/2 = 3186 km.
Points on the sum: the space station at 420 km (-24.5), GPS at 20,191 km (+38.5) and the geostationary orbit at
35,793 km (+46.5).
"""

from _r1_12 import GMC2, H_GEO, H_GPS, H_ISS, H_ZERO, R_E, DAY, height_gain, orbit_gain, speed_loss

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

FAR = GMC2 / R_E * DAY * 1e6
assert round(FAR, 1) == 60.1 and round(speed_loss(0), 1) == -30.1 and round(H_ZERO) == 3186
XM = 40.0

ALT = ("A graph of the gain of an orbiting clock in microseconds a day against the height of the orbit in "
       "thousands of kilometres, from 0 to 40 across and from minus 40 to 70 up. The upper curve, the gain from "
       "the height, rises from 0 and levels off toward a dotted line at 60. The lower curve, the loss from the "
       "speed, starts at minus 30 and rises toward 0. The accent curve, their sum, starts at minus 30, crosses 0 "
       "at about 3.2 and levels off near 50. Dots on it mark the space station near minus 25, GPS at 38.5 and "
       "the geostationary orbit at 46.5.")


@figure("r1-12-orbit", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def orbit(c):
    f = ph.Frame(c, (0, XM), (-40, 70), box=(0, 0, 3.4, 2.1))
    f.axes("h", r"\text{gain}\;(\mu\mathrm{s/day})", r"10^3\,km", "", xticks=[0, 10, 20, 30, 40],
           yticks=[-40, -20, 0, 20, 40, 60], yticklabels=["\u221240", "\u221220", "0", "20", "40", "60"],
           grid=False)
    c.path([f(0, 0), f(XM, 0)], color="ink", width=style.GRID, dash="dotted")
    c.path([f(0, FAR), f(XM, FAR)], color="muted", width=style.CONSTR, dash="dotted")
    f.curve(lambda h: height_gain(h * 1e3), 0, XM, color="ink", width=style.VECTOR, n=300)
    f.curve(lambda h: speed_loss(h * 1e3), 0, XM, color="ink", width=style.VECTOR, n=300)
    f.curve(lambda h: orbit_gain(h * 1e3), 0, XM, color="accent", width=style.CURVE, n=300)
    c.text(f(28, height_gain(28e3)), "height", pos="above left", gap=3)
    c.text(f(28, speed_loss(28e3)), "speed", pos="below", gap=3)
    c.text(f(10, orbit_gain(10e3)), "sum", pos="below right", gap=3, color="accent")
    for h, name, pos in ((H_GPS, "GPS", "below right"), (H_GEO, "geostationary", "below")):
        f.point(h / 1e3, orbit_gain(h), color="accent", r=2.2)
        c.text(f(h / 1e3, orbit_gain(h)), name, pos=pos, gap=4)
    # the curve of the speed runs just below the space station and rises across the place to its right, so the
    # label sits under that curve
    f.point(H_ISS / 1e3, orbit_gain(H_ISS), color="accent", r=2.2)
    assert speed_loss(1.4e3) > -31 + 5
    c.text(f(1.2, -31), "space station", pos="right", gap=0)
    f.point(H_ZERO / 1e3, 0.0, r=1.9)
