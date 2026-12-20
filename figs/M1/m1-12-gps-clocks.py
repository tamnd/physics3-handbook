"""M1, Chapter 12, fig:gps-clocks. How fast a clock on a circular orbit runs against a clock on the ground.

The two effects of sec:gps for a circular orbit of radius a about the Earth (G M_E and R_E = 6378 km, IAU 2015), in
microseconds a day: the moving clock runs slow by v^2 / (2 c^2) of each day, with v^2 = G M_E / a; the higher clock
runs fast by G M_E (1/R_E - 1/a) / c^2 of each day. Their sum is zero at a = 1.5 R_E. At the GPS orbit, a = 26 562 km
(T = 43 082 s), the two effects are -7.21 and +45.65 microseconds a day, and the sum is +38.4. At the orbit of the
International Space Station, a = 6795 km, the sum is about -25 microseconds a day: there the speed wins. The program
checks the numbers of the text, and a from T by the third law.
"""

import math

from _m1_12 import DAY, GM_E, R_E

from phb.figlib import WIDE, figure, style

C = 299792458.0
T_GPS = 43082.0
A_GPS = (GM_E * T_GPS ** 2 / (4 * math.pi ** 2)) ** (1 / 3)
A_ISS = 6.795e6


def speed(a):
    return -GM_E / (2 * a * C * C) * DAY * 1e6        # microseconds a day


def height(a):
    return GM_E * (1 / R_E - 1 / a) / (C * C) * DAY * 1e6


def net(a):
    return speed(a) + height(a)


assert abs(A_GPS / 1e3 - 26562) < 1 and abs(math.sqrt(GM_E / A_GPS) - 3874) < 1
assert abs(speed(A_GPS) + 7.21) < 0.005 and abs(height(A_GPS) - 45.65) < 0.005 and abs(net(A_GPS) - 38.4) < 0.05
assert abs(net(1.5 * R_E)) < 1e-9 and abs(net(A_ISS) + 25) < 1
assert net(A_GPS) * 1e-6 * C > 11e3                  # more than 11 km of error a day

ALT = ("A graph of the gain of a clock on a circular orbit, in microseconds a day, against the radius of the orbit "
       "from 6378 to 45 000 km. A rising dashed curve for the height, positive; a dotted curve for the speed, "
       "negative, that rises toward zero; and their sum in colour, which crosses zero at 1.5 Earth radii. At the "
       "space station the sum is about minus 25. At the GPS orbit, 26 562 km, the dots are at 45.65, "
       "minus 7.21 and 38.4.")

X1, Y0, Y1 = 45.0, -35.0, 55.0


@figure("m1-12-gps-clocks", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def gps_clocks(c):
    re = R_E / 1e6
    c.view(-4, 52, Y0 - 9, Y1 + 9)
    c.region([(0, Y0), (re, Y0), (re, Y1), (0, Y1)], color="muted", k=0.85)
    c.label((re / 2, Y0), "Earth", pos="below", math=False)
    c.axes(0, X1, Y0, Y1, xlabel=r"a\ (10^3\ \mathrm{km})", ylabel=r"\text{gain}\ (\mu\mathrm{s/day})",
           xticks=(10, 20, 30, 40), yticks=(-20, 0, 20, 40), origin=(0, Y0), over=1.5)
    c.segment((0, 0), (X1, 0), color="muted", width=style.CONSTR)
    c.function(lambda x: height(x * 1e6), re, X1, n=300, color="ink", width=style.VECTOR, dash="dashed")
    c.function(lambda x: speed(x * 1e6), re, X1, n=300, color="ink", width=style.VECTOR, dash="dotted")
    c.function(lambda x: net(x * 1e6), re, X1, n=300, color="accent", width=style.CURVE)
    c.label((40, height(40e6)), r"\text{height}", pos="above")
    c.label((40, speed(40e6)), r"\text{speed}", pos="below")
    c.label((40, net(40e6)), r"\text{sum}", pos="below", color="accent")
    x0 = 1.5 * re
    c.point((x0, 0), r=2.0, color="accent")
    c.label((x0, 0), r"1.5\,R_\oplus", pos="below right", color="accent")
    for a, name in ((A_ISS, "ISS"), (A_GPS, "GPS")):
        x = a / 1e6
        c.segment((x, Y0), (x, Y1), color="muted", width=style.CONSTR, dash="dashed")
        if name == "ISS":
            c.label((x, Y1 - 4), name, pos="right", math=False, color="muted")
        else:
            c.label((x, Y1), name, pos="above", math=False, color="muted")
    xg = A_GPS / 1e6
    for f, col, pos in ((height, "ink", "above left"), (speed, "ink", "below right"), (net, "accent", "below right")):
        y = f(A_GPS)
        c.point((xg, y), r=2.0, color=col)
        c.label((xg, y), f"{y:+.2f}" if f is not net else f"{y:+.1f}", pos=pos, color=col)
    c.point((A_ISS / 1e6, net(A_ISS)), r=2.0, color="accent")
    c.label((A_ISS / 1e6, net(A_ISS)), f"{net(A_ISS):.0f}", pos="right", color="accent")
