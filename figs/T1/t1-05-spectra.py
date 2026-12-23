"""T1, Chapter 5, fig:htr-spectra. The spectra of the Sun and of a body at 20 degrees C, each scaled to its peak.

Planck's law per unit wavelength, B(x) ~ x^-5/(exp(14387.77/(x T)) - 1) with x in micrometres, for T = 5772 K and
293.15 K, over 0.1 to 100 micrometres on a logarithmic axis. Peaks at 0.50 and 9.9 micrometres (asserted). The band marks
0.4 to 0.7 micrometres. The ratio of the total powers per square metre is 150000 (asserted).
"""

import math

from _t1_05 import rect

from phb.figlib import WIDE, figure, tint
from phb.figlib import physics as ph

C2, WIEN = 14387.77, 2897.772
SUN, ROOM = 5772.0, 293.15
assert round(WIEN / SUN, 2) == 0.50 and round(WIEN / ROOM, 1) == 9.9 and round((SUN / ROOM) ** 4, -4) == 150000
ALT = ("A graph of the scaled radiation against the wavelength on a logarithmic axis from 0.1 to 100 "
       "micrometres. Two humps of equal height stand apart. The hump of the Sun, at 5772 kelvins, has its peak "
       "at 0.50 micrometres inside a narrow band that marks the visible light. The hump of a body at 20 degrees "
       "Celsius has its peak near 10 micrometres. They meet only near 3 to 4 micrometres, where both are close "
       "to zero.")


def planck(lg: float, t: float) -> float:
    x, m = 10 ** lg, WIEN / t
    if C2 / (x * t) > 600:
        return 0.0
    return (m / x) ** 5 * math.expm1(C2 / WIEN) / math.expm1(C2 / (x * t))


@figure("t1-05-spectra", size=(WIDE, 2.4), alt=ALT)
def spectra(c):
    f = ph.Frame(c, (-1, 2), (0, 1.15), box=(0, 0, 3.5, 1.6))
    rect(c, *f(math.log10(0.4), 0), *f(math.log10(0.7), 1.15), fill=tint("muted", 0.8), color=None)
    f.axes("", "", "", "", xticks=[-1, 0, 1, 2], xticklabels=["0.1", "1", "10", "100"], yticks=[], over=0.15)
    c.label((1.75, -0.22), r"\lambda\ (\mu\mathrm{m})", pos="below", gap=3)
    f.curve(lambda lg: planck(lg, SUN), -1, 2, color="series2", n=300)
    f.curve(lambda lg: planck(lg, ROOM), -1, 2, color="series1", dash="dashed", n=300)
    c.text(f(math.log10(0.53), 1.15), "visible light", pos="above", gap=3, size="small")
    c.text(f(0.05, 0.72), "Sun", pos="right", gap=2, color="series2")
    c.text(f(1.38, 0.72), "body at 20 °C", pos="right", gap=2, color="series1")
