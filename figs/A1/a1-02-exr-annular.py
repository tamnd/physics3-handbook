"""A1, Chapter 2, fig:ems-exr-annular. The annular eclipse of 6 February 2027 at its middle, seen from the point of
the Earth right under the Moon: the dark disc of the Moon in the middle of the disc of the Sun, both drawn to scale
in minutes of arc, with their angular diameters marked by symbols (@exr:ems-total-or-annular).

The numbers are those of the exercise: on 6 February 2027 at 16:00 UT the Moon is 402700 km from the centre of the
Earth and the Sun is at 0.98614 au (Horizons). The point under the Moon is one mean radius of the Earth nearer, so
the Moon covers 2 asin(1737.4 / 396329) = 30.14 arcminutes and the Sun 2 asin(695700 / 147524000) = 32.42 arcminutes.
The program checks them and the covered fraction of the area, 0.86. The figure gives no numbers, since the exercise
asks for them.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import HALF, figure, style, tint

D_MOON = 402700.0 - k.R_E                       # km, from the point under the Moon
D_SUN = 0.98614 * k.AU
TH_M = 60 * k.ang_diam(2 * k.R_M, D_MOON)       # arcminutes
TH_S = 60 * k.ang_diam(2 * k.R_SUN, D_SUN)
assert round(D_MOON, -2) == 396300 and round(TH_M, 2) == 30.14 and round(TH_S, 2) == 32.42
assert round((TH_M / TH_S) ** 2, 2) == 0.86
RM, RS = TH_M / 2, TH_S / 2

ALT = ("The annular eclipse of 6 February 2027 at its middle, seen from the point of the Earth right under the "
       "Moon, drawn to scale. A dark disc, the Moon, sits in the middle of the bright disc of the Sun and leaves "
       "a thin bright ring all round. A double arrow above marks the angular diameter of the Moon, theta M, and "
       "one below the angular diameter of the Sun, theta Sun, a little larger.")


@figure("a1-02-exr-annular", size=(HALF, 2.4), alt=ALT)
def exr_annular(c):
    c.circle((0, 0), RS, color="accent", width=style.VECTOR, fill="accent")
    c.circle((0, 0), RM, color=None, fill=tint("ink", 0.25))
    c.text((0, 0), "Moon", pos="center", color="white")
    a = math.radians(40)
    p = np.array([math.cos(a), math.sin(a)]) * (RM + RS) / 2
    q = p + (4.5, 4.5)
    c.segment(p, q, color="ink", width=0.4)
    c.text(q, "Sun", pos="above right", gap=1)
    for r, y, lab, side in ((RM, RS + 3.0, r"\theta_M", "above"), (RS, -RS - 3.0, r"\theta_\odot", "below")):
        s = 1 if y > 0 else -1
        for x in (-r, r):
            c.segment((x, 0.0), (x, y + s * 1.0), color="muted", width=style.CONSTR)
        c.path([(-r, y), (r, y)], color="ink", width=0.6, arrow="<->")
        c.label((0, y), lab, pos=side, gap=2)
