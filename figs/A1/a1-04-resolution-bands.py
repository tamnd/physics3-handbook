"""A1, Chapter 4, fig:tel-resolution-bands. The smallest angle that a telescope can split, theta = 1.22 lambda / D
(eq:tel-rayleigh), against the wavelength, both on log scales. The three lines are the apertures 2.4 m (Hubble),
500 m (FAST) and 16 km (the longest baseline of ALMA, eso2013, for which lambda / D sets the angle in the same way);
the points are five telescopes at a wavelength of their band: Hubble at 500 nm, JWST (6.5 m) at 2 um, Herschel
(3.5 m) at 250 um, ALMA at 1 mm over 16 km and FAST at 21 cm. ex:tel-fast-hubble finds the angles of Hubble and FAST.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ARCSEC = math.degrees(1) * 3600
X0, X1, Y0, Y1 = -7.0, 0.0, -2.5, 3.5         # log10 of the wavelength in m, of the angle in arcseconds
LINES = [(2.4, "solid", r"D = 2.4\,\mathrm{m}"), (500.0, "dashed", r"D = 500\,\mathrm{m}"),
         (16e3, "dotted", r"D = 16\,\mathrm{km}")]
POINTS = [("Hubble", 500e-9, 2.4, "below right"), ("JWST", 2e-6, 6.5, "above"), ("Herschel", 250e-6, 3.5, "left"),
          ("ALMA", 1e-3, 16e3, "right"), ("FAST", 0.21, 500.0, "left")]


def theta(lam: float, d: float) -> float:
    """The angle in arcseconds: 1.22 lambda / D."""
    return 1.22 * lam / d * ARCSEC


assert round(theta(500e-9, 2.4), 3) == 0.052 and round(theta(2e-6, 6.5), 3) == 0.077
assert round(theta(250e-6, 3.5), 1) == 18.0 and round(theta(0.21, 500) / 60, 2) == 1.76
assert round(theta(1e-3, 16e3), 3) == 0.016


def ends(d: float) -> list[tuple[float, float]]:
    """The two ends of the line of aperture d inside the box: log theta = log lambda + log(1.22 ARCSEC / d)."""
    b = math.log10(1.22 * ARCSEC / d)
    x0, x1 = max(X0, Y0 - b), min(X1, Y1 - b)
    return [(x0, x0 + b), (x1, x1 + b)]


ALT = ("A graph of the smallest angle a telescope can split, in arcseconds, from 0.003 to 3000 on a log scale, "
       "against the wavelength from 100 nanometres to 1 metre on a log scale. Three parallel straight lines rise to "
       "the right: an aperture of 2.4 metres (solid), 500 metres (dashed) and 16 kilometres (dotted). Five points: "
       "Hubble at 500 nanometres, 0.05 arcseconds, on the solid line; JWST at 2 micrometres, 0.08 arcseconds, a "
       "little above Hubble; Herschel at 250 micrometres, 18 arcseconds; ALMA at 1 millimetre over 16 kilometres, "
       "0.016 arcseconds, on the dotted line; and FAST at 21 centimetres, 1.8 arcminutes, on the dashed line, about "
       "2000 times the angle of Hubble although its dish is 200 times as wide.")


@figure("a1-04-resolution-bands", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def resolution_bands(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1))
    f.axes(r"\lambda", r"\theta", "", "″", xticks=[-7, -6, -5, -4, -3, -2, -1, 0],
           xticklabels=["100\\,\\mathrm{nm}", "1\\,\\mu\\mathrm{m}", "", "", "1\\,\\mathrm{mm}", "", "", "1\\,\\mathrm{m}"],
           yticks=[-2, -1, 0, 1, 2, 3], yticklabels=["0.01", "0.1", "1", "10", "100", "1000"], over=(0.3, 0.3))
    for d, dash, _ in LINES:
        c.path([f(*p) for p in ends(d)], color="series1", width=style.CURVE, dash=dash)
    for name, lam, d, pos in POINTS:
        c.point(f(math.log10(lam), math.log10(theta(lam, d))), r=2.0)
        c.text(f(math.log10(lam), math.log10(theta(lam, d))), name, pos=pos, gap=3, halo=True)
    # the key of the lines, at the upper left
    for i, (_, dash, words) in enumerate(LINES):
        y = 3.0 - 0.5 * i
        c.path([f(-6.9, y), f(-6.4, y)], color="series1", width=style.CURVE, dash=dash)
        c.label(f(-6.4, y), words, pos="right", gap=2)
