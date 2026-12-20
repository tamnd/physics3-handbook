"""M2, Chapter 12, fig:itf-lab-amplitude. The amplitude along the rope of lab:itf-two-speakers in the model of the
simulated readings (_m2_12f), as a fraction of the amplitude at O' (y = 0): solid, with the echo from the grass
(factor 0.3, speakers and phone 0.75 m high); dashed grey, with no echo. The dots are the six quiet places of the
record (positions with their random errors, depth from the model with the echo)."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_12f import DEPTHS, DEPTHS_FREE, READ, amplitude

ALT = ("Simulated, not a measurement: a graph of the amplitude along the rope, as a fraction of the amplitude at "
       "the middle, against the position from minus 3.6 to 3.6 metres. Both curves are 1 at the middle and fall "
       "to three deep minima on each side, near 0.35, 1.2 and 3.3 metres; between the minima they rise again "
       "almost to 1. The solid curve, with the echo from the ground, has shallower minima than the dashed curve "
       "with no echo. Dots mark the six quiet places of the table, at the bottoms of the solid curve.")

YM = 3.6


@figure("m2-12-lab-amplitude", size=(FULL, 2.3), aspect="auto", alt=ALT)
def amp(c):
    f = ph.Frame(c, (-YM, YM), (0, 1.1), box=(0, 0, 6.6, 2.5))
    f.axes("y", "\\text{amplitude}", "m", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    ys = np.linspace(-YM, YM, 2881)
    a0, b0 = amplitude(0.0), amplitude(0.0, 0.0)
    f.curve((ys, [amplitude(abs(y), 0.0) / b0 for y in ys]), color="muted", width=style.CTRL, dash="dashed")
    f.curve((ys, [amplitude(abs(y)) / a0 for y in ys]))
    for r, dp in zip(READ, DEPTHS):
        f.point(-r["xl"], dp, r=2.2)
        f.point(r["xr"], dp, r=2.2)
    c.label(f(0, 1.0), "O'", pos="above", gap=3)
    assert DEPTHS == [0.06, 0.11, 0.08] and DEPTHS_FREE == [0.02, 0.05, 0.03]
