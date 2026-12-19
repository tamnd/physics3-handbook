"""M1, Chapter 13, fig:sink-myth-numbers. Accelerations in a sink and in the weather at the latitude 45 degrees, on a
log scale, in m/s^2: the acceleration v^2/L that turns the flow, and the Coriolis acceleration 2 Omega v sin(lambda).
For the sink v = 0.1 m/s and L = 0.3 m; for the weather v = 10 m/s and L = 1000 km."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_13 import CORF_45, ROSSBY_SINK, ROSSBY_WEATHER, Frame

ALT = ("A bar chart on a log scale from ten to the minus 6 to ten to the minus 1 metres per second squared. For a "
       "sink, the acceleration v squared over L that turns the flow is about 0.03, and the Coriolis acceleration "
       "is about ten to the minus 5, 3200 times smaller: the Rossby number is about 3200. For the weather, v "
       "squared over L is ten to the minus 4, and the Coriolis acceleration is about ten to the minus 3, ten times "
       "larger: the Rossby number is about 0.1.")

CASES = [("sink", 0.1, 0.3), ("weather", 10.0, 1.0e6)]


@figure("m1-13-sink-myth-numbers", size=(FULL, 2.2), alt=ALT)
def sink(c):
    assert abs(ROSSBY_SINK - 3232) < 1 and abs(1 / ROSSBY_WEATHER - 10.3) < 0.05
    f = Frame(c, (-6, -0.5), (0, 5), (0.0, 0.0, 7.2, 2.9))
    f.axes(xlabel="a\\,(\\mathrm{m/s^2})", ylabel="", xticks=[-6, -5, -4, -3, -2, -1], yticks=(),
           xticklabels=[f"10^{{{k}}}" for k in (-6, -5, -4, -3, -2, -1)], xat=0, yat=-6)
    h = 0.32
    rows = []
    for i, (name, v, L) in enumerate(CASES):
        y0 = 4.0 - 2.3 * i
        turn, cor = v * v / L, CORF_45 * v
        rows.append((turn, cor))
        for y, a, col, lab in ((y0 + 0.4, turn, "muted", "v^2/L"),
                               (y0 - 0.4, cor, "accent", "2\\Omega v\\sin\\lambda")):
            x1 = math.log10(a)
            c.path([f(-6, y - h), f(x1, y - h), f(x1, y + h), f(-6, y + h)], color=col, width=style.CTRL,
                   closed=True, fill=tint(col, 0.6))
            c.label(f(x1, y), lab, pos="right", gap=3)
        c.label(f(-6, y0), f"\\text{{{name}}}", pos="left", gap=6)
    (t1, c1), (t2, c2) = rows
    assert abs(t1 / c1 - ROSSBY_SINK) < 1e-6 * ROSSBY_SINK and abs(t2 / c2 - ROSSBY_WEATHER) < 1e-6
    c.label(f(-2.7, 3.6), "\\text{Rossby number} \\approx 3200", pos="right", color="accent")
    c.label(f(-2.7, 2.1), "\\text{Rossby number} \\approx 0.1", pos="right", color="accent")
