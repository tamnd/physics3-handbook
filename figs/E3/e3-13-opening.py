"""E3, Chapter 13, fig:lim-opening. Three faces of light in the glass N-BK7, computed from the SCHOTT data (_e3_13).

(a) A prism of N-BK7 with an apex angle of 60 degrees, apex up, in the units of the drawing (side 1.6). A white ray
from the left meets the left face at the angle of minimum deviation for the d line, 587.56 nm,
i_d = asin(n_d sin 30 deg) = 49.32 deg, and crosses the glass parallel to the base. Each wavelength from 400 to 700 nm
leaves the right face at its own deviation for that same incidence, delta(lambda) = i + theta_4 - A with
theta_2 = asin(sin i/n), theta_4 = asin(n sin(A - theta_2)). Asserted: delta(486.13 nm) = 39.14 deg and
delta(656.27 nm) = 38.43 deg (the minimum deviations of F and C round to the same), delta_d = 38.65 deg.
The fan is drawn five times wider: each ray leaves at delta_d + 5 (delta - delta_d), from one point of the right
face. The fan is filled with the colour of each wavelength (wl_hex), 2 nm a strip; the rays of 486 and 656 nm are
drawn and labelled.
(b) n of N-BK7 from 300 to 1000 nm (the formula of SCHOTT). Asserted: n(300 nm) = 1.5528, n(1000 nm) = 1.5075.
(c) The internal transmittance of 10 mm of N-BK7, exp(-4 pi k d/lambda), from 300 to 500 nm, with k of the SCHOTT
table interpolated in log k (bk7_T). Asserted: 0.302 at 300 nm, 0.877 at 330 nm and more than 0.96 above 350 nm.
"""

import math

import numpy as np

from _e3_02 import glass, unit
from _e3_13 import W, bk7_T, n_bk7, wl_hex
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

A = 60.0
N_D = float(n_bk7(587.56))
I_D = math.degrees(math.asin(N_D * math.sin(math.radians(A / 2))))


def deviation(nm, i=I_D):
    n = float(n_bk7(nm))
    t2 = math.degrees(math.asin(math.sin(math.radians(i)) / n))
    t4 = math.degrees(math.asin(n * math.sin(math.radians(A - t2))))
    return i + t4 - A


DEV_D = deviation(587.56)
assert round(I_D, 2) == 49.32 and round(DEV_D, 2) == 38.65
assert round(deviation(486.13), 2) == 39.14 and round(deviation(656.27), 2) == 38.43
for _nm, _d in ((486.13, 39.14), (656.27, 38.43)):
    _n = float(n_bk7(_nm))
    assert round(2 * math.degrees(math.asin(_n * 0.5)) - A, 2) == _d
assert round(float(n_bk7(300)), 4) == 1.5528 and round(float(n_bk7(1000)), 4) == 1.5075
assert round(float(bk7_T(300, 10)), 3) == 0.302 and round(float(bk7_T(330, 10)), 3) == 0.877
assert float(bk7_T(350, 10)) > 0.96
GAIN = 5.0

# the prism: apex up, side S, base on y = 0
S = 1.6
APEX = np.array([0.0, S * math.sqrt(3) / 2])
LEFT = np.array([-S / 2, 0.0])
RIGHT = np.array([S / 2, 0.0])
H = 0.42                                            # the height of the ray in the glass
EIN = LEFT + (H / APEX[1]) * (APEX - LEFT)
EOUT = RIGHT + (H / APEX[1]) * (APEX - RIGHT)
D_IN = unit(DEV_D / 2)                              # the white ray rises by delta_d/2
START = EIN - 1.1 * D_IN
FAN = 1.25                                          # the length of the rays that leave


def out_dir(nm):
    d = DEV_D + GAIN * (deviation(nm) - DEV_D)
    return unit(DEV_D / 2 - d)


BOX = (0.0, 0.0, 2.2, 1.45)

ALT = ("Three panels about the glass N-BK7. (a) A triangular glass prism, apex up. A white ray comes from the left, "
       "crosses the glass parallel to the base and leaves the right face as a fan of colours, violet bent the most "
       "and red the least; the rays of 486 and 656 nanometres are marked, and the fan is drawn five times wider "
       "than it is. (b) A graph of the index of the glass against the wavelength from 300 to 1000 nanometres: it "
       "falls from about 1.553 to about 1.507, steeply at the short wavelengths and slowly at the long ones. (c) A "
       "graph of the share of the light that 10 millimetres of the glass passes, from 300 to 500 nanometres: nearly "
       "1 above 350 nanometres, falling fast below about 330 nanometres to 0.3 at 300 nanometres.")


@figure("e3-13-opening", size=(W(1.0), 1.75), panels=3, share=False, ratios=(1.15, 1.0, 1.0), alt=ALT)
def opening(a, b, c):
    # (a) the prism and the fan
    glass(a, [APEX, LEFT, RIGHT])
    a.polygon([APEX, LEFT, RIGHT], color="ink", width=style.VECTOR)
    a.segment(START, EIN, color="ink", width=style.CURVE)
    a.segment(EIN, EOUT, color="ink", width=style.VECTOR)
    a.text(START, "white light", pos="below", gap=3)
    nms = np.arange(400.0, 700.0, 2.0)
    for nm in nms:
        p = EOUT + FAN * out_dir(nm)
        q = EOUT + FAN * out_dir(nm + 2.0)
        a.polygon([EOUT, p, q], color=None, fill=wl_hex(nm + 1.0), layer=FILL)
    for nm, pos in ((486.13, "below right"), (656.27, "above right")):
        p = EOUT + FAN * out_dir(nm)
        a.segment(EOUT, p, color="ink", width=style.CTRL)
        a.text(p, f"{round(nm)} nm", pos=pos, gap=1)
    # (b) the index
    f = ph.Frame(b, (300, 1000), (1.50, 1.56), box=BOX)
    f.axes(r"\lambda", "n", "nm", xticks=[300, 500, 700, 900], yticks=[1.50, 1.52, 1.54, 1.56],
           yticklabels=["1.50", "1.52", "1.54", "1.56"], grid=False, over=(0.12, 0.1))
    xs = np.linspace(300, 1000, 701)
    f.curve((xs, n_bk7(xs)), color="accent", width=style.CURVE)
    # (c) the transmittance of 10 mm
    g = ph.Frame(c, (300, 500), (0, 1.0), box=BOX)
    g.axes(r"\lambda", "T", "nm", xticks=[300, 350, 400, 450, 500], yticks=[0, 0.5, 1], grid=False,
           over=(0.12, 0.1))
    xs = np.linspace(300, 500, 401)
    g.curve((xs, bk7_T(xs, 10)), color="accent", width=style.CURVE)
