"""A1, Chapter 10, fig:mwy-exr-hi (exr:mwy-hi-edges). Three model spectra of the 21 cm line, toward the galactic
longitudes 20, 45 and 60 degrees, from which the problem reads the terminal velocities.

A model, not measurements. The gas fills the disk evenly out to R = 16 kpc and goes around on circles with the
circular speed v_c(R) = 230 km/s (1 - exp(-R / 1.5 kpc)), which rises in the middle and is flat farther out. The gas at
the distance s from the Sun has the radial velocity of eq:mwy-radial-velocity, v_r = R0 sin l (v_c(R) / R - V0 / R0),
with R0 = 8.2 kpc and V0 = 230 km/s (the model speed at R0 is 228 km/s, but the reader takes V0). Each bit of gas gives
a line of width (sigma) 3 km/s. The sum over s (steps of 5 pc out to 25 kpc) is the spectrum, scaled to its highest
point. Each spectrum ends where it falls to half of its last peak, within 3 km/s of the terminal velocity
v_t = v_c(R0 sin l) - V0 sin l: 116, 63 and 29 km/s, which give v_c = 195, 226 and 228 km/s at R = 2.8, 5.8 and 7.1 kpc.
"""

import math

import numpy as np

from _a1_10 import R0, V0
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LONGS = (20, 45, 60)
S = np.linspace(0.0, 25.0, 5001)
VS = np.linspace(-60.0, 180.0, 481)
SIG = 3.0


def vc(r):
    return V0 * (1 - np.exp(-r / 1.5))


def spectrum(l_deg: float) -> np.ndarray:
    lr = math.radians(l_deg)
    x, y = -S * math.sin(lr), -R0 + S * math.cos(lr)
    r = np.hypot(x, y)
    gas = (r <= 16.0).astype(float)
    vr = R0 * math.sin(lr) * (vc(r) / r - V0 / R0)
    t = np.array([np.sum(gas * np.exp(-0.5 * ((v - vr) / SIG) ** 2)) for v in VS])
    return t / t.max()


def terminal(l_deg: float) -> float:
    lr = math.radians(l_deg)
    return float(vc(R0 * math.sin(lr)) - V0 * math.sin(lr))


def half_edge(t: np.ndarray) -> float:
    """The velocity at which the spectrum, past its last peak, falls to half of that peak."""
    i = max(k for k in range(1, len(VS) - 1) if t[k] >= t[k - 1] and t[k] >= t[k + 1] and t[k] > 0.2)
    j = next(k for k in range(i, len(VS)) if t[k] < 0.5 * t[i])
    return float(VS[j])


SPECTRA = {l: spectrum(l) for l in LONGS}
VT = {l: terminal(l) for l in LONGS}
assert [round(VT[l]) for l in LONGS] == [116, 63, 29], VT
assert all(abs(half_edge(SPECTRA[l]) - VT[l]) < 3.0 for l in LONGS), {l: half_edge(SPECTRA[l]) for l in LONGS}
assert [round(round(VT[l]) + V0 * math.sin(math.radians(l))) for l in LONGS] == [195, 226, 228]

ALT = ("Three model spectra of the 21 centimetre line, one above the other, for galactic longitudes 20, 45 and 60 "
       "degrees, against the radial velocity from minus 60 to 180 kilometres per second, with grid lines every 20 "
       "kilometres per second. Each spectrum rises to a last peak and then falls steeply to zero: near 116 "
       "kilometres per second for 20 degrees, near 63 for 45 degrees and near 29 for 60 degrees.")

H = 0.62     # the height of each panel (in)
GAP = 0.16


@figure("a1-10-exr-hi", size=(WIDE, 2.75), aspect="auto", alt=ALT)
def exr_hi(c):
    for k, l in enumerate(LONGS):
        y0 = (len(LONGS) - 1 - k) * (H + GAP)
        f = ph.Frame(c, (-60, 180), (0, 1.1), box=(0.0, y0, 3.7, y0 + H))
        last = k == len(LONGS) - 1
        xt = list(range(-60, 181, 20))
        f.axes("v_\\mathrm{r}" if last else "", "", r"\mathrm{km/s}" if last else "", "", xticks=xt,
               xticklabels=[str(v) if last and v % 40 == 20 else "" for v in xt], yticks=[], grid=True,
               over=(0.1, 0.1))
        f.curve((VS, SPECTRA[l]), color="ink", width=style.CURVE)
        c.label(f(180, 0.8), f"l = {l}^\\circ", pos="left", gap=2, size="small")
