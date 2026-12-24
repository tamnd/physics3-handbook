"""B1, Chapter 9, fig:mus-pluck, Section 4 (timbre). A string of length L plucked (a) at the middle, beta = 1/2, and
(b) at beta = 9/10, a tenth of the way from the bridge at the right end, drawn at the moment of release as two
straight pieces, with the sideways shift enlarged. Below each, the levels 20 log10 |b_n / b_1| of its first twelve
harmonics from eq:mus-pluck (_b1_09.pluck), as bars up from -50 dB; a missing harmonic has no bar. sin(n pi beta)
is the same for beta and 1 - beta, so the pluck at 9/10 has the spectrum of a pluck at 1/10. The numbers of the text:
the middle gives -19.1 dB at n = 3 and -28.0 dB at n = 5; the pluck at a tenth gives -6.5 dB at n = 2 and -10.7 dB at
n = 3, and only n = 10 is missing."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_09 import pluck

ALT = ("Two panels. Each shows a string between a nut on the left and a bridge on the right, pulled aside to a "
       "point and drawn as two straight pieces, and under it a bar chart of the levels of the harmonics 1 to 12 in "
       "decibels, from minus 50 to 0. Panel a: the string is pulled at the middle into a symmetric triangle; the "
       "bars stand only at the odd harmonics and fall fast, to about minus 42 dB at harmonic 11. Panel b: the "
       "string is pulled near the bridge; every harmonic but the tenth has a bar, and the bars fall slowly, with "
       "harmonic 2 at about minus 6 dB.")

FLOOR = -50.0


def levels(beta):
    b1 = pluck(1, beta)
    out = []
    for n in range(1, 13):
        r = abs(pluck(n, beta)) / b1
        out.append(20 * math.log10(r) if r > 1e-9 else None)
    return out


MID, TENTH = levels(0.5), levels(0.9)
assert [round(MID[k], 1) for k in (2, 4)] == [-19.1, -28.0] and MID[1] is None and MID[11] is None
assert [round(TENTH[k], 1) for k in (1, 2)] == [-6.5, -10.7] and TENTH[9] is None
assert all(v is not None for k, v in enumerate(TENTH) if k != 9)
assert all(v >= FLOOR for v in MID + TENTH if v is not None)

HS, Y0 = 16.0, 28.0           # the shift drawn at the pluck point, and the height of the string, in units of the plot


def panel(c, beta, lv, cap):
    f = ph.Frame(c, (0, 12.9), (FLOOR, 4), box=(0, 0, 12.9, 54))
    f.axes("n", r"\text{level}", "", "dB", xticks=range(1, 13),
           xticklabels=["1", "", "3", "", "5", "", "7", "", "9", "", "11", ""], yticks=[-50, -25, 0], grid=True,
           over=0.6)
    for n, v in enumerate(lv, start=1):
        if v is not None:
            c.region([f(n - 0.32, FLOOR), f(n + 0.32, FLOOR), f(n + 0.32, v), f(n - 0.32, v)], color="accent", k=0.3)
    x0, x1 = 0.6, 12.6
    ys = 54 + Y0
    c.segment((x0, ys), (x1, ys), color="light", width=0.5, dash="dashed")
    c.polyline([(x0, ys), (x0 + beta * (x1 - x0), ys + HS), (x1, ys)], color="accent", width=1.2)
    for x, name, pos in ((x0, "nut", "below"), (x1, "bridge", "below")):
        c.segment((x, ys - 5), (x, ys + 5), color="ink", width=2.0)
        c.text((x, ys - 5), name, pos=pos)
    c.caption = cap


@figure("b1-09-pluck", size=(5.3, 2.85), panels=2, share=False, aspect="auto", alt=ALT)
def pluck_fig(a, b):
    panel(a, 0.5, MID, "a pluck at the middle")
    panel(b, 0.9, TENTH, "a pluck near the bridge")
