"""E2, Chapter 2, fig:sig-square-filters. Square waves through RC filters, in the steady state.

(a) A square wave of 1 kHz, 0 V to 1 V, through a low-pass with f_c = 0.3, 1 and 10 kHz. With a = exp(-pi f_c / f),
Eq. eq:sig-square-levels, the output swings from a/(1 + a) to 1/(1 + a): 0.280 to 0.720, 0.041 to 0.959, and 0 to 1
with the rise time 0.35/f_c = 35 us. (b) A square wave of 100 Hz, -1 V to 1 V, through a high-pass with f_L = 8 Hz:
each flat top starts at 2/(1 + b) and sags to 2b/(1 + b), b = exp(-pi f_L / f), a drop of 2 tanh(pi f_L/(2f)) = 0.250
of the amplitude, Eq. eq:sig-tilt.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

CORNERS = (0.3, 1.0, 10.0)                   # kHz, for a wave of 1 kHz
STYLES = (("ink", "dashed"), ("accent", "solid"), ("ink", "solid"))


def low(t: float, fc: float) -> float:
    """The output (V) of the low-pass with the corner fc (kHz) at t (ms), in the steady state."""
    tau = 1 / (2 * math.pi * fc)
    a = math.exp(-0.5 / tau)
    vmin, vmax = a / (1 + a), 1 / (1 + a)
    s = t % 1.0
    if s < 0.5:
        return 1 - (1 - vmin) * math.exp(-s / tau)
    return vmax * math.exp(-(s - 0.5) / tau)


FL, F = 8.0, 100.0                           # Hz
B = math.exp(-math.pi * FL / F)
TOP = 2 / (1 + B)                            # V, the start of a top


def high(t: float) -> float:
    """The output (V) of the high-pass at t (ms) in the steady state; the input is +1 V for 0 < t < 5 ms."""
    tau = 1e3 / (2 * math.pi * FL)           # ms
    s = t % 10.0
    if s < 5.0:
        return TOP * math.exp(-s / tau)
    return -TOP * math.exp(-(s - 5.0) / tau)


assert [round(low(0.49999, fc), 3) for fc in CORNERS] == [0.720, 0.959, 1.0]
assert [round(low(0.99999, fc), 3) for fc in CORNERS[:2]] == [0.280, 0.041]
assert abs(TOP - high(4.99999) - 0.250) < 0.001 and abs(TOP - high(9.99999) - 2.0) < 1e-6

ALT = ("Two graphs of voltage against time. The first, over 3 milliseconds, has a thin grey square wave of 1 "
       "kilohertz between 0 and 1 volt and three outputs of low-pass filters. With the corner at 10 kilohertz the "
       "solid output is nearly square, with slightly rounded edges. With the corner at 1 kilohertz the coloured "
       "output swings from 0.04 to 0.96 volt along curved edges. With the corner at 0.3 kilohertz the dashed output "
       "is a small wave of curves between 0.28 and 0.72 volt. The second, over 30 milliseconds, has a thin grey "
       "square wave of 100 hertz between minus 1 and plus 1 volt and the output of a high-pass with its corner at 8 "
       "hertz: each edge jumps by the full 2 volts, and each flat part slopes back toward zero, losing a quarter of "
       "the amplitude before the next edge.")


@figure("e2-02-square-filters", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def square_filters(a, b):
    f = ph.Frame(a, (0, 3), (0, 1.2), box=(0, 0, 2.1, 1.4))
    f.axes("t", "v", "ms", "V", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], yticklabels=["0", "0.5", "1"])
    xs, ys = [0.0], [1.0]
    for k in range(3):
        xs += [k + 0.5, k + 0.5, k + 1.0, k + 1.0]
        ys += [1.0, 0.0, 0.0, 1.0]
    f.curve((xs[:-1], ys[:-1]), color="muted", width=style.CTRL)
    for fc, (col, dash) in zip(CORNERS, STYLES):
        f.curve(lambda t, fc=fc: low(t, fc), 0, 3, n=1200, color=col, dash=dash,
                width=style.CURVE if col == "accent" else style.VECTOR * 1.25)
    a.caption = "low-pass"
    g = ph.Frame(b, (0, 30), (-1.6, 1.6), box=(0, 0, 2.1, 1.4))
    g.axes("t", "v", "ms", "V", xticks=[0, 10, 20, 30], yticks=[-1, 0, 1], yticklabels=["-1", "0", "1"], xat=-1.6)
    b.path([g(0, 0), g(30, 0)], color="light", width=style.GRID)
    xs, ys = [0.0], [1.0]
    for k in range(3):
        xs += [10 * k + 5, 10 * k + 5, 10 * k + 10, 10 * k + 10]
        ys += [1.0, -1.0, -1.0, 1.0]
    g.curve((xs[:-1], ys[:-1]), color="muted", width=style.CTRL)
    g.curve(high, 0, 29.999, n=1500, color="accent")
    for k in range(3):
        b.path([g(10 * k + 5, TOP * B), g(10 * k + 5, -TOP)], color="accent", width=style.CURVE)
        if k < 2:
            b.path([g(10 * k + 10, -TOP * B), g(10 * k + 10, TOP)], color="accent", width=style.CURVE)
    b.text(g(25.3, TOP * B), "a quarter lost", pos="above right", size="footnotesize", color="accent")
    b.caption = "high-pass"
