"""B2, Chapter 4, fig:pwp-lab-load, Section 6. The efficiency 3.6 P/H of each hour against the gross load P, for
Springerville 1 (coal) and West Phoenix CC5B (combined cycle), from data/B2/campd-arizona (refs/epa2026campd). The
curves are 3.6 P/(H0 + b P) with the lines of tbl:pwp-lab-fits; the open dots are the five hours of CC5B under
150 MW, left out of its line."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_04lab import CC, COAL, line_eta  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Two scatter plots of the efficiency of each hour, from 0.25 to 0.50, against the gross load in megawatts. "
       "Left, the coal unit: 336 dots from about 150 to 420 megawatts, rising from about 0.345 at the left to about "
       "0.38 at the right, along a gently rising curve; a few dots lie apart, from 0.31 to 0.44. Right, the "
       "combined cycle: dots from about 160 to 265 megawatts, rising from about 0.44 to 0.465 along a rising curve, and "
       "five open dots between 105 and 145 megawatts, low, from 0.27 to 0.38.")


@figure("b2-04-lab-load", size=(5.3, 2.6), panels=2, share=False, aspect="auto", alt=ALT)
def lab_load(a, b):
    for c, u, x0, x1, xt, color, name in ((a, COAL, 100, 450, [100, 200, 300, 400], "series1", "coal unit"),
                                          (b, CC, 100, 280, [100, 150, 200, 250], "series2", "combined cycle")):
        ph.plot_frame(c, x0, x1, 0.25, 0.5, x="P", xunit="MW", y=r"\eta", xticks=xt,
                      yticks=[0.25, 0.3, 0.35, 0.4, 0.45, 0.5], grid=False)
        for p, e, k in zip(u["P"], u["eta"], u["keep"]):
            c.point((p, e), r=0.9, color=color, hollow=not k)
        lo, hi = (150, 410) if u is COAL else (150, 262)
        c.curve([(lo + (hi - lo) * k / 60, line_eta(u, lo + (hi - lo) * k / 60)) for k in range(61)], color="ink",
                width=style.CURVE)
        c.text(((x0 + x1) / 2, 0.29), name, pos="center")
