"""Q1, Chapter 12, fig:wpk-lab-bursts. Simulated tone bursts of 1000 Hz, from a model, not from a real kit.
(a) Bursts of T = 10, 50 and 200 ms centred at t = 0, stacked at the heights 4, 2 and 0, with the oscillation drawn
ten times slower (100 Hz) than it is. (b) Their power spectra (sin u/u)^2, u = pi (f - 1000 Hz) T,
eq:wpk-burst-spectrum, scaled to 1 at the peak, against f from 900 to 1100 Hz, and a dashed line at half the peak
power, 3 dB below it. The program checks the zeros of the 10 ms burst at 900 and 1100 Hz and the half widths
0.886/T.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs. Graph a: three short bursts of a sine wave against the time in milliseconds, from minus 110 to "
       "110, stacked one above the other and labelled 10 ms, 50 ms and 200 ms. The 200 ms burst nearly fills the "
       "axis. Graph b: the power, scaled to 1 at the peak, against the frequency in hertz, from 900 to 1100. Three "
       "peaks at 1000 hertz: a wide one labelled 10 ms with zeros at 900 and 1100, a narrower one labelled 50 ms, and "
       "a very narrow one labelled 200 ms. A dashed horizontal line at one half crosses all three.")

TS = (10, 50, 200)
LIFT = {10: 4.0, 50: 2.0, 200: 0.0}


def burst(t, T):
    return math.sin(2 * math.pi * 0.1 * t) if abs(t) <= T / 2 else 0.0


def spec(f, T):
    u = math.pi * (f - 1000) * T * 1e-3
    return 1.0 if u == 0 else (math.sin(u) / u) ** 2


assert spec(900, 10) < 1e-30 and spec(1100, 10) < 1e-30
for T in TS:
    assert abs(spec(1000 + 0.443 / (T * 1e-3), T) - 0.5) < 2e-3


@figure("q1-12-lab-bursts", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def lab_bursts(a, b):
    g = ph.Frame(a, (-110, 110), (-1, 5), box=(0, 0, 2.2, 2.0))
    g.axes("t", "", "ms", "", xticks=(-100, -50, 0, 50, 100), yticks=[], grid=False, xat=-1)
    for T in TS:
        y0 = LIFT[T]
        g.curve(lambda t, T=T, y0=y0: y0 + 0.8 * burst(t, T), -110, 110, color="accent", width=style.CTRL, n=2201)
        x, y, pos = (60, 0.85, "above") if T == 200 else (T / 2, y0 + 0.4, "above right")
        a.label(g(x, y), rf"{T}\ \mathrm{{ms}}", pos=pos, size="footnotesize", gap=2)
    a.caption = "the bursts"
    h = ph.Frame(b, (900, 1100), (0, 1.1), box=(0, 0, 2.2, 2.0))
    h.axes("f", "P/P_0", "Hz", "", xticks=(900, 950, 1000, 1050, 1100), yticks=(0, 0.5, 1), grid=False)
    cols = {10: ("ink", "solid"), 50: ("ink", "dashed"), 200: ("accent", "solid")}
    for T in TS:
        col, dash = cols[T]
        h.curve(lambda f, T=T: spec(f, T), 900, 1100, color=col, width=style.VECTOR, dash=dash, n=4001)
    h.curve(lambda f: 0.5, 900, 1100, color="muted", width=style.CONSTR, dash="dashed", n=2)
    b.path([h(1035, spec(1035, 10)), h(1060, 0.75)], color="ink", width=style.CONSTR)
    b.label(h(1060, 0.75), r"10\ \mathrm{ms}", pos="right", size="footnotesize", gap=2)
    b.path([h(1012, spec(1012, 50)), h(1019, 0.13)], color="ink", width=style.CONSTR)
    b.label(h(1019, 0.13), r"50\ \mathrm{ms}", pos="right", size="footnotesize", gap=2)
    b.path([h(999, spec(999, 200)), h(965, 1.0)], color="ink", width=style.CONSTR)
    b.label(h(965, 1.0), r"200\ \mathrm{ms}", pos="left", size="footnotesize", gap=2)
    b.caption = "their spectra"
