"""M2, Chapter 8, fig:stw-frets. A guitar neck to scale: L = 0.650 m from the nut (x = 0) to the bridge (x = L), the
frets at x_m = L(1 - 2^(-m/12)), m = 1..12. Arrows: the moving length for the open string, the seventh fret
(L_7 = 0.4338 m) and the twelfth fret (L_12 = 0.3250 m). Units of the drawing: 1 = 0.1 m."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L = 0.650
S = 10.0                                   # drawing units per metre

ALT = ("A guitar neck drawn to scale from the nut at the left to the bridge at the right, 0.65 metres long. Twelve "
       "frets cross the neck in the left half. The spaces between them shrink steadily toward the right, and the "
       "twelfth fret is at the middle. Three arrows below show the length that vibrates: the whole string, the part "
       "from the seventh fret to the bridge, and the part from the twelfth fret to the bridge, half the string.")


@figure("m2-08-frets", size=(FULL, 1.9), alt=ALT)
def frets(c):
    xm = [L * (1 - 2 ** (-m / 12)) for m in range(13)]
    assert abs(xm[1] - 0.0365) < 5e-5 and abs(xm[7] - 0.2162) < 5e-5 and abs(xm[12] - 0.325) < 1e-12
    c.polygon([(0, 0), (S * L, 0), (S * L, 0.6), (0, 0.6)], color="ink", width=style.AXIS, fill="light")
    c.path([(0, -0.05), (0, 0.65)], color="ink", width=style.CURVE * 2)
    c.path([(S * L, -0.05), (S * L, 0.65)], color="ink", width=style.CURVE * 2)
    for m in range(1, 13):
        c.path([(S * xm[m], 0), (S * xm[m], 0.6)], color="mutedtext", width=style.VECTOR)
        if m in (1, 3, 5, 7, 9, 12):
            c.label((S * xm[m], 0.6), str(m), pos="above", size="footnotesize", gap=2)
    c.path([(0, 0.3), (S * L, 0.3)], color="ink", width=style.VECTOR)
    c.text((0, 0.3), "nut", pos="left", size="small", gap=6)
    c.text((S * L, 0.6), "bridge", pos="above", size="small")
    for y, x0, lab in ((-0.35, 0, "L = 0.650\\ \\mathrm{m}"), (-0.75, xm[7], "L_7 = 0.4338\\ \\mathrm{m}"),
                       (-1.15, xm[12], "L_{12} = 0.3250\\ \\mathrm{m}")):
        c.arrow((S * x0, y), (S * L, y), color="accent", width=style.VECTOR, both=True)
        c.label((S * x0, y), lab, pos="left", gap=4, color="accent")
