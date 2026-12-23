"""A1, Chapter 8, fig:hrd-planck-bands. Planck's law (eq:spc-planck) for three black bodies, 3650 K (the temperature of
Betelgeuse, levesque2005), 5772 K (the Sun) and 12 000 K (Rigel, przybilla2006), each scaled so that it is 1 at
550 nm, the middle of the V band. Under them, the passbands B and V of Bessell (1990) from data/A1/passbands, each
scaled to a peak of 0.5. With the curves scaled at V, the height of a curve over the B band shows at once whether the
body sends more light in B than in V (blue, B-V below that of the Sun) or less (red).

The program checks the order of the ratio of the curve at 440 nm to the curve at 550 nm: above 1 at 12 000 K,
within 0.1 of 1 at 5772 K, below 0.7 at 3650 K.
"""

import numpy as np

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

import _a1_08 as t

XR, YR = (300.0, 1000.0), (0.0, 3.1)
BOX = (0.0, 0.0, 4.0, 2.6)
TEMPS = (("Rigel", 12000.0, "series1", "solid"), ("Sun", t.T_SUN, "series2", "dashed"),
         ("Betelgeuse", 3650.0, "series3", "dotted"))


def scaled(lam: float, temp: float) -> float:
    return t.planck(lam * 1e-9, temp) / t.planck(550e-9, temp)


assert scaled(440, 12000) > 1.2
assert abs(scaled(440, t.T_SUN) - 1) < 0.1
assert scaled(440, 3650) < 0.7
assert 2.9 < scaled(300, 12000) < 3.1 and scaled(300, 3650) < 0.1

ALT = ("A graph of three black-body curves against wavelength from 300 to 1000 nanometres, each scaled to 1 at 550 "
       "nanometres. The curve of Rigel at 12 000 kelvin rises to the left, to about 3 at 300 nanometres. The curve "
       "of the Sun at 5772 kelvin is nearly level between 450 and 650 nanometres and falls slowly to the right. The "
       "curve of Betelgeuse at 3650 kelvin rises from near 0 at 300 nanometres to a peak near 1.45 at 800 "
       "nanometres. Two grey humps at the bottom mark the B band near 440 nanometres and the V band near 550 "
       "nanometres. Over the B band the Rigel curve is above 1, the Sun curve near 1 and the Betelgeuse curve "
       "near 0.5.")


@figure("a1-08-planck-bands", size=(4.25, 2.9), aspect="auto", alt=ALT)
def planck_bands(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes(r"\lambda", r"B_\lambda / B_\lambda(550\,\mathrm{nm})", r"\mathrm{nm}", "",
           xticks=[300, 400, 500, 600, 700, 800, 900, 1000], yticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], over=(0.2, 0.15))
    for band in ("B", "V"):
        w, s = t.passband(band)
        top = s.max()
        pts = [f(x, 0.5 * y / top) for x, y in zip(w, s)]
        c.polygon(pts + [f(w[-1], 0), f(w[0], 0)], fill=tint("ink", 0.88), color="muted", width=style.CONSTR)
        k = int(np.argmax(s))
        c.text(f(w[k], 0.5), band, pos="above", gap=1.5, size="footnotesize", color="muted")
    lam = np.linspace(XR[0], XR[1], 281)
    for name, temp, col, dash in TEMPS:
        c.path([f(x, scaled(x, temp)) for x in lam], color=col, width=style.CURVE, dash=dash)
    c.label(f(330, scaled(330, 12000)), r"12\,000\ \mathrm{K}", pos="right", gap=4, size="footnotesize",
            color="series1")
    c.label(f(930, scaled(930, t.T_SUN)), r"5772\ \mathrm{K}", pos="above", gap=2, size="footnotesize",
            color="series2")
    c.label(f(930, scaled(930, 3650)), r"3650\ \mathrm{K}", pos="above", gap=2, size="footnotesize",
            color="series3")