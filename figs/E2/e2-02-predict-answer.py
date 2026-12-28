"""E2, Chapter 2, fig:sig-predict-answer. The square wave of 1 kHz, 0 V to 1 V, through the RC low-pass with its
corner at 1 kHz, in the steady state.

(a) The amplitudes of the changing part, in (open bars) and out (filled bars), at n = 1, 3, 5, 7 kHz: in 0.637/n V,
gain 1/sqrt(1 + n^2), out 0.450, 0.067, 0.025, 0.013 V. (b) In time: tau = RC = 1/(2 pi f_c) = 0.159 ms, half a
period is pi tau, beta = e^-pi = 0.0432, and the output swings between 1/(1 + beta) = 0.959 V and
beta/(1 + beta) = 0.041 V, by Eq. eq:cur-rc-square of E1.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TAU = 1 / (2 * math.pi)                      # ms, for f_c = 1 kHz
BETA = math.exp(-0.5 / TAU)
V_MAX, V_MIN = 1 / (1 + BETA), BETA / (1 + BETA)
IN = {n: 2 / (math.pi * n) for n in (1, 3, 5, 7)}
OUT = {n: IN[n] / math.sqrt(1 + n * n) for n in IN}
assert abs(BETA - 0.0432) < 0.0001 and abs(V_MAX - 0.959) < 0.0005 and abs(V_MIN - 0.041) < 0.0005
assert [round(OUT[n], 3) for n in (1, 3, 5, 7)] == [0.450, 0.067, 0.025, 0.013]

ALT = ("Two panels. The first is a bar graph of amplitude in volts against frequency, with pairs of bars at 1, 3, 5 "
       "and 7 kilohertz. The open bars, the input, are 0.637, 0.212, 0.127 and 0.091 volts. The filled bars, the "
       "output, are 0.450, 0.067, 0.025 and 0.013 volts: each harmonic is cut more than the last. The second is a "
       "graph of voltage against time over three milliseconds. The input, a thin grey square wave, jumps between 0 "
       "and 1 volt every half millisecond. The output, solid, rises and falls along exponential curves between "
       "0.041 and 0.959 volts: a square wave with rounded corners.")


def out(t: float) -> float:
    """The output (V) at t (ms) in the steady state."""
    s = t % 1.0
    if s < 0.5:
        return 1 - (1 - V_MIN) * math.exp(-s / TAU)
    return V_MAX * math.exp(-(s - 0.5) / TAU)


assert abs(out(0.49999) - V_MAX) < 1e-4 and abs(out(0.99999) - V_MIN) < 1e-4


@figure("e2-02-predict-answer", size=(FULL, 2.0), panels=2, share=False, ratios=(1.0, 1.3), alt=ALT)
def predict_answer(a, b):
    f = ph.Frame(a, (0, 8), (0, 0.7), box=(0, 0, 1.9, 1.4))
    f.axes("f", "A", "kHz", "V", xticks=[1, 3, 5, 7], yticks=[0, 0.2, 0.4, 0.6], yticklabels=["0", "0.2", "0.4", "0.6"])
    w = 0.32
    for n in IN:
        x0 = n - w
        a.path([f(x0, 0), f(x0, IN[n]), f(x0 + w, IN[n]), f(x0 + w, 0)], color="ink", width=style.VECTOR)
        a.path([f(n, 0), f(n, OUT[n]), f(n + w, OUT[n]), f(n + w, 0)], color="accent", width=style.VECTOR,
               closed=True, fill="accent")
    a.text(f(1.5, IN[1]), "in", pos="right", size="footnotesize")
    a.text(f(1.5, OUT[1]), "out", pos="right", size="footnotesize", color="accent")
    a.caption = "the spectrum"
    g = ph.Frame(b, (0, 3), (0, 1.2), box=(0, 0, 2.6, 1.4))
    g.axes("t", "v", "ms", "V", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], yticklabels=["0", "0.5", "1"])
    xs, ys = [0.0], [1.0]
    for k in range(3):
        xs += [k + 0.5, k + 0.5, k + 1.0, k + 1.0]
        ys += [1.0, 0.0, 0.0, 1.0]
    g.curve((xs[:-1], ys[:-1]), color="muted", width=style.CTRL)
    g.curve(out, 0, 3, n=900)
    g.point(2.5, V_MAX, r=1.5)
    g.point(2.0, V_MIN, r=1.5)
    b.label(g(2.5, V_MAX), r"0.959\ \mathrm{V}", pos="right", size="footnotesize")
    b.label(g(2.0, V_MIN), r"0.041\ \mathrm{V}", pos="above right", size="footnotesize")
    b.caption = "in time"
