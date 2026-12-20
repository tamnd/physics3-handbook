"""M2, Chapter 5, fig:chn-lab-results (sec:chn-beaded-string). The results of the simulated runs of the lab, not a
measurement: the readings of data/M2/chn-beaded-string and the analysis of _m2_05_lab (F_T = 2.481 N, m = 20.6 g,
a = 0.200 m, omega0 = 24.54 rad/s). (a) The measured f_n = 10/t10 against k_n = n pi/D, D = 1.200 m, with the error
0.006 s of t10; the dispersion relation of the chain, f = (omega0/pi) sin(ka/2) (eq:chn-dispersion), from k = 0 to
the cut-off at k = pi/a, where f = omega0/pi = 7.81 Hz; and the dashed line f = vk/(2 pi) of a smooth string of the
same mass per length and tension, v = sqrt(F_T D/0.103 kg) = 4.91 m/s, cut at the top of the frame. (b) The measured
frequency minus the model f_n = (omega0/pi) sin(n pi/12), in mHz, with the combined error of the two (the model has
0.32 percent from F_T and m)."""

import math

import numpy as np

from _m2_05_lab import A, DF_MEAS, DF_MODEL, F_MEAS, F_MODEL, KN, OMEGA0, V_STRING
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs of simulated readings, not a measurement. Left: the frequency in hertz, from 0 to 11, against the "
       "wave number k in radians per metre, from 0 to 16. Five dots at 2.6, 5.2, 7.9, 10.5 and 13.1 radians per "
       "metre, at 2.02, 3.90, 5.51, 6.77 and 7.51 hertz, lie on a curve that rises straight at first and bends over "
       "to a flat top at 7.81 hertz, the cut-off, at k equals pi over a, 15.7 radians per metre. A dashed straight "
       "line for a smooth string leaves the origin along the curve and rises above it, to 10.2 hertz at the fifth "
       "dot. Right: the measured frequency minus the model in millihertz, from minus 80 to 80, against the same k. "
       "The five dots lie at 1, minus 6, minus 13, 1 and minus 37 millihertz, and each error bar, from 6 to 42 "
       "millihertz, reaches the zero line.")

FC = OMEGA0 / math.pi
KC = math.pi / A
RES = 1000 * (F_MEAS - F_MODEL)
DRES = 1000 * np.hypot(DF_MEAS, DF_MODEL)


@figure("m2-05-lab-results", size=(FULL, 2.8), alt=ALT)
def lab_results(c):
    c.view(0, 10.6, 0, 5.6)
    f = ph.Frame(c, (0, 16), (0, 11), box=(0.9, 0.5, 5.0, 4.9))
    f.axes("k", "f", r"rad/m", "Hz", xticks=[0, 4, 8, 12, 16], yticks=[0, 2, 4, 6, 8, 10], grid=False)
    c.path([f(0, FC), f(16, FC)], color="muted", width=style.CTRL, dash="dotted")
    c.path([f(KC, 0), f(KC, 11)], color="muted", width=style.CTRL, dash="dotted")
    kmax = 11 * 2 * math.pi / V_STRING
    f.curve(lambda k: V_STRING * k / (2 * math.pi), 0, kmax, color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda k: FC * np.sin(k * A / 2), 0, KC, color="accent")
    f.errorbars(KN, F_MEAS, yerr=DF_MEAS, r=2.0)
    c.label(f(0.3, FC), r"\text{cut-off}\ \omega_0/\pi", pos="above right")
    c.label(f(KC, 3.0), r"k = \pi/a", pos="left")
    c.label(f(11.0, 9.8), r"\text{string}", pos="left")
    c.text((0.3, 5.3), "(a)", pos="right")
    g = ph.Frame(c, (0, 16), (-80, 80), box=(7.1, 0.5, 9.8, 4.9))
    g.axes("k", r"f - f_\text{model}", r"rad/m", "mHz", xticks=[0, 4, 8, 12, 16], yticks=[-80, -40, 0, 40, 80],
           grid=False)
    c.path([g(0, 0), g(16, 0)], color="muted", width=style.CTRL)
    g.errorbars(KN, RES, yerr=DRES, r=2.0)
    c.text((6.0, 5.3), "(b)", pos="right")
