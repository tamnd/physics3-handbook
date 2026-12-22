"""T1, Chapter 1, fig:tem-scales-disagree. The reading of three two-point scales minus the gas scale, 0 to 100 °C.

From _t1_01. (a) The platinum sensor of IEC 60751 (series colour 2), whose straight-line scale reads high, +0.37 K at 50 °C,
and the type K thermocouple of NIST Monograph 175 (series1), which reads low, -0.61 K at 50 °C and -0.65 K at most,
near 40 °C. (b) The thermistor with beta = 3950 K: on a straight-line scale of its resistance (series colour 2) it reads
+41.2 K at 50 °C and up to 47.7 K near 30 °C; on a straight-line scale of the logarithm of its resistance (series1)
+7.7 K at 50 °C. All curves are zero at 0 and 100 °C. All asserted.
"""

from _t1_01 import k_emf, pt_r, th_lnr, th_r, two_point

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def dev(f):
    return lambda t: two_point(f, t) - t


TS = [0.5 * k for k in range(201)]
assert round(dev(pt_r)(50), 2) == 0.37 and round(dev(k_emf)(50), 2) == -0.61
assert round(min(dev(k_emf)(t) for t in TS), 2) == -0.65 and round(dev(th_r)(50), 1) == 41.2
assert round(max(dev(th_r)(t) for t in TS), 1) == 47.7 and round(dev(th_lnr)(50), 1) == 7.7
assert all(abs(dev(f)(t)) < 1e-9 for f in (pt_r, k_emf, th_r, th_lnr) for t in (0.0, 100.0))

ALT = ("Two graphs of a reading minus the reading of the gas thermometer, in kelvins, against the temperature from 0 "
       "to 100 degrees Celsius. (a) The platinum sensor lies above zero, with a hump of 0.37 kelvins at 50 degrees; "
       "the type K thermocouple lies below zero, with a dip of 0.61 kelvins at 50 degrees. (b) The thermistor on a "
       "straight-line scale of its resistance is off by up to 48 kelvins; on a scale of the logarithm of its "
       "resistance, by up to about 8 kelvins. All curves are zero at 0 and at 100 degrees.")


@figure("t1-01-scales-disagree", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def scales(a, b):
    f = ph.Frame(a, (0, 100), (-0.8, 0.6), box=(0, 0, 2.2, 1.9))
    f.axes(r"\theta", r"\theta_X - \theta", r"^\circ C", "K", xticks=[0, 50, 100],
           yticks=[-0.8, -0.4, 0, 0.4], over=0.15, xat=-0.8)
    a.path([f(0, 0), f(100, 0)], color="muted", width=style.CTRL)
    f.curve(dev(pt_r), 0, 100, color="series2")
    f.curve(dev(k_emf), 0, 100, color="series1")
    a.text(f(50, dev(pt_r)(50)), "platinum", pos="above", gap=3, size="footnotesize", color="series2")
    a.text(f(50, dev(k_emf)(50)), "type K", pos="below", gap=3, size="footnotesize", color="series1")
    a.caption = "platinum and type K"

    g = ph.Frame(b, (0, 100), (-5, 55), box=(0, 0, 2.2, 1.9))
    g.axes(r"\theta", r"\theta_X - \theta", r"^\circ C", "K", xticks=[0, 50, 100], yticks=[0, 20, 40],
           over=0.15, xat=-5)
    b.path([g(0, 0), g(100, 0)], color="muted", width=style.CTRL)
    g.curve(dev(th_r), 0, 100, color="series2")
    g.curve(dev(th_lnr), 0, 100, color="series1")
    b.label(g(60, dev(th_r)(60)), "R", pos="above right", gap=2, color="series2")
    b.label(g(50, dev(th_lnr)(50)), r"\ln R", pos="above", gap=3, color="series1")
    b.caption = "thermistor"
