"""M2, Chapter 7, fig:trw-quarter-layer. A quarter-wave layer between two strings.

(a) A string of 1 g/m, a layer of 9 g/m and a string of 81 g/m at 10 N, so Z = 0.1, 0.3 and 0.9 kg/s
(sims/M2/join). The first echo comes from the front of the layer; the second comes from its back, after a trip of
half a wavelength through the layer. (b) The size of the reflection coefficient of a harmonic wave against the
thickness of the layer in wavelengths of the layer, from _m2_07.layer_r: 0.8 with no layer and with a half-wave
layer, 0 at a quarter wavelength (16.7 mm at 500 Hz; the simulation finds 4.2e-13).
"""

import numpy as np

from _m2_07 import ZA, ZB, ZL, layer_r

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) Three strings in a row, thin, middle and thick, the middle one a short layer a quarter of its wavelength "
       "long. An arrow of the incoming wave goes right. Two arrows of echoes go back to the left: one from the front "
       "of the layer and one from its back. (b) A graph of the size of the reflection coefficient against the "
       "thickness of the layer, from 0 to 1 wavelength of the layer. It is 0.8 at 0, falls to 0 at a quarter, "
       "rises to 0.8 at a half, and falls to 0 again at three quarters.")


@figure("m2-07-quarter-layer", size=(FULL, 2.0), panels=2, ratios=(1.15, 1.0), share=False,
        alt=ALT)
def layer(a, b):
    a.segment((-1.6, 0), (0, 0), color="ink", width=0.6)
    a.segment((0, 0), (0.8, 0), color="ink", width=1.6)
    a.segment((0.8, 0), (2.0, 0), color="ink", width=3.2)
    for x in (0, 0.8):
        a.point((x, 0), r=2.2, color="accent")
    a.label((-0.8, 0), "Z_1", pos="below")
    a.label((0.4, 0), "Z_2", pos="below")
    a.label((1.4, 0), "Z_3", pos="below")
    a.arrow((-1.5, 0.7), (-0.3, 0.7))
    a.text((-0.9, 0.7), "incoming", pos="above")
    a.path([(0.0, 0.5), (-0.6, 0.35)], color="ink", width=style.VECTOR, arrow="->")
    a.path([(0.8, 0.3), (0.05, 0.2), (-0.6, 0.05)], color="ink", width=style.VECTOR, arrow="->", dash="dashed")
    a.text((-0.65, 0.35), "1st echo", pos="left")
    a.text((-0.65, 0.05), "2nd echo", pos="left")
    ph.dimension(a, (0, -0.55), (0.8, -0.55), "\\lambda_2/4")
    a.caption = "two echoes"
    f = ph.Frame(b, (0, 1), (0, 1), box=(0, 0, 2.5, 1.5))
    f.axes("d/\\lambda_2", "|\\mathcal{R}|", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 0.4, 0.8])
    ds = np.linspace(0, 1, 401)
    f.curve((ds, np.array([abs(layer_r(d, ZA, ZL, ZB)) for d in ds])), color="accent")
    b.caption = "reflection against thickness"
