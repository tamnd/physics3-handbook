"""Q1, Chapter 6, fig:rth-departure. A sketch of the rule of Farwell and Wegner (1954) for alpha particles on lead at
60 degrees: the count over the Rutherford count is 1 below E0 = 27.5 MeV and exp(-0.26 (K - E0)/MeV) above. At E0 the
distance of closest approach of eq:rth-rmin, for a nucleus at rest, is 1.5 d = 12.9 fm; the recoil (d_cm of
eq:rth-recoil-d with the angle in the centre-of-mass frame) makes it 13.0 fm, 1 percent more."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_06 import closest  # noqa: E402

from phb.figlib import WIDE, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot on a logarithmic scale of the count divided by the Rutherford count, from 0.01 to 2, against the "
       "kinetic energy of the alpha particles from 10 to 45 MeV. A horizontal line at 1 runs from 10 MeV to a dashed "
       "vertical line at 27.5 MeV. From there the curve falls as a straight line on this scale to about 0.02 at 42 "
       "MeV. The dashed line is labelled r min = 12.9 fm.")

E0, KS = 27.5, 0.26
M_ALPHA, M_PB = 4.001506, 207.976652    # u, the nuclear masses of helium 4 and lead 208 (AME2020, less electrons)
D = closest(E0, z=82)
D_CM = D * (1 + M_ALPHA / M_PB)
B = D / 2 / math.tan(math.radians(30))
R_MIN = D / 2 * (1 + 1 / math.sin(math.radians(30)))


def ratio(k: float) -> float:
    return 1.0 if k <= E0 else math.exp(-KS * (k - E0))


assert f"{D:.3f}" == "8.587" and f"{B:.2f}" == "7.44" and f"{D_CM:.2f}" == "8.75" and f"{R_MIN:.1f}" == "12.9"
assert f"{ratio(42):.3f}" == "0.023"


@figure("q1-06-departure", size=(WIDE, 2.3), alt=ALT)
def departure(c):
    g = ph.Frame(c, (10, 45), (-2, math.log10(2)), box=(0, 0, 4.6, 2.6))
    g.axes(r"K\;(\mathrm{MeV})", r"\sigma/\sigma_\mathrm{R}", xticks=[10, 20, 30, 40], yticks=[-2, -1, 0],
           yticklabels=["0.01", "0.1", "1"])
    g.curve(lambda k: math.log10(ratio(k)), 10, 42, n=350)
    c.segment(g(E0, -2), g(E0, math.log10(2)), color="muted", dash="dashed")
    c.label(g(E0, -1.6), r"r_\mathrm{min} = 12.9\ \mathrm{fm}", pos="left", gap=4)
