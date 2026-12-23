"""F1, Chapter 9, fig:pwl-opening. The number of earthquakes in each tenth of magnitude in the five years 2019 to 2023,
from ComCat (data/F1/usgs-comcat), on a log axis. The dots below 4.4 are grey, where the catalogue misses many small
earthquakes. The line in the accent is the Gutenberg-Richter law fitted to the cumulative counts from 5.5 to 7.5,
turned into the count of each tenth; it is dashed outside the range of the fit.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame, log_ticks
from _f1_09 import COUNT, YEARS, gr

XR, YR = (3.8, 8.5), (0.5, 3e4)


def per_bin(m):
    """The fitted count of the tenth of magnitude labelled m in the five years."""
    return YEARS * (gr(m) - gr(m + 0.1))


ALT = ("A graph of the number of earthquakes in five years, on a log axis from 1 to 10 000 up, against the magnitude "
       "M from 4 to 8 across. One dot for each tenth of magnitude. Four grey dots rise from about 3500 at 4.0 to "
       "about 10 000 at 4.3, marked catalogue incomplete. From the peak of about 11 000 at 4.4 the dots fall along a "
       "nearly straight line to about 20 at 7.0 and to 1 or 2 at 8.0 to 8.2, with more scatter at the right. A line in "
       "the accent, marked fitted law, follows the dots from 5.5 to 7.5, and dashed parts of it go on to 4.4 and to "
       "8.2. From 4.4 to 5.2 the dots lie above the dashed part, by up to about 2 times.")


@figure("f1-09-opening", size=(FULL, 3.2), alt=ALT)
def opening(c):
    f = Frame(c, XR, YR, (0, 0, 4.4, 2.8), logy=True)
    yt, yl = log_ticks(0, 4)
    f.axes(xlabel=r"$M$", ylabel="earthquakes in 5 years", xticks=[4, 5, 6, 7, 8], yticks=yt, yticklabels=yl,
           xticklabels=["4", "5", "6", "7", "8"])
    for lo, hi, dash in ((4.4, 5.5, "dashed"), (5.5, 7.5, "solid"), (7.5, 8.25, "dashed")):
        ms = [lo + (hi - lo) * i / 40 for i in range(41)]
        c.path([f(m, per_bin(m)) for m in ms], color="accent", width=1.0, dash=dash)
    for k, n in sorted(COUNT.items()):
        if n > 0:
            f.mark(k / 10, n, color="muted" if k < 44 else "ink", r=1.9)
    c.text(f(3.85, 900), "catalogue incomplete", pos="below right", gap=2, color="mutedtext")
    c.text(f(6.3, per_bin(6.3)), "fitted law", pos="above right", gap=7, color="accent")
