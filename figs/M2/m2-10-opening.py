"""M2, Chapter 10, fig:dsp-opening. (a) The Kelvin wake of a duck that swims on deep water: the crests from the
stationary phase parametrisation in _m2_10a.kelvin_crest, in units of the wavelength along the track,
2 pi U^2/g. The wake fills a wedge of half-angle arcsin(1/3) = 19.47 deg (full angle 38.9 deg), for every speed U.
(b) The period T of the swell at a buoy against the time since a storm at the distance D, from D = v_g t with
v_g = g T/(4 pi) in deep water: T = 4 pi D/(g t). Computed, not measured. D = 3000 km: 20 s at 53.4 h, 14 s at 76.2 h."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

from _m2_10a import G, kelvin_crest

HALF_ANGLE = math.degrees(math.asin(1 / 3))
assert f"{HALF_ANGLE:.2f}" == "19.47" and round(2 * HALF_ANGLE) == 39


def arrival_h(T, D):
    return 4 * math.pi * D / (G * T) / 3600


assert f"{arrival_h(20, 3e6):.1f}" == "53.4" and f"{arrival_h(14, 3e6):.1f}" == "76.2"

ALT = ("Left: the wake of a duck that swims to the right on deep water. Curved crests spread behind it inside a "
       "wedge. The half-angle of the wedge is 19.47 degrees and the full angle is about 39 degrees. Right: the "
       "computed period of the swell at a buoy against the time since a storm. For a storm 3000 kilometres away, "
       "waves of period 20 seconds arrive after 53.4 hours and waves of 14 seconds after 76.2 hours. For a storm "
       "6000 kilometres away the curve is the same shape but twice as late.")


@figure("m2-10-opening", size=(FULL, 2.6), panels=2, ratios=(1.05, 1), share=False, alt=ALT)
def opening(a, b):
    # (a) the wake, in units of the wavelength along the track
    for n in range(1, 6):
        p = kelvin_crest(n)
        a.path([tuple(q) for q in p], color="accent", width=style.VECTOR)
    th = math.radians(HALF_ANGLE)
    X = -9.7
    for s in (1, -1):
        a.path([(0, 0), (X, s * math.tan(th) * -X)], color="mutedtext", width=style.CTRL, dash="dashed")
    a.path([(0, 0), (X, 0)], color="mutedtext", width=style.CONSTR, dash="dotted")

    def arc(r, f0, f1):
        return [(-r * math.cos(u), r * math.sin(u)) for u in np.linspace(f0, f1, 40)]

    a.path(arc(6.9, 0, th), color="ink", width=style.CTRL)
    a.path(arc(9.2, -th, th), color="ink", width=style.CTRL)
    a.label((-6.9 * math.cos(th / 2), 6.9 * math.sin(th / 2)), "19.47^\\circ", pos="left", gap=3)
    a.label((-9.2, 0.0), "\\approx 39^\\circ", pos="left", gap=3)
    # the duck
    a.path([(-0.35, -0.13), (0.15, -0.13), (0.3, 0.0), (0.15, 0.13), (-0.35, 0.13), (-0.45, 0.0)], closed=True,
           color="ink", width=style.CTRL, fill=tint("accent", 0.4))
    a.circle((0.22, 0.0), 0.09, color="ink", width=style.CTRL, fill=tint("accent", 0.4))
    a.arrow((0.55, 0.0), (1.45, 0.0), color="ink", label="U", pos="above")
    a.caption = "the wake of a duck"
    # (b) the period of the swell at a buoy
    f = ph.Frame(b, (30, 170), (6, 30), box=(0, 0, 6.0, 3.6))
    f.axes("t", "T", "h", "s", xticks=(40, 80, 120, 160), yticks=(10, 15, 20, 25, 30), over=0.3)
    f.curve(lambda h: 4 * math.pi * 6e6 / (G * h * 3600), 71.2, 170, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda h: 4 * math.pi * 3e6 / (G * h * 3600), 35.6, 170, color="accent")
    b.label(f(101, 11.6), "D = 3000\\ \\mathrm{km}", pos="right", color="accent")
    b.label(f(115, 23.0), "D = 6000\\ \\mathrm{km}", pos="right", color="ink")
    for T in (20, 14):
        h = arrival_h(T, 3e6)
        f.point(h, T, color="accent")
        b.path([f(h, 6), f(h, T)], color="mutedtext", width=style.CONSTR, dash="dotted")
    b.label(f(arrival_h(20, 3e6), 20), "53.4\\ \\mathrm{h}", pos="right", gap=3)
    b.label(f(arrival_h(14, 3e6), 14), "76.2\\ \\mathrm{h}", pos="above right", gap=3)
    b.caption = "swell at a buoy, computed"
