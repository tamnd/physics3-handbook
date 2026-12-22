"""Q1, Chapter 5, fig:xry-tube-spectrum. The spectrum of a tube with a molybdenum target at 15, 25 and 35 kV: the
continuum of Kramers' model, eq:xry-kramers, which ends at the shortest wavelength of eq:xry-lmin, and the lines
K-alpha (the mean, 71.07 pm) and K-beta 1 (63.23 pm) of the NIST database above the K edge, 20.0 keV or 62.0 pm. The
heights of the lines are chosen for the picture; a model, not a measurement."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import HC, k_alpha, kramers, line, lmin  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the intensity in arbitrary units, from 0 to 1.6, against the wavelength from 20 to 140 "
       "picometres, with three curves labelled 15 kV, 25 kV and 35 kV. Each curve is zero up to its own shortest "
       "wavelength, at 82.7, 49.6 and 35.4 picometres, then rises to a broad peak and falls slowly to the right. The "
       "35 kV curve is the highest and the 15 kV curve the lowest. The 25 kV and 35 kV curves have two narrow "
       "spikes at the same places, labelled K beta at 63.2 picometres and K alpha at 71.1 picometres; the spikes of "
       "the 35 kV curve are taller. The 15 kV curve has no spikes. A dotted vertical line at 62.0 picometres is "
       "labelled K edge.")

KA = HC * 1000 / k_alpha("Mo")
KB = HC * 1000 / line("Mo", "KM3")
EDGE = HC * 1000 / line("Mo", "Kedge")
assert f"{KA:.1f}" == "71.1" and f"{KB:.1f}" == "63.2" and f"{EDGE:.1f}" == "62.0"
assert [f"{lmin(v):.1f}" for v in (15, 25, 35)] == ["82.7", "49.6", "35.4"]
# the voltage, the colour and the heights of K-alpha and K-beta above the continuum, chosen for the picture
TUBES = ((15, "series1", 0.0, 0.0), (25, "series2", 0.18, 0.05), (35, "series3", 0.62, 0.14))
W = 0.45      # pm, the width of a line in the picture


def spectrum(lam: float, v: float, ha: float, hb: float) -> float:
    return (kramers(lam, v) + ha * math.exp(-0.5 * ((lam - KA) / W) ** 2)
            + hb * math.exp(-0.5 * ((lam - KB) / W) ** 2))


@figure("q1-05-tube-spectrum", size=(FULL, 2.6), alt=ALT)
def tube_spectrum(c):
    g = ph.Frame(c, (20, 140), (0, 1.6), box=(0, 0, 7.0, 3.0))
    g.axes(r"\lambda", r"I_\lambda", "pm", r"arb.\ units", xticks=list(range(20, 141, 20)),
           yticks=[0, 0.4, 0.8, 1.2, 1.6])
    for v, col, ha, hb in TUBES:
        g.curve(lambda x, v=v, ha=ha, hb=hb: spectrum(x, v, ha, hb), lmin(v), 140, color=col, n=1600)
    c.label(g(53, kramers(53, 35)), r"35\ \mathrm{kV}", pos="above left", color="series3")
    c.label(g(100, kramers(100, 25)), r"25\ \mathrm{kV}", pos="above right", color="series2")
    c.label(g(124, kramers(124, 15)), r"15\ \mathrm{kV}", pos="above", color="series1")
    c.label(g(KA, spectrum(KA, 35, 0.62, 0.14)), r"\mathrm{K}\alpha", pos="right")
    c.label(g(KB, spectrum(KB, 35, 0.62, 0.14)), r"\mathrm{K}\beta", pos="above right")
    c.segment(g(EDGE, 0), g(EDGE, 1.45), color="ink", width=style.CTRL, dash="dotted")
    c.text(g(EDGE, 1.45), "K edge", pos="above left")
