"""Q1, Chapter 10, fig:stg-opening. The trace of the silver beam on the glass plate, sketched to one scale (1 mm = 4
units) from the numbers of Gerlach and Stern (1922, data/Q1/gerlach-stern1922): length 1.1 mm; with the field, the
middles of the two bands 0.20 mm apart (b) and a clear gap of 0.11 mm (a) at the middle of the trace. Along the trace
the deflection is drawn as 1 - (x/0.55 mm)^2, since the ends of the slit lie further from the knife edge; the upper
band (pulled towards the edge) bows out further and has a small bulge at its middle. (a) The classical expectation for
the same magnet: one band, widest at its middle and drawn darker along its centre line, a sketch of the shape that the
model of fig:stg-bands gives across the middle. The program checks a and b at the middle of the trace.
"""

import math

from _q1_01 import rows

from phb.figlib import FULL, figure, style

ALT = ("Two panels drawn to one scale, with a scale bar of 0.1 mm. Panel a, classical expectation: one band in the "
       "shape of a lens, 1.1 mm long and widest at its middle, filled with grey that is darkest along its centre line. "
       "Panel b, Gerlach and Stern, 1922: two thin dark bands that touch at their ends and bow apart at the middle "
       "like a pair of lips, with a clear gap between them. The band nearer the top bows further out than the lower "
       "band and has a small bulge at its middle. Arrows mark the field direction, upwards, in both panels.")

SETUP = {r["quantity"]: float(r["value"]) for r in rows("gerlach-stern1922", "setup")}
LEN, A_GAP, B_MID = SETUP["trace with field length"], SETUP["trace with field width a"], SETUP["trace with field width b"]
XE = LEN / 2
K = 4.0                                     # units of the drawing per millimetre


def s(x):
    return 1 - (x / XE) ** 2


def taper(x):
    return math.sqrt(max(0.0, 1 - (x / XE) ** 20))


def upper(x):
    return 0.090 * s(x) + 0.015 * math.exp(-(x / 0.1) ** 2) * s(x)


def lower(x):
    return -0.095 * s(x)


def hw(x):
    return (0.03 + 0.015 * s(x)) * taper(x)


assert abs(upper(0) - lower(0) - B_MID) < 1e-9
assert abs((upper(0) - hw(0)) - (lower(0) + hw(0)) - A_GAP) < 1e-9
XS = [XE * (-1 + 2 * i / 200) for i in range(201)]


def band(c, mid, half, fill, opacity):
    top = [(K * x, K * (mid(x) + half(x))) for x in XS]
    bot = [(K * x, K * (mid(x) - half(x))) for x in reversed(XS)]
    c.polygon(top + bot, fill=fill, color=None, opacity=opacity)


def frame(c):
    c.arrow((-K * 0.72, -0.5), (-K * 0.72, 0.5), color="ink", width=style.VECTOR, label=r"\mathbf{B}", pos="left")
    x0, y0 = K * 0.30, -K * 0.27
    c.segment((x0, y0), (x0 + K * 0.1, y0), color="ink", width=style.VECTOR)
    for x in (x0, x0 + K * 0.1):
        c.segment((x, y0 - 0.05), (x, y0 + 0.05), color="ink", width=style.CTRL)
    c.label((x0 + K * 0.05, y0), r"0.1\ \mathrm{mm}", pos="below", size="footnotesize", gap=3)


@figure("q1-10-opening", size=(FULL, 1.9), panels=2, share=True, alt=ALT)
def opening(a, b):
    for k in range(1, 7):
        band(a, lambda x: 0.0, lambda x, k=k: (0.03 + 0.20 * s(x)) * taper(x) * k / 6, "muted", 0.2)
    frame(a)
    a.caption = "classical expectation"
    band(b, upper, hw, "ink", 0.8)
    band(b, lower, hw, "ink", 0.8)
    frame(b)
    b.caption = "Gerlach and Stern, 1922"
