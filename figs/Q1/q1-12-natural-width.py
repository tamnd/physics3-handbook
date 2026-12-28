"""Q1, Chapter 12, fig:wpk-natural-width. The natural width of the sodium D2 line, eq:wpk-linewidth, with
tau = 1/A = 16.23 ns for A = 6.16e7 per s. (a) The amplitude cos(2 pi t/P) exp(-t/(2 tau)) of the light of one
atom, with the period P = 1.965 ns, a million times the true period 1/(5.090e14 Hz); the envelope +-exp(-t/(2 tau))
is dashed. (b) The power spectrum 1/(1 + (2 (f - f0)/Delta f)^2) with Delta f = 1/(2 pi tau) = 9.80 MHz, and a
double arrow across it at half height. The program checks Delta f and the half height at f - f0 = Delta f/2.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs. Graph a: the amplitude of a light wave against the time in nanoseconds, from 0 to 60, an "
       "oscillation that starts at full size at time 0 and dies away between two dashed curves that close in smoothly "
       "towards zero. Graph b: the power against the frequency minus f0 in megahertz, from minus 40 to 40, one peak "
       "at 0 with long wings. A double arrow across the peak at half its height is labelled 9.8 MHz.")

TAU = 1 / 6.16e7 * 1e9
DF = 1e3 / (2 * math.pi * TAU)
PER = 1e9 / 5.090e14 * 1e6


def amp(t):
    return math.cos(2 * math.pi * t / PER) * math.exp(-t / (2 * TAU))


def power(df):
    return 1 / (1 + (2 * df / DF) ** 2)


assert round(TAU, 2) == 16.23 and round(DF, 2) == 9.80 and abs(power(DF / 2) - 0.5) < 1e-12
assert round(PER, 3) == 1.965

BOX = (0, 0, 2.2, 1.8)


@figure("q1-12-natural-width", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def natural_width(a, b):
    g = ph.Frame(a, (0, 60), (-1.1, 1.1), box=BOX)
    g.axes("t", "", "ns", "", xticks=(0, 20, 40, 60), yticks=(-1, 0, 1), grid=False, xat=-1.1)
    a.path([g(0, 0), g(60, 0)], color="muted", width=style.CONSTR)
    g.curve(amp, 0, 60, color="accent", width=style.CTRL, n=4000)
    for s in (1, -1):
        g.curve(lambda t, s=s: s * math.exp(-t / (2 * TAU)), 0, 60, color="ink", width=style.VECTOR,
                dash="dashed", n=200)
    a.caption = "the light of one atom"
    h = ph.Frame(b, (-40, 40), (0, 1.1), box=BOX)
    h.axes(r"f - f_0", "P", "MHz", "", xticks=(-40, -20, 0, 20, 40), yticks=(0, 0.5, 1), grid=False, yat=-40)
    h.curve(power, -40, 40, color="accent", width=style.CURVE, n=600)
    b.path([h(-DF / 2, 0.5), h(DF / 2, 0.5)], color="ink", width=style.VECTOR, arrow="<->")
    b.label(h(DF / 2, 0.5), r"9.8\ \mathrm{MHz}", pos="right", size="footnotesize", gap=6)
    b.caption = "its spectrum"
