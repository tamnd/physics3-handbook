"""F4, Chapter 3, fig:ftr-laser-pulse. A pulse of 10 fs at 800 nm and its spectrum.

(a) The field e^(-t^2/2 sigma^2) cos(omega_0 t) of a Gaussian pulse whose intensity has the full width at half maximum
10 fs, so sigma = 5/sqrt(ln 2) fs = 6.006 fs, at lambda_0 = 800 nm, omega_0 = 2 pi c/lambda_0 (accent), with its
envelope +-e^(-t^2/2 sigma^2) (dashed), against t from -20 fs to 20 fs. (b) Its spectrum
|f~|^2 proportional to e^(-sigma^2 (omega - omega_0)^2), divided by its peak, against the wavelength
lambda = 2 pi c/omega from 650 nm to 1000 nm (accent); it is 1/2 at 755.5 nm and 850.0 nm (dots, asserted), 756 and
850 to three figures, and nu_0 = 374.74 THz with Delta nu_1/2 = 44.13 THz (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C = 299792458.0
SIG = 5e-15 / math.sqrt(math.log(2))
NU0 = C / 800e-9
W0 = 2 * math.pi * NU0
DNU = 2 * math.sqrt(math.log(2)) / (2 * math.pi * SIG)
assert round(SIG * 1e15, 3) == 6.006 and round(NU0 / 1e12, 2) == 374.74 and round(DNU / 1e12, 2) == 44.13
LAM_HALF = [C / (NU0 + s * DNU / 2) * 1e9 for s in (1, -1)]
assert [round(x, 1) for x in LAM_HALF] == [755.5, 850.0]


def spec(lam_nm):
    w = 2 * math.pi * C / (np.asarray(lam_nm, float) * 1e-9)
    return np.exp(-SIG * SIG * (w - W0) ** 2)


assert all(abs(spec(np.array([x]))[0] - 0.5) < 1e-9 for x in LAM_HALF)

ALT = ("(a) A coloured wave of about fifteen fast oscillations against the time from minus 20 to 20 femtoseconds, "
       "tallest in the middle, inside a dashed bell-shaped envelope and its mirror. (b) A single peak against the "
       "wavelength from 650 to 1000 nanometres, with its top at 800 nanometres and dots at half height near 756 and "
       "850 nanometres.")


@figure("f4-03-laser-pulse", size=(FULL, 1.9), panels=2, ratios=(1.2, 1.0), share=False, alt=ALT)
def laser_pulse(a, b):
    f = ph.Frame(a, (-20, 20), (-1.1, 1.1), box=(0, 0, 2.9, 1.6))
    f.axes("t", "", "fs", "", xticks=[-20, -10, 0, 10, 20], yticks=[-1, 0, 1], grid=False, xat=-1.1)
    a.path([f(-20, 0.0), f(20, 0.0)], color="muted", width=style.GRID)
    t = np.linspace(-20, 20, 2001)
    env = np.exp(-(t * 1e-15) ** 2 / (2 * SIG * SIG))
    for s in (1, -1):
        f.curve((t, s * env), color="ink", width=style.CTRL, dash="dashed")
    f.curve((t, env * np.cos(W0 * t * 1e-15)), color="accent", width=style.CURVE)
    a.caption = "the field"

    g = ph.Frame(b, (650, 1000), (0, 1.1), box=(0, 0, 2.4, 1.6))
    g.axes("\\lambda", "", "nm", "", xticks=[700, 800, 900, 1000], yticks=[0, 0.5, 1], grid=False)
    lam = np.linspace(650, 1000, 701)
    g.curve((lam, spec(lam)), color="accent", width=style.CURVE)
    for x in LAM_HALF:
        g.point(x, 0.5, r=1.8)
    b.caption = "the spectrum"
