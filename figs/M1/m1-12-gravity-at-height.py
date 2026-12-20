"""M1, Chapter 12, fig:gravity-at-height. The misconception mis:orbit-weightless: gravity at the station is not zero.

(a) The acceleration of free fall g = G M_E / (R_E + h)^2 against the height h above the ground, from 0 to 2000 km,
with G M_E and R_E of IAU 2015 (_m1_12). At the height of the station, 417 km, g = 8.63 m/s^2, 88 percent of the
value 9.80 m/s^2 on the ground. (b) Why the crew float: the station and the person inside it have the same
acceleration g toward the centre of the Earth, so the floor does not push on the person, F_N = 0. The velocity v
of the station is at right angles to g. The drawing is not to scale.
"""

import numpy as np
from _m1_12 import GM_E, R_E

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

H_ISS = 417.0                       # km, the height of the station in the text


def g(h_km):
    return GM_E / (R_E + 1e3 * h_km) ** 2


G0 = g(0.0)
assert abs(g(H_ISS) - 8.63) < 0.005 and abs(G0 - 9.80) < 0.005
assert abs(g(H_ISS) / G0 - 0.88) < 0.005

ALT = ("Two panels. Left: a graph of the acceleration of free fall against the height, from 0 to 2000 km. The "
       "coloured curve falls slowly from 9.80 metres per second squared on the ground; at the station, 417 km up, "
       "a dot marks 8.63, far from zero. Right: the station as a box with a person floating inside, not touching "
       "the floor. Arrows of the same length, labelled g, point down from both toward the Earth, a curved line "
       "below. An arrow v along the motion points to the side, and a label says F_N = 0.")


@figure("m1-12-gravity-at-height", size=(FULL, 2.4), panels=2, share=False, ratios=(1.25, 1), aspect="auto", alt=ALT)
def gravity_at_height(pa, pb):
    f = ph.Frame(pa, (0, 2000), (0, 10))
    f.axes("h", r"g", "km", r"m/s^2", xticks=(0, 500, 1000, 1500, 2000), yticks=(0, 2, 4, 6, 8, 10),
           over=(80, 0.4))
    f.curve(lambda h: G0, 0, 2000, color="muted", width=style.CONSTR, dash="dashed")
    f.curve(g, 0, 2000, color="accent", width=style.CURVE)
    gi = g(H_ISS)
    pa.segment(f(H_ISS, 0), f(H_ISS, gi), color="muted", width=style.CONSTR, dash="dotted")
    f.point(H_ISS, gi, r=2.4, color="accent")
    pa.label(f(H_ISS, gi), r"8.63\ \mathrm{m/s^2}", pos="above right")
    pa.label(f(1500, G0), r"9.80\ \mathrm{m/s^2}", pos="above")
    pa.text(f(H_ISS, 1.0), "station", pos="right")
    pa.caption = "gravity against height"

    # (b) the station and the crew, in arbitrary units
    pb.view(-1.3, 1.6, -1.75, 1.05)
    pb.rounded_rect(-1.0, -0.45, 1.0, 0.75, 0.12, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    ph.person(pb, (-0.35, -0.12), h=0.65, arm=20, lean=0.05)
    pb.label((-0.97, -0.45), r"F_N = 0", pos="above right")
    pb.arrow((0.65, 0.15), (0.65, -1.05), color="ink", width=ph.FORCE, label=r"\mathbf{g}", pos="right", at=0.8)
    pb.arrow((-0.35, 0.19), (-0.35, -1.01), color="ink", width=ph.FORCE, label=r"\mathbf{g}", pos="left", at=0.8)
    pb.arrow((1.0, 0.45), (1.55, 0.45), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="above")
    x = np.linspace(-1.25, 1.55, 60)
    pb.path(np.column_stack([x, -1.3 - 0.05 * x * x]), color="ink", width=style.CURVE)
    pb.text((0.15, -1.4), "Earth", pos="below")
    pb.caption = "falling together"
