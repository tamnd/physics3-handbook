"""E3, Chapter 13, fig:lim-scatter. The scattering cross-section of a bound electron, eq:lim-scatter, over sigma_T,
with gamma = 0.05 omega_0 (sigma of _e3_13c).

(a) log10(sigma/sigma_T) from -6 to 3 against log10(omega/omega_0) from -1.5 to 1: the curve (the accent), the law of
Rayleigh (omega/omega_0)^4 (dashed, ink, up to where it leaves the top) and the law of Thomson, sigma = sigma_T (a thin
line). The top of the curve is 400 sigma_T (1/gamma^2, asserted). A tinted band marks visible light for
lambda_0 = 100 nm: omega/omega_0 = 100/700 to 100/400.
(b) The visible band on linear axes: sigma/sigma_T in units of 1e-3 against lambda from 400 to 700 nm, the curve with
the resonance (the accent) and the bare law (lambda_0/lambda)^4 (dashed). Asserted: 1.17e-3 at 550 nm (the text);
the resonance raises the bare law by 13.8 % at 400 nm and by 4.2 % at 700 nm, so more at the blue end; the ratio
of 450 to 700 nm is 6.22 (ex:lim-blue-red) and of 400 to 700 nm 10.24, against 9.38 for the bare law
(chk:lim-scattering).
"""

import math

import numpy as np

from _e3_13 import W
from _e3_13c import sigma
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

G = 0.05
L0 = 100.0
LX = np.linspace(-1.5, 1.0, 5001)
LY = np.log10(sigma(10 ** LX, G))
assert round(float(sigma(1.0, G))) == 400 and float(LY.max()) < 3
assert round(float(sigma(L0 / 550, G)), 5) == 0.00117


def s(lam):
    return float(sigma(L0 / lam, G))


assert round(s(400) / (L0 / 400) ** 4 - 1, 3) == 0.138 and round(s(700) / (L0 / 700) ** 4 - 1, 3) == 0.042
assert round(s(450) / s(700), 2) == 6.22 and round(s(400) / s(700), 2) == 10.24 and round((7 / 4) ** 4, 2) == 9.38
LAMS = np.linspace(400, 700, 301)
BOXA = (0.0, 0.0, 2.1, 2.0)
BOXB = (0.0, 0.0, 2.1, 2.0)

ALT = ("Two graphs. (a) The scattering cross-section of a bound electron over the Thomson cross-section against "
       "the frequency over the natural frequency, both on logarithmic axes. Far below the resonance the curve "
       "follows a dashed straight line of slope 4, the law of Rayleigh. At the resonance it rises to a sharp peak "
       "of 400. Above it the curve levels off at 1, the law of Thomson. A shaded band near 0.14 to 0.25 marks "
       "visible light for a resonance at 100 nanometres. (b) That band on linear axes, against the wavelength from "
       "400 to 700 nanometres: the cross-section falls from 4.4 to 0.43 thousandths, a little above the dashed "
       "bare law, by 14 per cent at the blue end and by 4 per cent at the red end.")


@figure("e3-13-scatter", size=(W(1.0), 2.5), panels=2, share=False, alt=ALT)
def scatter(a, b):
    f = ph.Frame(a, (-1.5, 1.0), (-6, 3), box=BOXA)
    v0, v1 = math.log10(L0 / 700), math.log10(L0 / 400)
    a.polygon([f(v0, -6), f(v1, -6), f(v1, 3), f(v0, 3)], color=None, fill="accent!20", layer=FILL)
    f.axes(r"\omega/\omega_0", r"\sigma_\mathrm{s}/\sigma_\mathrm{T}", xticks=[-1, 0, 1],
           xticklabels=[r"0.1", r"1", r"10"], yticks=[-6, -4, -2, 0, 2],
           yticklabels=[r"10^{-6}", r"10^{-4}", r"0.01", r"1", r"100"], grid=False, over=(0.12, 0.1))
    a.segment(f(-1.5, 0), f(1.0, 0), color="muted", width=style.CONSTR)
    xr = np.linspace(-1.5, 0.75, 2)
    f.curve((xr, 4 * xr), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((LX, LY), color="accent", width=style.CURVE)
    a.label(f(-0.55, -2.2), r"(\omega/\omega_0)^4", pos="right", gap=2)
    g = ph.Frame(b, (400, 700), (0, 5), box=BOXB)
    g.axes(r"\lambda\;(\mathrm{nm})", r"10^{3}\,\sigma_\mathrm{s}/\sigma_\mathrm{T}", xticks=[400, 500, 600, 700],
           yticks=[0, 1, 2, 3, 4, 5], grid=False, over=(0.12, 0.1))
    g.curve((LAMS, 1e3 * (L0 / LAMS) ** 4), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((LAMS, 1e3 * sigma(L0 / LAMS, G)), color="accent", width=style.CURVE)
    b.label(g(470, 1e3 * s(470)), r"\gamma = 0.05\,\omega_0", pos="above right", gap=2)
    b.label(g(600, 1e3 * (L0 / 600) ** 4), r"(\lambda_0/\lambda)^4", pos="below left", gap=3)
