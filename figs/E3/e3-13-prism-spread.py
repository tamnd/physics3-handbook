"""E3, Chapter 13, fig:lim-prism-spread. The spread of the colours by a prism of 60 degrees (_e3_13b, _e3_02).

(a) A prism of N-BK7 with A = 60 degrees, apex up, drawn as in fig:lim-opening (side 1.6, the ray in the glass at the
height 0.42). The ray comes in at the angle of minimum deviation for the d line, theta_1 = asin(n_d sin 30 deg) =
49.32 deg, crosses the glass parallel to the base and leaves the right face. The rays of the C, d and F lines leave
at their deviations for that incidence, delta = theta_1 + theta_4 - A, with theta_2 = asin(sin theta_1/n) and
theta_4 = asin(n sin(A - theta_2)); the fan is drawn ten times wider: each ray at delta_d + 10 (delta - delta_d).
The fan from F to C is filled with the colour of each wavelength (wl_hex, 2 nm a strip), as in fig:lim-opening, and
the three rays are thin lines. The dotted lines carry the incoming ray on and the d ray back to where they meet,
on the axis of the prism, and the arc there marks delta_d = 38.65 deg.
(b) The spread delta_F - delta_C against V_d (growing to the left, as in fig:lim-abbe) for the 26 glasses, from the
Sellmeier coefficients of extract/glasses.csv. As in the text, the spread is the difference of the minimum
deviations of the two lines, dmin(n_F) - dmin(n_C) with dmin(n) = 2 asin(n sin(A/2)) - A (spread in _e3_13b).
At one incidence, that of minimum deviation for d, the C and F rays of N-BK7 differ by 0.710 deg, nearly the same,
but those of N-SF66 by 11.6 deg.
Asserted (sec. The spread of a prism): a thin prism of 10 deg turns yellow light by 5.17 deg (N-BK7) and 7.85 deg
(N-SF11) and spreads F from C by 0.081 and 0.306 deg (eq:lim-thin-spread); for N-BK7 at 60 deg theta_1 = 49.3 deg
and d delta_m/dn = 2 sin(A/2)/cos theta_1 = 1.534 rad = 87.9 deg (eq:lim-prism-dn); the spread is 0.709 deg for
N-BK7, 3.94 deg for N-SF11, 0.49 deg for N-FK51A (the least) and 9.97 deg for N-SF66 (the most), whose rays leave
at theta_4 = 83.3 deg (F) and 74.0 deg (d) at the incidence of d, nearly along the face.
"""

import math

import numpy as np

from _e3_02 import glass, unit
from _e3_13 import W, wl_hex
from _e3_13b import C_NM, D_NM, F_NM, GLASSES, dmin, n_glass, spread
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

A = 60.0


def theta4(n, t1):
    t2 = math.degrees(math.asin(math.sin(math.radians(t1)) / n))
    return math.degrees(math.asin(n * math.sin(math.radians(A - t2))))


def dev(n, t1):
    return t1 + theta4(n, t1) - A


NB = {k: float(n_glass("N-BK7", x)) for k, x in (("C", C_NM), ("d", D_NM), ("F", F_NM))}
I_D = math.degrees(math.asin(NB["d"] * math.sin(math.radians(A / 2))))
DEV = {k: dev(NB[k], I_D) for k in NB}
assert round(I_D, 2) == 49.32 and round(DEV["d"], 2) == 38.65
SP = {g: spread(g) for g in GLASSES}
assert round(SP["N-BK7"], 3) == 0.709 and round(SP["N-SF11"], 2) == 3.94
assert min(SP, key=SP.get) == "N-FK51A" and round(SP["N-FK51A"], 2) == 0.49
assert max(SP, key=SP.get) == "N-SF66" and round(SP["N-SF66"], 2) == 9.97
assert round(DEV["F"] - DEV["C"], 3) == 0.710
_n66 = {k: float(n_glass("N-SF66", x)) for k, x in (("C", C_NM), ("d", D_NM), ("F", F_NM))}
_i66 = math.degrees(math.asin(_n66["d"] / 2))
assert round(theta4(_n66["F"], _i66), 1) == 83.3 and round(dev(_n66["F"], _i66) - dev(_n66["C"], _i66), 1) == 11.6
for _g, _d, _s in (("N-BK7", 5.17, 0.081), ("N-SF11", 7.85, 0.306)):
    _x = GLASSES[_g]
    assert round((_x["nd"] - 1) * 10, 2) == _d and round((_x["nd"] - 1) * 10 / _x["Vd"], 3) == _s
_dd = 2 * math.sin(math.radians(A / 2)) / math.cos(math.radians(I_D))
assert round(I_D, 1) == 49.3 and round(_dd, 3) == 1.534 and round(math.degrees(_dd), 1) == 87.9
assert abs(dmin(NB["F"]) - DEV["F"]) < 0.002 and abs(dmin(NB["C"]) - DEV["C"]) < 0.002
GAIN = 10.0

# the prism: apex up, side S, base on y = 0 (as e3-13-opening)
S = 1.6
APEX = np.array([0.0, S * math.sqrt(3) / 2])
LEFT = np.array([-S / 2, 0.0])
RIGHT = np.array([S / 2, 0.0])
H = 0.42
EIN = LEFT + (H / APEX[1]) * (APEX - LEFT)
EOUT = RIGHT + (H / APEX[1]) * (APEX - RIGHT)
D_IN = unit(DEV["d"] / 2)
START = EIN - 1.0 * D_IN
VERT = EIN + (-EIN[0] / D_IN[0]) * D_IN                 # where the incoming ray, carried on, meets the axis x = 0
FAN = 1.5
NAMED = {"N-FK51A": "above", "N-BK7": "above", "N-SF11": "right", "N-SF66": "left"}
X0, X1 = -92.0, -8.0
VT = [90, 70, 50, 30]


def fan_dir(nm):
    return unit(DEV["d"] / 2 - (DEV["d"] + GAIN * (dev(float(n_glass("N-BK7", nm)), I_D) - DEV["d"])))


def out_dir(k):
    return fan_dir({"C": C_NM, "d": D_NM, "F": F_NM}[k])


ALT = ("Two panels. (a) A triangular glass prism of N-BK7, apex up. A ray comes from the left, crosses the glass "
       "parallel to the base and leaves the right face as a fan of colours from red to blue, blue bent the most, "
       "with the rays of the C, d and F lines drawn and labelled; the fan is drawn ten times wider than it is. "
       "Dotted lines carry the incoming ray on and the yellow ray back until they meet inside the prism, where an "
       "arc marks the deviation of the yellow ray. (b) A graph of the spread of the blue and red rays in a prism of "
       "60 degrees against the Abbe number, which grows to the left, for 26 glasses. It rises slowly from 0.49 "
       "degrees for N-FK51A at Abbe number 84 and 0.71 degrees for N-BK7, then steeply among the flint glasses, to "
       "3.94 degrees for N-SF11 and almost 10 degrees for N-SF66 at Abbe number 21.")


@figure("e3-13-prism-spread", size=(W(1.0), 2.0), panels=2, share=False, ratios=(1.0, 1.1), alt=ALT)
def prism_spread(a, b):
    glass(a, [APEX, LEFT, RIGHT])
    a.polygon([APEX, LEFT, RIGHT], color="ink", width=style.VECTOR)
    a.segment(START, EIN, color="ink", width=style.CURVE)
    a.segment(EIN, EOUT, color="ink", width=style.VECTOR)
    a.segment(VERT, VERT + 1.55 * D_IN, color="muted", width=style.CONSTR, dash="dotted")
    a.segment(VERT, EOUT, color="muted", width=style.CONSTR, dash="dotted")
    for nm in np.arange(F_NM, C_NM - 1.0, 2.0):
        a.polygon([EOUT, EOUT + FAN * fan_dir(nm), EOUT + FAN * fan_dir(min(nm + 2.0, C_NM))], color=None,
                  fill=wl_hex(nm + 1.0), layer=FILL)
    for k, pos in (("C", "above right"), ("d", "right"), ("F", "below right")):
        p = EOUT + FAN * out_dir(k)
        a.segment(EOUT, p, color="ink", width=style.CTRL)
        a.label(p, f"\\mathrm{{{k}}}", pos=pos, gap=2)
    a.angle(VERT, VERT + unit(-DEV["d"] / 2), VERT + D_IN, r"\delta_\mathrm{d}", r=16.0)

    f = ph.Frame(b, (X0, X1), (0, 10.5), box=(0.0, 0.0, 2.2, 1.6))
    f.axes("V_\\mathrm{d}", r"\delta_\mathrm{F} - \delta_\mathrm{C}\;(^\circ)", xticks=[-v for v in VT],
           xticklabels=[str(v) for v in VT], yticks=[0, 2, 4, 6, 8, 10], grid=False, over=(0.15, 0.1))
    for g, d in GLASSES.items():
        f.point(-d["Vd"], SP[g], r=1.6, color="accent" if g == "N-BK7" else "ink")
    for g, pos in NAMED.items():
        if g == "N-FK51A":      # above its dot, right of the axis and clear of the dot at V_d = 70
            b.text(f(-GLASSES[g]["Vd"] + 6.5, 0.95), g, pos="above", gap=1.0)
        else:
            b.text(f(-GLASSES[g]["Vd"], SP[g]), g, pos=pos, gap=14.0 if g == "N-BK7" else 2.5)
