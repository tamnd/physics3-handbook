"""Q2, Chapter 11, fig:ptb-opening. The red line of hydrogen at 300 K, with a coarse and with a fine instrument.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import BOHR, HEAT, light, near  # noqa: E402

COARSE = 0.35  # nm, the width of the simple spectrometer (it shows a bell curve of 0.8 nm)
XS = [656.44 + 0.05 * i / 400 for i in range(401)]
FINE = [light(x, HEAT) for x in XS]
PEAKS = [x for x, a, b, c in zip(XS[1:], FINE, FINE[1:], FINE[2:]) if b > a and b > c]
assert len(PEAKS) == 2 and near(PEAKS[1] - PEAKS[0], 0.014, 7e-4), PEAKS
assert near(COARSE / HEAT, 100, 5)
ALT = ("Two plots of brightness against the wavelength. Picture a, from 655 to 658 nanometres: one broad red bell with its top at 656.46. "
       "Picture b, from 656.44 to 656.49: two red peaks, a lower one at 656.453 and a higher one at 656.467, with a valley "
       "between them that does not reach the bottom. A dashed line at 656.470 stands to the right of the higher peak.")


@figure("q2-11-opening", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def opening(a, b):
    for p, x0, x1, width, marks in ((a, 655, 658, COARSE, [655, 656, 657, 658]), (b, 656.44, 656.49, HEAT, [656.45, 656.47, 656.49])):
        top = max(light(x0 + (x1 - x0) * i / 400, width) for i in range(401))
        g = ph.Frame(p, (x0, x1), (0, 1.15), box=(0, 0, 4.4, 3.0))
        g.axes(r"\lambda", "", "nm", "", xticks=marks, xticklabels=[f"{m:g}" for m in marks], yticks=(), over=(0.15, 0.15), grid=False)
        p.region([g(x0, 0)] + [g(x0 + (x1 - x0) * i / 300, light(x0 + (x1 - x0) * i / 300, width) / top) for i in range(301)] + [g(x1, 0)],
                 color="accent", k=0.8)
        g.curve(lambda x: light(x, width) / top, n=400)
        p.segment(g(BOHR, 0), g(BOHR, 1.12), color="ink", width=style.CTRL, dash="dashed")
        p.text(g(x0, 1.15), "light", pos="right", gap=6)
    a.caption, b.caption = "a simple spectrometer", "a hundred times sharper"
