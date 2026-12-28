"""A1, Chapter 13, fig:exo-sun-wobble. The radial velocity of the Sun seen edge on over 24 years, from Jupiter
alone (top) and from the Earth alone (bottom, also drawn 10 times larger), against the precision of HARPS and the
aim of ESPRESSO.

K by eq:exo-k (semi_amplitude of _a1_13.py) with the masses and periods of the text: Jupiter 1.898e27 kg and 11.86
years, the Earth 5.972e24 kg and 1 year (365.25 days). Both start at 0 on the way out.

Numbers checked below: K of Jupiter from 12.4 to 12.6 m/s (the text: 12.5); K of the Earth from 0.088 to 0.090
m/s (the text: 0.089).
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

K_J = s.semi_amplitude(s.M_JUP, 11.86 * s.YEAR)
K_E = s.semi_amplitude(s.M_EARTH, s.YEAR)
assert 12.4 < K_J < 12.6 and 0.088 < K_E < 0.090, (K_J, K_E)

ALT = ("Two graphs of the radial velocity of the Sun over 24 years. Top: from Jupiter, a slow sine between "
       "plus and minus 12.5 metres per second with a period of 11.9 years; dashed lines at plus and minus 1 metre "
       "per second hug the zero line. Bottom, on a scale from minus 1.5 to 1.3 metres per second: from the Earth, a "
       "fast ripple of plus and minus 0.09 metres per second, once a year, inside dashed lines at plus "
       "and minus 0.1; the same ripple drawn 10 times larger reaches nearly to the dashed lines at plus and minus "
       "1.")


def dashes(c, f, levels, x1=24.0):
    for v in levels:
        c.path([f(0, v), f(x1, v)], color="muted", width=style.CONSTR, dash="dashed")


@figure("a1-13-sun-wobble", size=(FULL, 3.3), aspect="auto", alt=ALT)
def sun_wobble(c):
    top = ph.Frame(c, (0.0, 24.0), (-15.0, 15.0), box=(0, 3.15, 10.0, 5.65))
    top.axes("", r"v_\mathrm{r}", "", r"m/s", xticks=[0, 4, 8, 12, 16, 20, 24], yticks=[-10, 0, 10], grid=False,
             xticklabels=[""] * 7)
    dashes(c, top, (-1, 1))
    c.path([top(0, 0), top(24, 0)], color="light", width=style.GRID)
    top.curve(lambda t: K_J * math.sin(2 * math.pi * t / 11.86), 0, 24, color="accent", n=400)
    c.text(top(24, 13.5), "Jupiter", pos="left", size="footnotesize")
    c.text(top(8.9, 1.6), r"$\pm 1$ m/s", pos="above", size="footnotesize")
    bot = ph.Frame(c, (0.0, 24.0), (-1.55, 1.3), box=(0, 0, 10.0, 2.75))
    bot.axes("t", r"v_\mathrm{r}", r"yr", r"m/s", xticks=[0, 4, 8, 12, 16, 20, 24], yticks=[-1, 0, 1],
             grid=False)
    dashes(c, bot, (-1, -0.1, 0.1, 1))
    bot.curve(lambda t: 10 * K_E * math.sin(2 * math.pi * t), 0, 24, color="accent", width=style.CTRL, n=2400)
    bot.curve(lambda t: K_E * math.sin(2 * math.pi * t), 0, 24, color="ink", width=style.CURVE, n=2400)
    c.text(bot(24, 1.12), r"Earth $\times\,10$", pos="left", size="footnotesize")
    c.path([bot(21.75, -1.2), bot(21.75, -0.13)], color="ink", width=style.CONSTR)
    c.text(bot(21.75, -1.3), r"Earth, inside $\pm 0.1$ m/s", pos="left", size="footnotesize")
