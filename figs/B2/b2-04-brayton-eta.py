"""B2, Chapter 4, fig:pwp-brayton-eta, Section 3. The efficiency of a gas turbine against its pressure ratio, with
air at 288.15 K and gamma = 1.4. The solid curve is the ideal cycle, eq:pwp-brayton. The dashed curve has a
compressor that needs 1/0.9 of its ideal work and a turbine that gives 0.9 of its ideal work, an assumed value, with
gas at 1644.15 K (brayton() of _b2_04.py); it gives 0.453 at a ratio of 20, as in Section 3. The dot is the
OGT5-4000F, a ratio of 20.1 and 41 percent (refs/omterra2026ogt5). The asserts check the numbers of Section 3."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_04 import EXP, brayton  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402


def ideal(r):
    return 1 - r ** (-EXP)


def lossy(r):
    return brayton(r, eta_c=0.9, eta_t=0.9)[2]


assert round(ideal(20), 3) == 0.575 and round(ideal(20.1), 3) == 0.576 and round(lossy(20), 3) == 0.453
assert round(brayton(20, eta_c=0.9, eta_t=0.9)[1]) == 793

ALT = ("A graph of efficiency, from 0 to 0.8, against the pressure ratio, from 0 to 40. The solid curve, ideal, "
       "rises steeply from 0 at a ratio of 1 and bends over to about 0.65 at 40. The dashed curve, with losses, "
       "lies below it and rises more slowly, to about 0.45 at a ratio of 20 and 0.48 at 40. A dot at 20.1 "
       "and 0.41, the OGT5-4000F, lies a little below the dashed curve.")


@figure("b2-04-brayton-eta", size=(4.5, 3.0), aspect="auto", alt=ALT)
def brayton_eta(c):
    ph.plot_frame(c, 0, 40, 0, 0.8, x="r_p", y=r"\eta", xticks=[0, 10, 20, 30, 40],
                  yticks=[0, 0.2, 0.4, 0.6, 0.8], grid=False)
    rs = [1 + 0.25 * k for k in range(157)]
    c.curve([(r, ideal(r)) for r in rs], color="series1", width=style.CURVE)
    c.curve([(r, lossy(r)) for r in rs], color="series1", width=style.CURVE, dash="dashed")
    c.text((30, ideal(30) + 0.02), "ideal", pos="above")
    c.text((30, lossy(30) - 0.02), r"each machine loses 10\,\%", pos="below")
    c.point((20.1, 0.41), color="ink")
    c.text((19.6, 0.41), "OGT5-4000F", pos="below left")
