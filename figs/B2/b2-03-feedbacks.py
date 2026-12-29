"""B2, Chapter 3, fig:ghg-feedbacks, Section 5 (feedbacks). The parts of the climate feedback parameter from the
report of 2021, Table 7.10 (p. 978, refs/forster2021), in the sign of the book: the Planck response 3.22 [3.0 to
3.4], water vapour and lapse rate -1.30 [-1.5 to -1.1], ice and snow (surface albedo) -0.35 [-0.60 to -0.10], clouds
-0.42 [-0.94 to 0.10], plants and chemistry (biogeophysical and non-CO2 biogeochemical) +0.01 [-0.25 to 0.27], and
their sum lambda_c = 1.16 [0.51 to 1.81] W/(m^2 K) (eq:ghg-feedback-sum). The ranges are the very likely ones; the
report gives each with the opposite sign."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03b import FEEDBACKS, LAM_SUM  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ROWS = [(name, v, r, "series1" if v > 0 else "series2") for name, v, r in FEEDBACKS] + \
    [(r"$\lambda_\mathrm{c}$", LAM_SUM[0], LAM_SUM[1], "ink")]
assert all(r[0] <= v <= r[1] for _, v, r, _ in ROWS)

ALT = ("A chart of horizontal bars in watts per square metre per kelvin, from -2 to 4, with a thin line across each "
       "bar for its range. From the top: Planck, a long bar to the right to about 3.2; water vapour and lapse rate, a "
       "bar to the left to about -1.3; ice and snow, to the left to about -0.35; clouds, to the left to about -0.4, "
       "with the widest range, from about -0.9 to 0.1; plants and chemistry, almost zero; and lambda c, the sum, to "
       "the right to about 1.2, with a range from about 0.5 to 1.8.")


@figure("b2-03-feedbacks", size=(5.3, 2.5), aspect="auto", alt=ALT)
def feedbacks(c):
    n = len(ROWS)
    ph.plot_frame(c, -2, 4, 0, n + 0.3, x=r"\lambda", xunit=r"W/(m^2\,K)", y="", xticks=[-2, -1, 0, 1, 2, 3, 4],
                  yticks=[], grid=False)
    c.segment((0, 0), (0, n + 0.3), color="muted", width=0.5)
    c.segment((-2, 1), (4, 1), color="muted", width=0.4, dash="dotted")
    for i, (name, v, (lo, hi), col) in enumerate(ROWS):
        y = n - 0.5 - i
        c.region([(0, y - 0.3), (v, y - 0.3), (v, y + 0.3), (0, y + 0.3)], color=col, k=0.55)
        c.segment((lo, y), (hi, y), color="ink", width=0.7)
        for x in (lo, hi):
            c.segment((x, y - 0.12), (x, y + 0.12), color="ink", width=0.7)
        if name.startswith("$"):
            c.label((-2.1, y), name[1:-1], pos="left")
        else:
            c.text((-2.1, y), name, pos="left")
