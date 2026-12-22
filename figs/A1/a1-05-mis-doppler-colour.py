"""A1, Chapter 5, fig:spc-mis-doppler-colour. A model: the spectrum of a blackbody at the temperature of the Sun,
5772 K, at rest, from a source moving away at 100 km/s, and with the redshift z = 0.1.

Each curve is Planck's law (planck of _a1_05, per unit wavelength) with every wavelength stretched by 1 + z
(eq:spc-redshift), and divided by its own peak, so that only the shape counts. At 100 km/s, z = 100 / 299 792.458 =
3.3e-4 and the peak moves from 502.0 nm to 502.2 nm, a shift that does not show at the scale of the figure: the two
curves lie on top of each other. With z = 0.1, a speed far beyond that of any star of the Galaxy, the peak moves to
552.2 nm. The band from 380 to 750 nm, shaded, marks the light that the eye sees. The program checks the peaks.
"""

import numpy as np

import _a1_05 as k
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

T = k.T_SUN
LAM = np.linspace(200.0, 1600.0, 701)


def shape(z: float) -> np.ndarray:
    """The blackbody curve of T seen with the redshift z, divided by its peak, at the wavelengths LAM (nm)."""
    b = np.array([k.planck(x * 1e-9 / (1 + z), T) for x in LAM])
    return b / b.max()


Z100 = 100.0 / k.C_KMS
CURVES = [(0.0, "at rest", "series1", "solid"), (Z100, "moving away at 100 km/s", "series2", "dashed"),
          (0.1, "redshift $z = 0.1$", "series3", "dotted")]
PEAKS = [k.peak_nm(T) * (1 + z) for z, *_ in CURVES]
assert [round(p, 1) for p in PEAKS] == [502.0, 502.2, 552.2]

ALT = ("A graph of the brightness of a blackbody at 5772 kelvin, each curve divided by its own peak, against the "
       "wavelength from 200 to 1600 nm, with the band from 380 to 750 nm shaded as the visible light. The curve at "
       "rest, solid, peaks near 502 nm. The dashed curve, for a source moving away at 100 km/s, lies on top of it. "
       "The dotted curve, for the redshift z = 0.1, is shifted to the right and peaks near 552 nm.")


@figure("a1-05-mis-doppler-colour", size=(FULL, 2.1), aspect="auto", alt=ALT)
def mis_doppler_colour(c):
    x0, x1, y0, y1 = 200.0, 1600.0, 0.0, 1.1
    f = ph.Frame(c, (x0, x1), (y0, y1))
    c.polygon([f(380, 0), f(750, 0), f(750, 1.1), f(380, 1.1)], fill="ink!8", color=None)
    c.text(f(565, 0.05), "visible", pos="above", gap=2)
    ph.plot_frame(c, x0, x1, y0, y1, x=r"\lambda", xunit="nm", y=r"B_\lambda / B_\mathrm{max}",
                  xticks=[200, 400, 600, 800, 1000, 1200, 1400, 1600], yticks=[0, 0.25, 0.5, 0.75, 1])
    for z, _, col, dash in CURVES:
        f.curve((LAM, shape(z)), color=col, width=1.0 if dash != "solid" else 1.4, dash=dash)
    k.legend(c, f(1000, 0.95), [(w, col, dash, 1.0) for _, w, col, dash in CURVES], 0.11 * (y1 - y0), 90.0)
