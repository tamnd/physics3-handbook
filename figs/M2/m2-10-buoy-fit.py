"""M2, Chapter 10, fig:dsp-buoy-fit. Measured: the ridge frequency of the swell at NDBC buoy 46086 from 26 to 30
November 2024 (_m2_10c.RIDGE, one point each 30 minutes). (a) The points in the fit window, 36 h to 102 h, are
full; the others are hollow. The line is the least squares fit: slope 0.0067 Hz per day, so D = g/(4 pi fdot) =
10 000 km. (b) D from the fits on 20 windows, with the start from 30 h to 42 h and the end from 90 h to 108 h,
against the end of the window: from 9200 km to 10 600 km."""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

from _m2_10c import D_HI, D_LO, ENDS, FIT, FITS, HOURS, RIDGE, STARTS, WINDOW

ALT = ("Left: the frequency of the swell peak at the buoy every half hour against time over five days. Inside the "
       "fit window, from the middle of the second day to the early fifth day, the points climb on a straight line "
       "from about 0.052 to 0.070 hertz; the fitted line has a slope of 0.0067 hertz per day. Right: the distance "
       "to the storm from fits on twenty different windows. The values lie between 9200 and 10600 kilometres, "
       "around 10000 kilometres.")


@figure("m2-10-buoy-fit", size=(FULL, 2.5), panels=2, ratios=(1.5, 1), share=False, alt=ALT)
def fit(a, b):
    d = HOURS / 24
    f = ph.Frame(a, (0, 5), (0.04, 0.08), box=(0, 0, 6.0, 3.4))
    f.axes("t", "f", "d", "Hz", xticks=(0, 1, 2, 3, 4, 5), yticks=(0.04, 0.05, 0.06, 0.07, 0.08), over=0.3)
    inside = (HOURS >= WINDOW[0]) & (HOURS <= WINDOW[1])
    for x, y, ins in zip(d, RIDGE, inside):
        if 0.04 <= y <= 0.08:
            f.point(x, y, r=1.1, hollow=not ins, color="accent" if ins else "mutedtext")
    a.path(f.fn(lambda t: FIT["a"] + FIT["b"] * 24 * t, 1.0, 4.75, 2), color="ink", width=style.VECTOR)
    for h in WINDOW:
        a.path([f(h / 24, 0.04), f(h / 24, 0.08)], color="mutedtext", width=style.CONSTR, dash="dashed")
    a.label(f(2.6, FIT["a"] + FIT["b"] * 24 * 2.6), "m = 0.0067\\ \\mathrm{Hz/d}", pos="above left", gap=4)
    a.caption = "the ridge and its fit"
    g = ph.Frame(b, (88, 110), (8500, 11000), box=(0, 0, 3.6, 3.4))
    g.axes("t_\\mathrm{end}", "D", "h", "km", xticks=ENDS, yticks=(8500, 9000, 9500, 10000, 10500, 11000),
           over=0.3)
    b.path([g(88, D_LO), g(110, D_LO), g(110, D_HI), g(88, D_HI)], color=None, closed=True,
           fill=tint("accent", 0.85), layer=0)
    for k, s in enumerate(STARTS):
        for j, e in enumerate(ENDS):
            q = FITS[k * len(ENDS) + j]
            g.point(e + (k - 2) * 0.8, q["D"], r=1.3, color="accent" if (s, e) == WINDOW else "ink")
    b.caption = "D from 20 windows"
    assert np.isfinite(RIDGE).all()
