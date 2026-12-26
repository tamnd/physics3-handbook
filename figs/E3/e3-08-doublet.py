"""E3, Chapter 8, fig:coh-doublet. The fringes of the sodium doublet in a Michelson, two equal lines at 588.995 nm and
589.592 nm (air wavelengths, as the text uses them): sigma_1 = 1/lambda_1 = 16978.07 cm^-1, sigma_2 = 16960.88 cm^-1,
Delta sigma = 17.19 cm^-1, sigma_bar = 16969.48 cm^-1 (asserted). By eq:coh-doublet, with x the path difference,

    I / (2 I_1) = 1 + cos(pi Delta sigma x) cos(2 pi sigma_bar x).

(a) x from 0 to 1.5 mm. The fringes are 0.589 um apart, about 2500 of them, too close to draw, so the band between
the envelopes 1 - |cos(pi Delta sigma x)| and 1 + |cos(pi Delta sigma x)| is shaded (with the envelopes as lines).
The zeros of the visibility, x = (k + 1/2) / Delta sigma, fall at 0.291, 0.873 and 1.454 mm (asserted), marked by
dotted lines; one beat, 1 / Delta sigma = 0.582 mm, holds sigma_bar / Delta sigma = 987 fringes (asserted). A small
rectangle marks the window of (b).

(b) x from 0.281 to 0.301 mm, around the first zero at 0.2908 mm: the fringes drawn one by one (0.002 cm times
sigma_bar = 33.9 fringes, asserted), from 6000 points, with the envelopes dashed. Near the zero the visibility is
small, 0.053 and 0.055 at the ends of the window (asserted), so the vertical axis runs only from 0.93 to 1.07.
The fringes shrink to nothing at the zero and grow again on the other side.
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM1, LAM2 = 588.995e-7, 589.592e-7         # cm
S1, S2 = 1 / LAM1, 1 / LAM2                  # cm^-1
DS, SB = S1 - S2, (S1 + S2) / 2
X0 = 1 / (2 * DS)                            # cm, the first zero
ZEROS = [(k + 0.5) / DS * 10 for k in range(3)]   # mm

assert (round(S1, 2), round(S2, 2), round(DS, 2), round(SB, 2)) == (16978.07, 16960.88, 17.19, 16969.48)
assert round(X0 * 10, 4) == 0.2908 and [round(z, 3) for z in ZEROS] == [0.291, 0.873, 1.454]
assert round(10 / DS, 3) == 0.582 and round(SB / DS) == 987
XA, XB = 0.281, 0.301                        # mm, the window of (b)
assert round((XB - XA) / 10 * SB, 1) == 33.9


def irr(xmm):
    x = np.asarray(xmm, float) / 10
    return 1 + np.cos(math.pi * DS * x) * np.cos(2 * math.pi * SB * x)


def env(xmm):
    return np.abs(np.cos(math.pi * DS * np.asarray(xmm, float) / 10))


assert round(float(env(XA)), 3) == 0.053 and round(float(env(XB)), 3) == 0.055
assert abs(float(env(ZEROS[0]))) < 1e-12 and abs(float(irr(ZEROS[0])) - 1) < 1e-12

ALT = ("Two graphs of the irradiance over 2 I 1, from 0 to 2, against the path difference. (a) From 0 to 1.5 "
       "millimetres the fringes are too close to draw, so a shaded band between two envelope curves shows their "
       "range. The band is full, from 0 to 2, at 0, then pinches to the single value 1 at 0.291 millimetre, opens "
       "again, pinches at 0.873 and again at 1.454 millimetres, marked by dotted lines. A small rectangle marks the "
       "first pinch. (b) A close view from 0.281 to 0.301 millimetre, around the first zero, with the vertical axis "
       "from 0.93 to 1.07: about 34 fringes drawn one by one. Their swing is about 0.05 at both ends; it shrinks to "
       "nothing at 0.291 millimetre and grows again beyond it. Dashed envelope curves bound them.")


@figure("e3-08-doublet", size=(W(1.0), 3.3), panels=2, cols=1, share=False, alt=ALT)
def doublet(a, b):
    # ------------------------------------------------------------------------------------- (a) the beats
    f = ph.Frame(a, (0, 1.5), (0, 2), box=(0, 0, 5.4, 1.5))
    f.axes(r"x\;(\mathrm{mm})", r"I/2I_1", xticks=[0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5], yticks=[0, 1, 2],
           grid=False)
    xs = np.linspace(0, 1.5, 1501)
    e = env(xs)
    band = list(f.pts(xs, 1 + e)) + list(f.pts(xs[::-1], (1 - e)[::-1]))
    a.region(band, color="accent", k=0.6)
    f.curve((xs, 1 + e), color="accent", width=style.VECTOR)
    f.curve((xs, 1 - e), color="accent", width=style.VECTOR)
    for z in ZEROS:
        a.segment(f(z, 0), f(z, 2.0), color="muted", width=style.CONSTR, dash="dotted")
        a.label(f(z, 2.0), f"{z:.3f}", pos="above", size="footnotesize", gap=2, tick=True)
    # the window of (b)
    a.polygon([f(XA - 0.004, 0.8), f(XB + 0.004, 0.8), f(XB + 0.004, 1.2), f(XA - 0.004, 1.2)], color="ink",
              width=style.CTRL)
    a.caption = r"over $1.5\ \mathrm{mm}$"
    # ------------------------------------------------------------------------------------- (b) near the first zero
    g = ph.Frame(b, (XA, XB), (0.93, 1.07), box=(0, 0, 5.4, 1.2))
    g.axes(r"x\;(\mathrm{mm})", r"I/2I_1", xticks=[0.281, 0.286, 0.291, 0.296, 0.301], yticks=[0.95, 1, 1.05],
           grid=False)
    xs = np.linspace(XA, XB, 6001)
    g.curve((xs, 1 + env(xs)), color="muted", width=style.CTRL, dash="dashed")
    g.curve((xs, 1 - env(xs)), color="muted", width=style.CTRL, dash="dashed")
    g.curve((xs, irr(xs)), color="accent", width=style.VECTOR)
    b.caption = r"near the first zero, $0.291\ \mathrm{mm}$"
