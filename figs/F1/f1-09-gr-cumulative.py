"""F1, Chapter 9, fig:pwl-gr-cumulative. The number of earthquakes of magnitude M or more in one year, the mean of
2019 to 2023 (data/F1/usgs-comcat), on a log axis. The line in the accent is the fit by least squares to the logarithms
from 5.5 to 7.5 (black dots); it is dashed outside that range. The grey dots are outside the range of the fit.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame, log_ticks
from _f1_09 import COUNT, GR_B, YEARS, cum, gr

XR, YR = (3.8, 8.6), (0.1, 3e4)

ALT = ("A graph on a log axis of the number of earthquakes of magnitude M or more in one year, from 0.1 to 10 000 up, "
       "against M from 4 to 8 across. Dots at each tenth of magnitude fall from about 15 000 at 4.0 to 0.8 at 8.0 and "
       "0.2 at 8.2. The black dots from 5.5 to 7.5 lie on a straight line in the accent, marked b = 1.03. The grey "
       "dots at the left lie above the dashed part of the line from 4.1 to 5.2, by up to about 1.6 times at 4.4. Below "
       "4.5 they flatten, and the dot at 4.0 is near the line. At the right the dashed line passes 1.2 at 8.0, "
       "above the dot at 0.8.")


@figure("f1-09-gr-cumulative", size=(WIDE, 2.9), alt=ALT)
def gr_cumulative(c):
    f = Frame(c, XR, YR, (0, 0, 3.6, 2.5), logy=True)
    yt, yl = log_ticks(-1, 4)
    f.axes(xlabel=r"$M$", ylabel=r"$N$ per year", xticks=[4, 5, 6, 7, 8], yticks=yt, yticklabels=yl,
           xticklabels=["4", "5", "6", "7", "8"])
    for lo, hi, dash in ((3.9, 5.5, "dashed"), (5.5, 7.5, "solid"), (7.5, 8.5, "dashed")):
        c.path([f(lo, gr(lo)), f(hi, gr(hi))], color="accent", width=1.0, dash=dash)
    for k in sorted(COUNT):
        m = k / 10
        n = cum(m) / YEARS
        if n > 0:
            f.mark(m, n, color="ink" if 55 <= k <= 75 else "muted", r=1.8)
    c.text(f(6.5, gr(6.5)), f"$b = {GR_B:.2f}$", pos="above right", gap=7, color="accent")
