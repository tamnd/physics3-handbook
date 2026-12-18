"""M1, Chapter 7, fig:bounce-heights. A ball dropped from h0 = 1.00 m with e = 0.80, no drag: y(t) as a chain of
parabolas. Bounce heights 0.64, 0.41, 0.26 m ...; times between bounces 0.722, 0.578 s ...; total time T = 4.06 s."""

import math

from _m1_07 import G, Frame, bounce_path

from phb.figlib import FULL, figure, style

H0, E = 1.0, 0.8
T0 = math.sqrt(2 * H0 / G)
T = T0 * (1 + E) / (1 - E)
assert abs(T0 - 0.4515) < 1e-4 and abs(T - 4.064) < 1e-3
ARCS = bounce_path(H0, E, nmax=60, step=0.002)

ALT = ("A graph of the height of a ball in metres against time in seconds, from 0 to 4.5 seconds. The ball falls "
       "from 1.00 metre and bounces again and again. Each arc is a parabola, lower and shorter than the one before. "
       "The first bounce heights, 0.64, 0.41 and 0.26 metres, are written above the arcs. A vertical line at "
       "4.06 seconds marks the time T at which the bounces stop.")


@figure("m1-07-bounce-heights", size=(FULL, 2.2), alt=ALT)
def heights(c):
    f = Frame(c, (0, 4.5), (0, 1.05), (0, 0, 8.0, 3.0))
    f.axes(xlabel=r"t\ (\mathrm{s})", ylabel=r"y\ (\mathrm{m})", xticks=(1, 2, 3, 4), yticks=(0.25, 0.5, 0.75, 1.0),
           xat=0, yat=0, over=0.3, grid=False)
    for arc in ARCS:
        c.curve(f.pts([p[0] for p in arc], [max(0.0, p[1]) for p in arc]), color="accent", width=style.VECTOR)
    t = T0
    for k in range(1, 4):
        h = E ** (2 * k) * H0
        t += E ** k * T0  # the top of arc k
        c.label(f(t, h), rf"{h:.2f}\ \mathrm{{m}}", pos="above", gap=2)
        t += E ** k * T0
    c.segment(f(T, 0), f(T, 0.6), color="ink", width=style.CTRL)
    c.label(f(T, 0.6), r"T = 4.06\ \mathrm{s}", pos="above")
