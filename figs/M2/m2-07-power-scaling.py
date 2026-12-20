"""M2, Chapter 7, fig:trw-power-scaling. The power of a harmonic wave on the rope of ex:trw-rope-power.

P = (1/2) mu v omega^2 A^2 (eq:trw-power-harmonic) with mu = 0.20 kg/m and F_T = 40 N (v = 14.1 m/s). (a) P against
the amplitude A at f = 5.0 Hz. (b) P against the frequency f at A = 1.0 cm. Both are parabolas through the origin:
doubling A or f gives four times the power. The dot is the example, 0.14 W.
"""

import numpy as np

from _m2_07 import A_ROPE, F_ROPE, MU_ROPE, P_ROPE, V_ROPE

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two graphs of the power of a wave on a rope. (a) Power from 0 to 0.6 watts against the amplitude from 0 to "
       "2 centimetres at 5 hertz: a parabola through the origin. (b) Power against the frequency from 0 to 10 hertz "
       "at an amplitude of 1 centimetre: the same parabola. A dot on each curve marks 1 centimetre, 5 hertz and 0.14 "
       "watts.")


def power(a_m, f_hz):
    return 0.5 * MU_ROPE * V_ROPE * (2 * np.pi * f_hz) ** 2 * a_m ** 2


@figure("m2-07-power-scaling", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def scaling(a, b):
    fa = ph.Frame(a, (0, 2), (0, 0.6), box=(0, 0, 2.6, 1.7))
    fa.axes("A", "P", "cm", "W", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 0.2, 0.4, 0.6])
    xs = np.linspace(0, 2, 200)
    fa.curve((xs, power(xs / 100, F_ROPE)), color="accent")
    fa.point(A_ROPE * 100, P_ROPE)
    a.caption = "at 5.0 Hz"
    fb = ph.Frame(b, (0, 10), (0, 0.6), box=(0, 0, 2.6, 1.7))
    fb.axes("f", "P", "Hz", "W", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.2, 0.4, 0.6])
    fs = np.linspace(0, 10, 200)
    fb.curve((fs, power(A_ROPE, fs)), color="accent")
    fb.point(F_ROPE, P_ROPE)
    b.caption = "at 1.0 cm"


assert abs(power(0.02, 5.0) / power(0.01, 5.0) - 4) < 1e-12
