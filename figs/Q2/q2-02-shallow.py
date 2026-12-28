"""Q2, Chapter 2, fig:sst-shallow. The density of the only bound state of a well of 0.5 nm and 0.1 eV: 1/kappa =
1.68 nm, and 0.75 of the area outside the well (ex:sst-shallow, asserted).
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import radius, well, zeros  # noqa: E402

Z0 = radius(0.1, 0.5)
Z = zeros(Z0)[0]
ZETA = math.sqrt(Z0 * Z0 - Z * Z)
assert (f"{0.25 / ZETA:.2f}", f"{(Z / Z0) ** 2 / (1 + ZETA):.2f}") == ("1.68", "0.75")
ALT = ("The density over the place from minus 5 to 5 nanometres. It has a rounded top in the middle, at about 0.5 per "
       "nanometre, and falls evenly on both sides to nearly nothing at 5 nanometres. A narrow grey strip in the "
       "middle, half a nanometre wide, marks the well.")


@figure("q2-02-shallow", size=(WIDE, 2.1), alt=ALT)
def shallow(c):
    g = ph.Frame(c, (-5, 5), (0, 0.6), box=(0, 0, 8.2, 3.4))
    c.region([g(-0.25, 0), g(0.25, 0), g(0.25, 0.6), g(-0.25, 0.6)], color="muted", k=0.7)
    g.axes("x", r"|\psi|^2", "nm", "nm^{-1}", xticks=[-4, -2, 0, 2, 4], yticks=[0, 0.2, 0.4, 0.6], over=(0.2, 0.1))
    g.curve(lambda x: 2 * well(1, Z0, 2 * x) ** 2, n=400, color="accent")
