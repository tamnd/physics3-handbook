"""M2, Chapter 8, fig:stw-lab-tube-fit. The simulated readings of part two of lab:stw-string-tube (_m2_08_lab). Not
a measurement.

(a) The twelve loud lengths L_j in mm against t_j = (2j - 1)/(4f) in ms, with the unweighted straight line: slope
v = 345.5(20) m/s (mm/ms) and intercept -Delta L = -7.9(10) mm, marked by a hollow dot at t_j = 0. The inset, in
the empty upper left, gives the residuals L_j minus the line, all within 2.5 mm, against the same t_j.
(b) The speed 2f(L_2 - L_1) from the first two lengths at each tone, with the error 2f x 2.8 mm (two lengths, each
2 mm), and the fit as a grey band 345.5 +- 2.0 m/s.
"""

import numpy as np
from _m2_08_lab import DV_PAIR, DV_TUBE, FIT_TUBE, L_J, RES_TUBE, T_J, TONES, V_PAIR, V_TUBE

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert np.all(np.abs(RES_TUBE) < 3.0)
assert np.all(V_PAIR - DV_PAIR > 325) and np.all(V_PAIR + DV_PAIR < 368)

ALT = ("Simulated readings. (a) A graph of the loud length in millimetres, from minus 20 to 300, against t j in "
       "milliseconds, from 0 to 0.8. Twelve dots lie on a straight line that rises from minus 8 millimetres at zero "
       "to about 270 millimetres at 0.8 milliseconds. A small inset shows how far each dot lies from the line: all "
       "within 3 millimetres, above and below at random. (b) A graph of the speed of sound in metres per second, "
       "from 325 to 370, against the tone in hertz, from 1000 to 1800. Five dots with error bars scatter between "
       "338 and 355; the error bars grow with the tone. A grey horizontal band at 345.5, 4 metres per second wide, "
       "gives the speed from the fit, and every error bar overlaps it.")


@figure("m2-08-lab-tube-fit", size=(FULL, 2.5), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def lab_tube_fit(a, b):
    f = ph.Frame(a, (0, 0.85), (-20, 300), box=(0, 0, 2.6, 2.0))
    f.axes("t_j", "L_j", "ms", "mm", xticks=[0, 0.2, 0.4, 0.6, 0.8], yticks=[0, 100, 200, 300], over=0.15)
    a.segment(f(0, 0), f(0.85, 0), color="muted", width=style.CONSTR)
    f.fit_line(FIT_TUBE, 0, 0.82, color="accent")
    for t, x in zip(T_J, L_J, strict=True):
        f.point(t, x, color="ink", r=1.7)
    f.point(0, FIT_TUBE.intercept, color="accent", hollow=True, r=2.0)
    a.label(f(0, FIT_TUBE.intercept), r"-\Delta L", pos="right", color="accent", gap=5)
    a.label(f(0.62, FIT_TUBE(0.62)), r"\text{slope } v", pos="below right", color="accent")
    g = ph.Frame(a, (0, 0.85), (-4, 4), box=(0.18, 1.25, 1.25, 1.85))
    a.path([g(0, -4), g(0.85, -4), g(0.85, 4), g(0, 4)], color="mutedtext", width=style.CONSTR, closed=True,
           fill="white")
    a.segment(g(0, 0), g(0.85, 0), color="accent", width=style.CTRL)
    for t, r in zip(T_J, RES_TUBE, strict=True):
        g.point(t, r, color="ink", r=1.2)
    a.label(g(0.85, 3), r"\pm 4\ \mathrm{mm}", pos="right", size="small", gap=3)
    a.caption = "the lengths and the line"

    h = ph.Frame(b, (900, 1900), (325, 370), box=(0, 0, 2.2, 2.0))
    h.axes("f", "v", "Hz", "m/s", xticks=TONES, yticks=[330, 340, 350, 360, 370],
           xticklabels=["1000", "", "1400", "", "1800"], over=0.15)
    b.region([h(900, V_TUBE - DV_TUBE), h(1900, V_TUBE - DV_TUBE), h(1900, V_TUBE + DV_TUBE),
              h(900, V_TUBE + DV_TUBE)], "muted", k=0.55)
    b.segment(h(900, V_TUBE), h(1900, V_TUBE), color="muted", width=style.CTRL)
    h.errorbars(TONES, V_PAIR, yerr=DV_PAIR, color="ink", r=1.9)
    b.label(h(1900, V_TUBE), r"\text{fit}", pos="right", color="mutedtext")
    b.caption = "the speed at each tone"
