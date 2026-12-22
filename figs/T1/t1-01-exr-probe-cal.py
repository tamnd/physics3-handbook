"""T1, Chapter 1, fig:tem-exr-probe-cal. A DS18B20 probe against a calibrated thermometer.

For exr:tem-lab-probe. Simulated readings: the reading of the probe less that of the thermometer, 0.06, 0.14, 0.24,
0.32 and 0.41 K at 0.0, 17.5, 35.2, 52.6 and 70.1 °C, with error bars of 0.02 K; no line (the reader fits it).
Asserted: the least-squares line has the intercept 0.058 K and the slope 0.0050, and the points lie within 0.01 K of
it.
"""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

T = [0.0, 17.5, 35.2, 52.6, 70.1]
D = [0.06, 0.14, 0.24, 0.32, 0.41]
_fit = ph.linear_fit(T, D)
assert round(_fit.intercept, 3) == 0.058 and round(_fit.slope, 4) == 0.0050
assert all(abs(d - float(_fit(t))) < 0.01 for t, d in zip(T, D))

ALT = ("Simulated readings. A graph of the reading of a probe less that of a calibrated thermometer in kelvins, from "
       "0 to 0.5, against the Celsius temperature, from 0 to 80. Five points with error bars of 0.02 rise almost on "
       "a straight line: 0.06 at 0, 0.14 at 17.5, 0.24 at 35.2, 0.32 at 52.6 and 0.41 at 70.1 degrees.")


@figure("t1-01-exr-probe-cal", size=(WIDE, 2.4), alt=ALT)
def exr_probe_cal(c):
    f = ph.Frame(c, (0, 80), (0, 0.5), box=(0, 0, 3.2, 2.0))
    f.axes(r"\theta", r"\Delta\theta", r"^\circ C", "K", xticks=[0, 20, 40, 60, 80],
           yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], over=0.15)
    f.errorbars(T, D, yerr=0.02, color="accent")
