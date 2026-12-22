"""Q1, Chapter 3, fig:bbr-two-peaks. The spectrum of a black body at 5772 K drawn two ways: per unit frequency,
with its peak at 339 THz, and per unit wavelength, with its peak at 502 nm. The light at 339 THz has the wavelength
883 nm, so the two peaks are not the same light.

The program checks the two peaks against the constants of Wien's law and against a search on a grid.
"""

from _q1_03 import B_WIEN, C, NU_WIEN, T_SUN, b_lambda, b_nu

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NU_P = NU_WIEN * T_SUN / 1e12
LAM_P = B_WIEN / T_SUN * 1e9
assert round(NU_P) == 339 and round(LAM_P) == 502 and round(C / (NU_P * 1e12) * 1e9) == 883
GRID_NU = max(range(100, 1500), key=lambda n: b_nu(n * 1e12, T_SUN))
GRID_L = max(range(200, 2000), key=lambda n: b_lambda(n * 1e-9, T_SUN))
assert abs(GRID_NU - NU_P) <= 1 and abs(GRID_L - LAM_P) <= 1
UN = 1e-8                                  # W m^-2 sr^-1 Hz^-1
UL = 1e12                                  # W m^-2 sr^-1 m^-1 in MW m^-2 sr^-1 um^-1
BN = b_nu(NU_P * 1e12, T_SUN) / UN
BL = b_lambda(LAM_P * 1e-9, T_SUN) / UL
assert 3.6 < BN < 3.7 and 26 < BL < 26.5

ALT = ("Two plots side by side for a black body at 5772 K, each scaled to 1 at its peak. Left: radiance per unit "
       "frequency against frequency from 0 to 1500 THz, a hump with its peak at 339 THz, marked by a dashed line and"
       " labelled 339 THz (883 nm). Right: radiance per unit wavelength against wavelength from 0 to 2000 nm, a hump"
       " with its peak at 502 nm, marked by a dashed line and labelled 502 nm.")


@figure("q1-03-two-peaks", size=(FULL, 2.2), alt=ALT)
def two_peaks(c):
    g = ph.Frame(c, (0, 1500), (0, 1.2), box=(0, 0, 4.2, 2.8))
    g.axes(r"\nu", r"B_\nu/B_{\nu,\mathrm{max}}", "THz", "", xticks=[0, 500, 1000, 1500], yticks=[0, 0.5, 1],
           grid=False)
    g.curve(lambda n: b_nu(max(n, 1) * 1e12, T_SUN) / UN / BN, 1, 1500, color="series1")
    c.segment(g(NU_P, 0), g(NU_P, 1), color="muted", width=style.CTRL, dash="dashed")
    c.label(g(NU_P, 1), r"339\ \mathrm{THz}\ (883\ \mathrm{nm})", pos="above right", size="footnotesize")
    h = ph.Frame(c, (0, 2000), (0, 1.2), box=(6.0, 0, 10.2, 2.8))
    h.axes(r"\lambda", r"B_\lambda/B_{\lambda,\mathrm{max}}", "nm", "", xticks=[0, 1000, 2000],
           yticks=[0, 0.5, 1], grid=False)
    h.curve(lambda l: b_lambda(max(l, 50) * 1e-9, T_SUN) / UL / BL, 50, 2000, color="series2")
    c.segment(h(LAM_P, 0), h(LAM_P, 1), color="muted", width=style.CTRL, dash="dashed")
    c.label(h(LAM_P, 1), r"502\ \mathrm{nm}", pos="above right", size="footnotesize")
