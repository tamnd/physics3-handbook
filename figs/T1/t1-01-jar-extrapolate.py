"""T1, Chapter 1, fig:tem-jar-extrapolate. The two readings of ex:tem-jar-zero and the lines that they allow.

Simulated readings: 100.0 kPa at 0.0 °C and 136.6 kPa at 100.0 °C, with error bars of 0.3 kPa. The line through them
(ink) meets zero pressure at -273.2 °C. The steepest line through the error bars, from (0, 99.7) to (100, 136.9),
meets it at -268.0 °C, and the shallowest, from (0, 100.3) to (100, 136.3), at -278.6 °C (dashed, accent); the band
between them is shaded. All asserted. The error bars are too short to see at this scale.
"""

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

E = 0.3


def zero(p1, p2):
    return -p1 * 100 / (p2 - p1)


Z, ZS, ZF = zero(100.0, 136.6), zero(100.0 - E, 136.6 + E), zero(100.0 + E, 136.6 - E)
assert round(Z, 1) == -273.2 and round(ZS, 1) == -268.0 and round(ZF, 1) == -278.6

ALT = ("Simulated readings. A graph of pressure in kilopascals, from 0 to 150, against the Celsius temperature, "
       "from minus 300 to 100. Two points with short error bars, at 0 and 100 degrees, and a line through them "
       "down to zero pressure at minus 273.2 degrees. Two dashed lines, the steepest and the shallowest that pass "
       "through the error bars, fan out from the points and meet zero pressure at about minus 268 and minus 279 "
       "degrees; the region between them is shaded.")


@figure("t1-01-jar-extrapolate", size=(WIDE, 2.4), alt=ALT)
def jar(c):
    f = ph.Frame(c, (-350, 120), (0, 150), box=(0, 0, 3.4, 2.0))
    f.axes(r"\theta", "p", r"^\circ C", "kPa", xticks=[-300, -200, -100, 0, 100], yticks=[0, 50, 100, 150],
           over=0.15)
    steep = (lambda t: (100.0 - E) + (136.6 + E - 100.0 + E) * t / 100)
    flat = (lambda t: (100.0 + E) + (136.6 - E - 100.0 - E) * t / 100)
    c.polygon([f(ZF, 0), f(ZS, 0), f(100, steep(100)), f(100, flat(100))], fill=tint("accent", 0.85),
              color=tint("accent", 0.85), width=style.CTRL)
    f.curve(steep, ZS, 100, color="accent", width=style.CTRL, dash="dashed")
    f.curve(flat, ZF, 100, color="accent", width=style.CTRL, dash="dashed")
    f.curve(lambda t: 100.0 + 0.366 * t, Z, 100, color="ink", width=style.VECTOR)
    f.errorbars([0.0, 100.0], [100.0, 136.6], yerr=[E, E])
    f.point(Z, 0, r=2.2)
    c.path([f(Z, 0), f(Z, 40)], color="muted", width=style.CONSTR, dash="dotted")
    c.label(f(Z, 40), r"-273.2\,^\circ\mathrm{C}", pos="above", gap=2)
