"""F1, Chapter 9, fig:pwl-three-laws. Three made-up laws, all equal to 1 at x = 1: a power law x^-1.1, a log-normal
with sigma = 3 and a power law x^-1 with an exponential cut-off at x = 50. On the left over one decade, where all three
look like straight lines of nearly one slope; on the right over four decades, where they part.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame, log_ticks
from _f1_09 import law_cutoff, law_lognormal, law_power

LAWS = [(law_power, "accent", "solid", "power law"), (law_lognormal, "ink", "dashed", "log-normal"),
        (law_cutoff, "muted", "dotted", "cut-off")]


def curve(c, f, law, x1, ymin, color, dash, n=120):
    pts = []
    for i in range(n + 1):
        x = x1 ** (i / n)
        y = law(x)
        if y < ymin:
            break
        pts.append(f(x, y))
    c.path(pts, color=color, width=1.0, dash=dash)


ALT = ("Two graphs side by side, each with y on a log axis against x on a log axis. The left graph runs from 1 to 10 "
       "across and from 0.05 to 1 up. Three lines, solid in the accent, dashed in black and dotted in grey, fall "
       "together from 1 at x = 1 to about 0.08 at x = 10, and each looks straight. The right graph runs from 1 to "
       "10 000 across and from 10 to the minus 8 up. The solid line marked power law stays straight down to about 4 "
       "times 10 to the minus 5. The dashed line marked log-normal bends down below it, to about 10 to the minus 6. "
       "The dotted line marked cut-off drops steeply after x = 100 and leaves the graph before x = 1000.")


@figure("f1-09-three-laws", size=(FULL, 2.6), alt=ALT)
def three_laws(c):
    f = Frame(c, (1, 10), (0.05, 1.2), (0, 0, 1.8, 2.2), logx=True, logy=True)
    f.axes(xlabel=r"$x$", ylabel=r"$y$", xticks=[1, 2, 5, 10], yticks=[0.1, 0.2, 0.5, 1],
           xticklabels=["1", "2", "5", "10"], yticklabels=["0.1", "0.2", "0.5", "1"])
    for law, col, dash, _ in LAWS:
        curve(c, f, law, 10, 0.05, col, dash)
    g = Frame(c, (1, 1e4), (1e-8, 1.2), (2.65, 0, 5.0, 2.2), logx=True, logy=True)
    xt, xl = log_ticks(0, 4)
    g.axes(xlabel=r"$x$", ylabel=r"$y$", xticks=xt, yticks=[1e-8, 1e-6, 1e-4, 1e-2, 1],
           xticklabels=xl, yticklabels=["$10^{-8}$", "$10^{-6}$", "$10^{-4}$", "$10^{-2}$", "1"])
    for law, col, dash, _ in LAWS:
        curve(c, g, law, 1e4, 1e-8, col, dash)
    c.text(g(300, law_power(300)), "power law", pos="above right", gap=4, color="accent")
    c.text(g(1000, law_lognormal(1000)), "log-normal", pos="above right", gap=4)
    c.text(g(150, law_cutoff(150)), "cut-off", pos="left", gap=6, color="mutedtext")
