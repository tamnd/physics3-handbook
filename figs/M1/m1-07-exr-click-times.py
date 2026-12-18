"""M1, Chapter 7, fig:exr-click-times. The data of exr:click-times: seven clicks at 0.000, 0.521, 0.969, 1.354, 1.686,
1.971 and 2.215 s from the first one. The heights of the clicks fall by about 0.86 each time (drawing only)."""

from _m1_07 import Frame, click

from phb.figlib import FULL, figure, style

TIMES = (0.000, 0.521, 0.969, 1.354, 1.686, 1.971, 2.215)
GAPS = [b - a for a, b in zip(TIMES, TIMES[1:])]
RAT = [b / a for a, b in zip(GAPS, GAPS[1:])]
assert all(0.85 < r < 0.87 for r in RAT)

ALT = ("A sound record against time in seconds from minus 0.2 to 2.5. Seven sharp clicks, each weaker than the one "
       "before, stand at the times 0.000, 0.521, 0.969, 1.354, 1.686, 1.971 and 2.215 seconds, which are written "
       "above them.")


@figure("m1-07-exr-click-times", size=(FULL, 1.6), alt=ALT)
def clicks(c):
    f = Frame(c, (-0.2, 2.5), (-1.1, 1.1), (0, 0, 8.6, 2.0))
    f.axes(xlabel=r"t\ (\mathrm{s})", ylabel="", xticks=(0.5, 1.0, 1.5, 2.0), yticks=(), xat=-1.1, yat=-0.2, over=0.3,
           grid=False)
    for k, t in enumerate(TIMES):
        click(c, f(t, 0)[0], f(0, 0)[1], 0.86 ** k * 0.9, width=0.09, color="accent")
        c.label(f(t, 1.0), f"{t:.3f}", pos="above", gap=1.5)
    c.segment(f(-0.2, 0), f(2.5, 0), color="light", width=style.GRID)
