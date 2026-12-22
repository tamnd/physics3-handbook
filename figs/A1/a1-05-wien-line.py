"""A1, Chapter 5, fig:spc-wien-line. The wavelength of the peak of a black body against 1/T, from Wien's law
lambda_max T = b (eq:spc-wien): a straight line through the origin with the slope b. The dots are a lamp filament
(2800 K), Betelgeuse (3650 K, levesque2005), the Sun (5772 K, prsa2016) and Rigel (12 000 K, przybilla2006). The
band of visible light, 400 to 700 nm, is shaded.

The program checks the caption: the peaks of the filament and of Betelgeuse lie above 700 nm, that of Rigel below
400 nm.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_05 as s

BODIES = (("lamp filament", 2800.0), ("Betelgeuse", 3650.0), ("Sun", s.T_SUN), ("Rigel", 12000.0))
PEAK = {name: s.peak_nm(t) for name, t in BODIES}
assert PEAK["lamp filament"] > 700 and PEAK["Betelgeuse"] > 700 and 400 < PEAK["Sun"] < 700 and PEAK["Rigel"] < 400
assert [round(v) for v in PEAK.values()] == [1035, 794, 502, 241]

XR, YR = (0.0, 4.2), (0.0, 1200.0)          # 1/T in 10^-4 K^-1, lambda_max in nm

ALT = ("A graph of the wavelength of the peak, from 0 to 1200 nanometres, against one over the temperature, from 0 "
       "to 4.2 times ten to the minus 4 per kelvin. A straight line rises from the origin. A shaded band from 400 to "
       "700 nanometres marks visible light. Dots on the line mark Rigel at 241 nanometres below the band, the Sun at "
       "502 nanometres inside it, and Betelgeuse at 794 nanometres and a lamp filament at 1035 nanometres above it.")

PLACE = {"lamp filament": "left", "Betelgeuse": "left", "Sun": "left", "Rigel": "right"}


@figure("a1-05-wien-line", size=(4.25, 3.0), aspect="auto", alt=ALT)
def wien_line(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 6.5, 4.6))
    c.polygon([f(0, 400), f(4.2, 400), f(4.2, 700), f(0, 700)], fill="series3!18", color=None)
    c.text(f(4.1, 550), "visible", pos="left", gap=0, size="footnotesize", color="muted")
    c.text(f(4.1, 1100), "infrared", pos="left", gap=0, size="footnotesize", color="muted")
    c.text(f(4.1, 200), "ultraviolet", pos="left", gap=0, size="footnotesize", color="muted")
    f.axes(r"1/T", r"\lambda_\mathrm{max}", r"10^{-4}\,K^{-1}", "nm", xticks=[0, 1, 2, 3, 4],
           yticks=[0, 200, 400, 600, 800, 1000, 1200])
    f.curve(lambda x: s.B_WIEN * x * 1e-4 * 1e9, 0, 4.2 * 1150 / 1217, color="series1", width=style.CURVE)
    for name, t in BODIES:
        p = f(1e4 / t, PEAK[name])
        c.point(p, color="ink", r=1.8)
        c.text(p, name, pos=PLACE[name], gap=4, size="footnotesize", halo=True)
