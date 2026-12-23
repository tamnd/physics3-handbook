"""S15, Chapter 1, fig:fan-exr-phone (exr:fan-phone-tilts). SIMULATED readings (PH_* of _s15_01c.py, seed 1531): the
reading of the phone along y against sin(theta) for a hinged board at 10, 20, 30, 40 and 50 degrees, with error bars
of 0.03 m/s^2 (smaller than the dots). No line: the reader draws it (least squares slope 9.82 m/s^2).
"""

from _s15_01c import PH_ALONG, PH_FIT, PH_SCATTER, PH_X

from phb.figlib import figure
from phb.figlib import physics as ph

assert PH_ALONG == [1.70, 3.34, 4.94, 6.28, 7.52] and f"{PH_FIT[0]:.2f}" == "9.82"

ALT = ("A graph of simulated readings: the reading along y in metres per second squared, from 0 to 8, against sine "
       "theta, from 0 to 0.8. Five dots rise from about 1.7 at sine theta of 0.17 to about 7.5 at 0.77, close to a "
       "straight line through the origin. The error bars are smaller than the dots.")


@figure("s15-01-exr-phone", size=(3.4, 2.1), aspect="auto", alt=ALT)
def phone(c):
    f = ph.Frame(c, (0, 0.8), (0, 8), box=(0, 0, 2.4, 1.6))
    f.axes(r"\sin\theta", r"\text{along } y", "", "m/s^2", xticks=[0, 0.2, 0.4, 0.6, 0.8],
           yticks=[0, 2, 4, 6, 8], over=(0.12, 0.1))
    f.errorbars(PH_X, PH_ALONG, yerr=[PH_SCATTER] * len(PH_X), color="series1")
