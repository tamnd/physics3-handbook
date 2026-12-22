"""B1, Chapter 2, fig:jmp-height-compare. Two ways to get the height h of a jump, the rise of the centre of mass
from take-off to the top. (a) From the flight time: h = g t_f^2 / 8, which holds when the centre of mass is at the
same height at take-off and at landing (and with no air). The dashed curve is the true height of a jumper who lands
with the centre of mass 5 cm lower than at take-off (knees bent or legs tucked), against the flight time that this
jumper shows: the formula reads too high. (b) From the take-off speed: h = v_0^2 / (2 g). The marked points are the
example of Section 1: t_f = 0.55 s, h = 0.371 m, v_0 = 2.70 m/s. The asserts check the numbers of the text."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

G = 9.81
DROP = 0.05                                     # the landing is 5 cm lower than the take-off


def h_flight(tf):
    return G * tf ** 2 / 8


def flight_with_drop(v0, drop=DROP):
    """The flight time from take-off to a landing `drop` below the take-off height."""
    return v0 / G + math.sqrt(2 * (v0 ** 2 / (2 * G) + drop) / G)


TF = 0.55
H = h_flight(TF)
V0 = G * TF / 2
assert abs(H - 0.371) < 5e-4 and abs(V0 - 2.70) < 5e-3 and abs(V0 ** 2 / (2 * G) - H) < 1e-12
TF_DROP = flight_with_drop(V0)
ERR = h_flight(TF_DROP) / H - 1
assert abs(TF_DROP - 0.568) < 5e-4 and abs(h_flight(TF_DROP) - 0.3956) < 5e-4 and abs(ERR - 0.066) < 5e-4

ALT = ("Two graphs. On the left, the height in metres, from 0 to 0.6, against the flight time in seconds, from 0.3 "
       "to 0.7. A solid curve rises from about 0.11 to 0.60 metres; a point on it at 0.55 seconds and 0.371 metres "
       "is marked. A dashed curve lies a little below the solid one and is labelled landing 5 centimetres lower. On the "
       "right, the height in metres, from 0 to 0.6, against the take-off speed in metres per second, from 1.5 to "
       "3.5. A solid curve rises from about 0.11 to 0.62 metres; a point on it at 2.70 metres per second and 0.371 "
       "metres is marked.")


@figure("b1-02-height-compare", size=(5.2, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def height_compare(a, b):
    ph.plot_frame(a, 0.3, 0.7, 0, 0.6, x=r"t_\mathrm{f}", xunit="s", y="h", yunit="m", xticks=[0.3, 0.4, 0.5, 0.6, 0.7],
                  yticks=[0, 0.2, 0.4, 0.6])
    ts = np.linspace(0.3, 0.7, 161)
    a.curve([(t, h_flight(t)) for t in ts], color="series1")
    vs = np.linspace(1.4, 3.4, 161)
    a.curve([(flight_with_drop(v), v ** 2 / (2 * G)) for v in vs if 0.3 <= flight_with_drop(v) <= 0.7],
            color="series2", dash="dashed")
    a.text((0.49, h_flight(0.49) - 0.10), "landing 5 cm lower", pos="right", color="series2")
    ph.particle(a, (TF, H))
    a.label((TF - 0.012, H + 0.01), r"0.55\ \mathrm{s}", pos="left")
    ph.plot_frame(b, 1.5, 3.5, 0, 0.6, x=r"v_0", xunit="m/s", y="h", yunit="m", xticks=[1.5, 2.0, 2.5, 3.0, 3.5],
                  yticks=[0, 0.2, 0.4, 0.6])
    b.curve([(v, v ** 2 / (2 * G)) for v in np.linspace(1.5, 3.45, 161)], color="series1")
    ph.particle(b, (V0, H))
    b.label((V0 - 0.06, H + 0.01), r"2.70\ \mathrm{m/s}", pos="left")
