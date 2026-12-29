"""E3, Chapter 13, fig:lim-response. The steady swing of a bound electron, eq:lim-steady, for gamma = 0.1 omega_0.

Against w = omega/omega_0 from 0 to 2:
(a) the amplitude in units of the static stretch e E_0/k_s, 1/sqrt((1 - w^2)^2 + (0.1 w)^2), which tops 10 near w = 1
(asserted: the top is 10.01 at w = 0.9975);
(b) the lag of the motion behind the force -eE, phi = atan2(0.1 w, 1 - w^2) in degrees: 0 far below, 90 at w = 1,
towards 180 far above.
In both, a tinted band marks the visible light from 700 nm to 400 nm for a resonance at 97.5 nm (N-BK7, ex:lim-bk7-
resonance): w from 97.5/700 = 0.139 to 97.5/400 = 0.244 (asserted), with the word "visible". Asserted there: the
amplitude is 1.02 to 1.06 (2 to 6 percent above the static stretch), and the lag is less than 2 degrees.
A dashed line marks w = 1.
"""

import math

import numpy as np

from _e3_13 import W
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

G = 0.1
L0 = 97.5
V0, V1 = L0 / 700, L0 / 400


def amp(w):
    w = np.asarray(w, float)
    return 1 / np.sqrt((1 - w ** 2) ** 2 + (G * w) ** 2)


def lag(w):
    w = np.asarray(w, float)
    return np.degrees(np.arctan2(G * w, 1 - w ** 2))


WS = np.linspace(0, 2, 4001)
_k = int(amp(WS).argmax())
assert round(float(amp(WS)[_k]), 2) == 10.01 and abs(float(WS[_k]) - 0.9975) < 1e-9
assert round(V0, 3) == 0.139 and round(V1, 3) == 0.244
assert round(float(amp(V0)), 2) == 1.02 and round(float(amp(V1)), 2) == 1.06 and float(lag(V1)) < 2
assert abs(float(lag(1.0)) - 90) < 1e-9
BOX = (0.0, 0.0, 4.4, 1.15)

ALT = ("Two graphs against the frequency of the light over the natural frequency, from 0 to 2. (a) The amplitude "
       "of the electron in units of its static stretch: about 1 at low frequency, rising to a sharp peak of 10 at "
       "the resonance, then falling towards 0. (b) The lag of the motion behind the force: near 0 degrees at low "
       "frequency, 90 degrees at the resonance, and close to 180 degrees above it. A tinted band near 0.14 to 0.24 "
       "marks visible light for a glass whose resonance lies at 97.5 nanometres; there the amplitude is only a few "
       "percent above 1 and the lag is under 2 degrees.")


def band(c, f, top):
    c.polygon([f(V0, 0), f(V1, 0), f(V1, top), f(V0, top)], color=None, fill="accent!20", layer=FILL)
    c.text(f(V1, 0.6 * top), "visible", pos="right", gap=2)


@figure("e3-13-response", size=(W(0.85), 2.9), panels=2, cols=1, share=False, alt=ALT)
def response(a, b):
    f = ph.Frame(a, (0, 2), (0, 11), box=BOX)
    f.axes(r"\omega/\omega_0", r"|\tilde{x}|\,k_\mathrm{s}/(eE_0)", xticks=[0, 0.5, 1, 1.5, 2],
           yticks=[0, 5, 10], grid=False, over=(0.15, 0.1))
    band(a, f, 9.0)
    a.segment(f(1, 0), f(1, 11), color="muted", width=style.CTRL, dash="dashed")
    f.curve((WS, amp(WS)), color="accent", width=style.CURVE)
    g = ph.Frame(b, (0, 2), (0, 180), box=BOX)
    g.axes(r"\omega/\omega_0", r"\phi", "", r"^\circ", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 90, 180],
           grid=False, over=(0.15, 0.1))
    band(b, g, 150.0)
    b.segment(g(1, 0), g(1, 180), color="muted", width=style.CTRL, dash="dashed")
    g.curve((WS, lag(WS)), color="accent", width=style.CURVE)
