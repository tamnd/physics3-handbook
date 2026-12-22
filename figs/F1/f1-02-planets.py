"""F1, Chapter 2, fig:oom-planets. The mass against the radius of the Sun, the eight planets, Pluto, the Moon, the four
large moons of Jupiter and Titan on log axes, from data/F1/nasa-planets, with the lines M = 4/3 pi rho R^3 of the
densities 1000 and 5000 kg/m^3, each of slope 3.
"""

import math

from phb.figlib import WIDE, figure

from _f1_01 import Frame, log_ticks
from _f1_02 import BODIES

XR, YR = (10**5.5, 10**9.5), (10**21.5, 1e31)   # radius in m, mass in kg
# The lines have the slope of about 1 on the page, so a name goes above left of a dot near the upper line and below
# right of a dot near the lower line, far enough off the dot to clear the line (gap in pt).
POS = {"Sun": ("below right", 3), "Jupiter": ("below right", 3), "Saturn": ("below right", 3),
       "Uranus": ("below right", 3), "Neptune": ("above left", 6), "Earth": ("above left", 3),
       "Venus": ("left", 4), "Mars": ("above left", 7), "Mercury": ("above left", 3), "Moon": ("above left", 3),
       "Pluto": ("below right", 3), "Ganymede": ("below right", 4)}
assert all(XR[0] < r < XR[1] and YR[0] < m < YR[1] for _, m, r, *_ in BODIES.values())


def line_mass(rho, r):
    return 4 / 3 * math.pi * rho * r**3


ALT = ("A graph on log axes: the mass in kilograms up, with numbers from 10 to the 22 to 10 to the 31, against the "
       "radius in metres across, with numbers from 10 to the 6 to 10 to the 9. Two parallel dashed lines rise from lower left to upper right, three "
       "decades of mass for each decade of radius; the upper is marked 5000 kg/m³ and the lower 1000 kg/m³. Sixteen "
       "dots: the Sun at the top right, near the lower line; Jupiter, Saturn, Uranus and Neptune in the middle, near "
       "the lower line; the Earth, Venus, Mars and Mercury near the upper line; and the Moon, Pluto and the moons of "
       "Jupiter and Saturn at the lower left, between the lines. Twelve of the dots carry names.")


@figure("f1-02-planets", size=(WIDE, 3.3), alt=ALT)
def planets(c):
    f = Frame(c, XR, YR, (0, 0, 3.5, 2.75), logx=True, logy=True)
    xt, xl = log_ticks(6, 9)
    yt, yl = log_ticks(22, 31)
    f.axes(xlabel="radius (m)", ylabel="mass (kg)", xticks=xt, yticks=yt[::3], xticklabels=xl,
           yticklabels=yl[::3])
    for k in range(22, 32):
        if (k - 22) % 3:
            c.tick(f(XR[0], 10.0**k), (1, 0), length=3, color="muted")
    for rho, where in ((1000, 1.8e8), (5000, 3e7)):
        r0 = (YR[0] / (4 / 3 * math.pi * rho)) ** (1 / 3)
        r1 = min(XR[1], (YR[1] / (4 / 3 * math.pi * rho)) ** (1 / 3))
        c.path([f(max(r0, XR[0]), line_mass(rho, max(r0, XR[0]))), f(r1, line_mass(rho, r1))], color="accent",
               width=0.8, dash="dashed")
        c.text(f(where, line_mass(rho, where)), f"{rho} kg/m³", pos="above left" if rho == 5000 else "below right",
               color="accent")
    for name, (_, m, r, *_) in BODIES.items():
        f.mark(r, m, color="ink", r=1.8)
        if name in POS:
            c.text(f(r, m), name, pos=POS[name][0], gap=POS[name][1])
