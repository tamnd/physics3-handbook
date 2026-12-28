"""Q2, Chapter 2, fig:sst-ex-thickness. The energy of the first line of a layer of gallium arsenide at 2 K against its
thickness, from eq:sst-photon with the numbers of the text (exr:sst-layer). The dashed line is the gap, 1.519 eV.
"""

import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02b import photons  # noqa: E402

assert [f"{photons(t)[0]:.0f}" for t in (5, 6, 8, 12)] == ["1605", "1589", "1568", "1546"]
YS = [1.50, 1.52, 1.54, 1.56, 1.58, 1.60, 1.62, 1.64, 1.66]
ALT = ("The photon energy from 1.50 to 1.66 electronvolts against the thickness from 0 to 20 nanometres. The "
       "curve falls steeply from 1.66 at 3 nanometres to 1.59 at 6, then more and more slowly to 1.53 at 20. A "
       "dashed horizontal line lies at 1.519, and the curve stays above it.")


@figure("q2-02-ex-thickness", size=(WIDE, 2.7), alt=ALT)
def ex_thickness(c):
    g = ph.Frame(c, (0, 20), (1.50, 1.66), box=(0, 0, 7.4, 4.6))
    g.axes("L", "hf", "nm", "eV", xticks=range(0, 21, 2), yticks=YS, yticklabels=[f"{y:.2f}" for y in YS],
           over=(0.2, 0.1))
    c.segment(g(0, 1.519), g(20, 1.519), color="ink", width=style.VECTOR, dash="dashed")
    g.curve(lambda t: photons(t)[0] / 1000, 3, 20, n=120, color="accent")
