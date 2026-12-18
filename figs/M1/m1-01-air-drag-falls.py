"""M1, Chapter 1, fig:air-drag-falls. The speed of a fall from rest with a force of the air that grows as v^2.

With the drag k v^2 the speed is v = v_t tanh(g t / v_t), with the terminal speed v_t. The values are round model
values: a steel ball 2 cm across, v_t = 60 m/s; a heavy flower pot, v_t = 33 m/s; a sheet of paper, v_t = 1 m/s. For the
pot, a fall of 30 m takes 2.59 s instead of 2.47 s (5 percent longer) and ends at 21.3 m/s instead of 24.3 m/s (12
percent lower), as the text says.
"""

import math

from _m1_01 import G_MODEL, Frame

from phb.figlib import WIDE, figure, style

T1 = 2.5
CASES = [(60.0, "\\text{steel ball}", "series1"), (33.0, "\\text{flower pot}", "series2"),
         (1.0, "\\text{paper}", "series3")]


def speed(vt, t):
    return vt * math.tanh(G_MODEL * t / vt)


_t = math.acosh(math.exp(30 * G_MODEL / 33 ** 2)) * 33 / G_MODEL
assert abs(_t - 2.59) < 0.01 and abs(speed(33, _t) - 21.3) < 0.05

ALT = ("A graph of speed against time from 0 to 2.5 seconds. A straight line from the origin to 24.5 metres per "
       "second is free fall. The steel ball curve stays close to it. The flower pot curve bends below it and reaches "
       "about 21 metres per second. The paper curve rises at once to 1 metre per second and stays flat.")


@figure("m1-01-air-drag-falls", size=(WIDE, 2.5), alt=ALT)
def drag(c):
    f = Frame(c, (0, 2.7), (0, 27), (0, 0, 8.0, 4.4))
    f.axes(ylabel="v\\,(\\mathrm{m/s})", xticks=[0.5, 1.0, 1.5, 2.0, 2.5], yticks=[5, 10, 15, 20, 25],
           xticklabels=["0.5", "1", "1.5", "2", "2.5"])
    c.curve([f(0, 0), f(T1, G_MODEL * T1)], color="ink", width=style.CTRL)
    c.label(f(T1, G_MODEL * T1 + 1.0), "\\text{free fall}", pos="right", size="footnotesize", math=True)
    for vt, name, col in CASES:
        c.curve(f.fn(lambda t: speed(vt, t), 0, T1, 300), color=col)
        y = speed(vt, T1)
        dy = {60.0: -0.4, 33.0: -0.9}.get(vt, 0.0)
        c.label(f(T1, y + dy), name, pos="right", size="footnotesize", color=col, math=True)
