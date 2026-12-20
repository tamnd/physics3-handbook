"""M2, Chapter 8, fig:stw-exr-tube (exr:stw-tube-mode). The largest displacement of the air in a tube 0.85 m long,
in the mode with 5 quarter wavelengths, closed at x = 0: s = sin(5 pi x/(2L)). The ends are not drawn, so that the
reader finds the closed end from the curve. Small ticks every 5 cm."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L = 0.85

ALT = ("A tube 0.85 metres long, drawn as two horizontal lines, with a curve and its mirror image inside giving the "
       "largest displacement of the air. At the left end the curves meet at zero; at the right end they are spread "
       "widest. Between, the curves meet at zero twice more, making two and a half loops. Small ticks every 5 "
       "centimetres run along the bottom of the tube.")


@figure("m2-08-exr-tube", size=(FULL, 1.5), alt=ALT)
def exr_tube(c):
    xs = np.linspace(0, L, 401)
    fr = ph.Frame(c, (0, L), (-1.3, 1.3), box=(0, 0, 8, 1.6))
    for yw in (-1.3, 1.3):
        c.path([fr(0, yw), fr(L, yw)], color="ink", width=style.CURVE)
    s = np.sin(5 * np.pi * xs / (2 * L))
    c.path([fr(0, 0), fr(L, 0)], color="mutedtext", width=style.CONSTR, dash="dotted")
    fr.curve((xs, s), color="ink", width=style.CURVE)
    fr.curve((xs, -s), color="muted", width=style.VECTOR)
    for k in range(18):
        x = min(k * 0.05, L)
        c.path([fr(x, -1.3), fr(x, -1.15)], color="mutedtext", width=style.AXIS)
    assert abs(4 * L / 5 - 0.68) < 1e-12
    c.label(fr(0, -1.3), "0", pos="below", size="footnotesize")
    c.label(fr(L, -1.3), "0.85\\ \\mathrm{m}", pos="below", size="footnotesize")
