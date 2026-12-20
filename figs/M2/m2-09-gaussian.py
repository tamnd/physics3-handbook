"""M2, Chapter 9, fig:fou-gaussian. Gaussian pulses x(t) = exp(-pi t^2/t_0^2) with t_0 = 2 ms and 6 ms (a), and
their transforms X(f) = t_0 exp(-pi f^2 t_0^2) (b): the longer pulse has the narrower transform."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) Two bell-shaped pulses of height 1 centred on t = 0: a narrow one with t_0 = 2 milliseconds and a wide "
       "one with t_0 = 6 milliseconds. (b) Their Fourier transforms, also bell shaped and centred on f = 0. The "
       "narrow pulse gives a low, wide bell of height 2 milliseconds that reaches past 500 hertz; the wide pulse "
       "gives a tall, narrow bell of height 6 milliseconds.")

T0S = (2.0, 6.0)          # ms


@figure("m2-09-gaussian", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def gaussian(a, b):
    fa = ph.Frame(a, (-10, 10), (0, 1.15), box=(0, 0, 4.4, 2.6))
    fa.axes("t", "x", "ms", "", xticks=[-10, -5, 0, 5, 10], yticks=[0, 0.5, 1], grid=False, yat=-10)
    fb = ph.Frame(b, (-600, 600), (0, 6.9), box=(0, 0, 4.4, 2.6))
    fb.axes("f", "X", "Hz", "ms", xticks=[-500, 0, 500], yticks=[0, 2, 4, 6], grid=False, yat=-600)
    for t0, col, pos in zip(T0S, ("accent", "ink"), ("right", "right")):
        fa.curve(lambda t: np.exp(-np.pi * t ** 2 / t0 ** 2), -10, 10, color=col, n=400)
        fb.curve(lambda f: t0 * np.exp(-np.pi * (f * t0 / 1000) ** 2), -600, 600, color=col, n=400)
        # the transform by a sum agrees with the formula at 100 Hz
        t = np.linspace(-60, 60, 120001) / 1000
        num = np.sum(np.exp(-np.pi * t ** 2 / (t0 / 1000) ** 2) * np.cos(2 * np.pi * 100 * t)) * (t[1] - t[0])
        assert abs(num * 1000 - t0 * np.exp(-np.pi * (0.1 * t0) ** 2)) < 1e-6
    a.label(fa(0.75, np.exp(-np.pi * 0.75 ** 2 / 4)), "t_0 = 2\\ \\mathrm{ms}", pos="left", color="accent", gap=4)
    a.label(fa(4.2, np.exp(-np.pi * 4.2 ** 2 / 36)), "t_0 = 6\\ \\mathrm{ms}", pos="right", color="ink", gap=4)
    b.label(fb(380, 2 * np.exp(-np.pi * 0.76 ** 2)), "t_0 = 2\\ \\mathrm{ms}", pos="above right", color="accent")
    b.label(fb(60, 6 * np.exp(-np.pi * 0.36 ** 2)), "t_0 = 6\\ \\mathrm{ms}", pos="right", color="ink", gap=4)
    a.caption = "two pulses"
    b.caption = "their transforms"
