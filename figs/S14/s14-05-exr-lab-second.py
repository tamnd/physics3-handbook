"""S14, Chapter 5, fig:tdm-exr-lab-second (exr:tdm-lab-second). A student's graph of a second run of the table launch
(SIMULATED readings, RUN2 of _s14_05b: a bench 0.905 m high, true speeds 0.60, 0.85 and 1.05 m/s, default_rng(523),
the scatter of the lab). The line is the prediction R = v sqrt(2H/g), with the fall time 0.4295 s. The dots are the
mean ranges of the student's report: the student measured each range from the leg of the bench, which stands 3.0 cm
in from the edge, so each dot is 3.0 cm above the true mean range. The error bars are the half ranges: 0.01 m/s
across and 0.6 cm up and down.
"""

from _s14_05b import RUN2_STUDENT, RUN2_T, RUN2_VM

from phb.figlib import figure
from phb.figlib import physics as ph

assert [f"{r:.1f}" for r in RUN2_STUDENT] == ["28.5", "39.6", "48.1"], RUN2_STUDENT

ALT = ("A graph of the range R in centimetres, from 0 to 55, against the launch speed v in metres per second, "
       "from 0 to 1.2. A straight line marked predicted rises from the origin to about 51 cm at 1.2 m/s. Three "
       "dots with small error bars, at v = 0.59, 0.85 and 1.05 m/s and R = 28.5, 39.6 and 48.1 cm, all lie about "
       "3 cm above the line.")


@figure("s14-05-exr-lab-second", size=(4.4, 2.5), aspect="auto", alt=ALT)
def exr_lab_second(c):
    f = ph.Frame(c, (0, 1.2), (0, 55))
    f.axes("v", "R", "m/s", "cm", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], yticks=[0, 10, 20, 30, 40, 50],
           over=(0.05, 2.5))
    f.curve(lambda v: 100 * RUN2_T * v, 0, 1.2, color="accent")
    c.text(f(1.0, 100 * RUN2_T * 1.0), "predicted", pos="below right", gap=6, color="accent")
    f.errorbars(RUN2_VM, RUN2_STUDENT, yerr=0.6, xerr=0.01, r=2.2)
