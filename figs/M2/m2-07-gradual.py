"""M2, Chapter 7, fig:trw-gradual. A gradual change of impedance reflects little.

(a) The bell of a brass instrument: the air column widens slowly, so the impedance seen by the sound changes over a
length of several wavelengths (sec:trw-matching names it in words). (b) The size of the reflection coefficient of a
harmonic wave at a change from Z1 to 9 Z1 spread over the length l, with ln Z growing linearly along it, against
l in wavelengths (_m2_07.taper_r). At l = 0 the change is a step and |R| = 0.8, as at a join. Over one wavelength or
more the reflection is below 0.02.
"""

import numpy as np

from _m2_07 import taper_r

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) The outline of the bell of a trumpet, a tube that widens slowly and then fast at its open end. (b) A "
       "graph of the size of the reflection coefficient against the length of a gradual change in wavelengths, from "
       "0 to 3. It starts at 0.8 for a sudden step, falls fast to nearly zero at half a wavelength, and stays below "
       "about 0.02 beyond one wavelength.")


@figure("m2-07-gradual", size=(FULL, 1.9), panels=2, ratios=(1.0, 1.2), share=False, alt=ALT)
def gradual(a, b):
    xs = np.linspace(0, 2.4, 200)
    r = 0.08 + 0.02 * xs + 0.6 * np.exp(3.2 * (xs - 2.4))
    a.path(list(zip(xs, r)), color="ink", width=1.2)
    a.path(list(zip(xs, -r)), color="ink", width=1.2)
    a.segment((-0.6, 0.08), (0, 0.08), color="ink", width=1.2)
    a.segment((-0.6, -0.08), (0, -0.08), color="ink", width=1.2)
    a.arrow((-0.5, 0), (0.6, 0), color="muted", width=style.CTRL)
    a.text((1.2, -0.45), "bell", pos="below")
    a.caption = "the bell of a trumpet"
    f = ph.Frame(b, (0, 3), (0, 0.8), box=(0, 0, 2.8, 1.5))
    f.axes("l/\\lambda", "|\\mathcal{R}|", xticks=[0, 1, 2, 3], yticks=[0, 0.4, 0.8])
    ls = np.linspace(0, 3, 241)
    f.curve((ls, np.array([abs(taper_r(v, 1.0, 9.0)) for v in ls])), color="accent")
    b.caption = "reflection against the length of the change"


assert abs(taper_r(1.0, 1.0, 9.0)) < 0.02 and abs(abs(taper_r(0.0, 1.0, 9.0)) - 0.8) < 1e-9
