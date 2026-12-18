"""M1, Chapter 7, fig:opening-bounce-sound. A model record of a ball with e = 0.85 dropped from 0.50 m. (a) The sound
against time from the drop: one click at each bounce, of height proportional to the speed of the impact. (b) The time
tau_n between click n and click n + 1 against n on a log scale: a straight line of slope ln e. The first fall takes
t0 = 0.319 s, the first time between clicks is 2 e t0 = 0.543 s, and the ball comes to rest at t0 (1 + e)/(1 - e) =
3.94 s (eq:total-bounce-time)."""

import math

from _m1_07 import Frame, bounce_times, click

from phb.figlib import FULL, figure, style

E, H0 = 0.85, 0.50
T = bounce_times(H0, E, 40)
T0 = T[0]
TAU = [T[k + 1] - T[k] for k in range(len(T) - 1)]
TEND = T0 * (1 + E) / (1 - E)
assert abs(T0 - 0.3193) < 1e-4 and abs(TAU[0] - 0.5428) < 1e-4 and abs(TEND - 3.938) < 1e-3

ALT = ("(a) A sound record against time from 0 to 4 seconds: sharp clicks that come closer and closer together and "
       "get weaker, from the first click at 0.32 seconds to the end near 3.9 seconds. (b) The time between "
       "neighbouring clicks against the number of the bounce, on a log scale: the points fall on a straight line, "
       "from 0.54 seconds for the first time to below 0.05 seconds.")


@figure("m1-07-opening-bounce-sound", size=(FULL, 2.6), alt=ALT)
def opening(c):
    f = Frame(c, (0, 4.2), (-1.1, 1.1), (0, 0, 5.6, 2.6))
    f.axes(xlabel=r"t\ (\mathrm{s})", ylabel="", xticks=(1, 2, 3, 4), yticks=(), xat=0, yat=0, over=0.3)
    for k, t in enumerate(T):
        if t > 4.15:
            break
        amp = E ** k
        click(c, f(t, 0)[0], f(0, 0)[1], amp * 1.15, width=0.07, color="accent")
    c.label(f(T[0], 1.0), r"t_0", pos="above", size="footnotesize", gap=1)
    c.brace(f(T[1], 1.08), f(T[0], 1.08), label=r"\tau_1", amplitude=3)
    c.label(f(TEND, 0), r"T", pos="above", gap=6)
    c.tick(f(TEND, 0), (0, 1), length=4, color="accent")
    c.text((0, 3.25), "(a)", pos="right")
    c.text((0.5, 3.25), "sound", pos="right", size="footnotesize", color="mutedtext")
    # (b) the times between the clicks on a log scale
    g = Frame(c, (0, 16), (math.log10(0.03), math.log10(1.0)), (7.0, 0, 10.6, 2.6))
    ys = (0.05, 0.1, 0.2, 0.5, 1.0)
    g.axes(xlabel=r"n", ylabel=r"\tau_n\ (\mathrm{s})", xticks=(5, 10, 15), yticks=[math.log10(y) for y in ys],
           yticklabels=["0.05", "0.1", "0.2", "0.5", "1"], xat=math.log10(0.03), yat=0, over=0.3)
    c.curve([g(1, math.log10(TAU[0])), g(15.5, math.log10(TAU[0] * E ** 14.5))], color="accent", width=style.VECTOR)
    for n in range(1, 16):
        c.point(g(n, math.log10(TAU[n - 1])), r=1.8)
    c.label(g(8.5, math.log10(0.5)), r"\tau_{n+1} = 0.85\,\tau_n", pos="center")
    c.text((6.5, 3.25), "(b)", pos="right")
