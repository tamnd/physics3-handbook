"""B2, Chapter 3, fig:ghg-two-spectra, Section 1 (two spectra). The spectra of Planck per unit of wavelength of black
bodies at 5772 K (the Sun) and 255.4 K (the emission temperature of the Earth), each scaled to a peak of 1, on a
logarithmic axis of wavelength from 0.1 to 100 micrometres. The peaks by the law of Wien with b = 2.898e-3 m K lie at
0.502 and 11.35 micrometres. The dashed line at 4 micrometres: 99.0 percent of the power of the first curve lies to
its left, 99.96 percent of the second to its right (share_below, the exact series of the integral)."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import B_WIEN, T_E, T_SUN, planck_lam, share_below  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

P_SUN, P_EARTH = B_WIEN / T_SUN, B_WIEN / T_E
assert round(P_SUN * 1e6, 3) == 0.502 and round(P_EARTH * 1e6, 2) == 11.35
assert round(100 * share_below(4e-6, T_SUN), 1) == 99.0 and round(100 * (1 - share_below(4e-6, T_E)), 2) == 99.96


def norm(t: float, peak: float):
    top = planck_lam(peak, t)
    return [(u, planck_lam(10 ** u * 1e-6, t) / top) for u in [-1 + 0.005 * i for i in range(601)]]


ALT = ("A graph of the spectrum of a black body, scaled to a peak of 1, against the wavelength in micrometres on a "
       "logarithmic axis from 0.1 to 100. A curve labelled Sun, 5772 K, rises from near 0.2, peaks at 0.502 and "
       "falls to near zero by 4. A curve labelled Earth, 255.4 K, rises from near 4, peaks at 11.35 and falls "
       "slowly towards 100. A dashed vertical line at 4 micrometres separates them, with 99.0 percent written to "
       "its left and 99.96 percent to its right.")

TICKS = [0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50, 100]


@figure("b2-03-two-spectra", size=(5.0, 2.6), aspect="auto", alt=ALT)
def two_spectra(c):
    ph.plot_frame(c, -1, 2, 0, 1.2, x=r"\lambda\;(\mu\mathrm{m})", y=r"B_\lambda/B_{\lambda,\mathrm{max}}",
                  xticks=[math.log10(t) for t in TICKS], xticklabels=[f"{t:g}" for t in TICKS],
                  yticks=[0, 0.5, 1], yticklabels=["0", "0.5", "1"], grid=False)
    c.curve(norm(T_SUN, P_SUN), color="series2", width=1.5)
    c.curve(norm(T_E, P_EARTH), color="series1", width=1.5)
    x4 = math.log10(4)
    c.segment((x4, 0), (x4, 1.15), color="ink", dash="dashed", width=0.6)
    c.text((math.log10(P_SUN * 1e6) + 0.05, 1.02), "Sun, 5772 K", pos="above right", color="series2")
    c.text((math.log10(P_EARTH * 1e6) + 0.05, 1.02), "Earth, 255.4 K", pos="above right", color="series1")
    for p in (P_SUN, P_EARTH):
        u = math.log10(p * 1e6)
        c.segment((u, 0), (u, 1), color="muted", width=0.4, dash="dotted")
    c.label((math.log10(P_SUN * 1e6), 0.055), r"0.502\ \mu\mathrm{m}", pos="right")
    c.label((math.log10(P_EARTH * 1e6), 0.055), r"11.35\ \mu\mathrm{m}", pos="right")
    c.label((x4 - 0.03, 1.08), r"99.0\%", pos="left")
    c.label((x4 + 0.03, 1.08), r"99.96\%", pos="right")
