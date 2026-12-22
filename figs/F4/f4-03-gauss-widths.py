"""F4, Chapter 3, fig:ftr-gauss-widths. Three Gaussian pulses, their spectra and their rms widths.

(a) The pulses e^(-t^2/2 sigma^2) with sigma = 0.5 (accent), 1 (ink) and 2 (dashed), in units of a time t_1,
against t/t_1 from -5 to 5. (b) Their transforms divided by sqrt(2 pi) t_1, sigma e^(-sigma^2 omega^2/2), against
omega t_1 from -5 to 5: peaks 0.5, 1 and 2. Below the axis in each panel, a bar for each pulse in its own style marks
+-Delta t = +-sigma/sqrt 2 and +-Delta omega = +-1/(sigma sqrt 2): 0.354, 0.707, 1.414 and 1.414, 0.707, 0.354
(asserted against sums of eq:ftr-rms-widths), so Delta t Delta omega = 0.5 for each.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SIGMAS = (0.5, 1.0, 2.0)
STY = (("accent", "solid"), ("ink", "solid"), ("ink", "dashed"))
X = np.linspace(-40, 40, 80001)


def rms(x, w):
    return math.sqrt(float(np.trapezoid(x * x * w, x) / np.trapezoid(w, x)))


DT, DW = [], []
for s in SIGMAS:
    DT.append(rms(X, np.exp(-X * X / s ** 2)))
    DW.append(rms(X, np.exp(-s * s * X * X)))
assert [round(v, 3) for v in DT] == [0.354, 0.707, 1.414]
assert [round(v, 3) for v in DW] == [1.414, 0.707, 0.354]
assert all(abs(a * b - 0.5) < 1e-6 for a, b in zip(DT, DW))

ALT = ("(a) Three bell-shaped pulses of height 1: a narrow coloured one, a dark one and a wide dashed one. Below "
       "the axis three horizontal bars of growing length mark their widths. (b) Their spectra: the narrow pulse has "
       "a low wide spectrum of height one half, the dark one a spectrum of height 1, and the wide pulse a tall "
       "narrow spectrum of height 2. Bars below the axis mark the widths, now in the reverse order of length.")


def bars(f, c, widths):
    for k, (w, (col, dash)) in enumerate(zip(widths, STY)):
        y = -0.25 - 0.18 * k
        c.path([f(-w, y), f(w, y)], color=col, width=style.CURVE, dash=dash)


@figure("f4-03-gauss-widths", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def gauss_widths(a, b):
    f = ph.Frame(a, (-5, 5), (-0.8, 1.1), box=(0, 0, 2.6, 1.8))
    f.axes("t/t_1", "", xticks=[-4, -2, 0, 2, 4], yticks=[0, 0.5, 1], grid=False, xat=0.0)
    t = np.linspace(-5, 5, 1001)
    for s, (col, dash) in zip(SIGMAS, STY):
        f.curve((t, np.exp(-t * t / (2 * s * s))), color=col, width=style.CURVE, dash=dash)
    bars(f, a, DT)
    a.caption = "the pulses"

    g = ph.Frame(b, (-5, 5), (-1.6, 2.2), box=(0, 0, 2.6, 1.8))
    g.axes("\\omega t_1", "", xticks=[-4, -2, 0, 2, 4], yticks=[0, 1, 2], grid=False, xat=0.0)
    for s, (col, dash) in zip(SIGMAS, STY):
        g.curve((t, s * np.exp(-s * s * t * t / 2)), color=col, width=style.CURVE, dash=dash)
    for k, (w, (col, dash)) in enumerate(zip(DW, STY)):
        y = -0.5 - 0.36 * k
        b.path([g(-w, y), g(w, y)], color=col, width=style.CURVE, dash=dash)
    b.caption = "their transforms"
