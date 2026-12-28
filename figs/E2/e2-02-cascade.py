"""E2, Chapter 2, fig:sig-cascade. A high-pass with its corner at 100 Hz and a low-pass with its corner at 10 kHz,
joined in a chain with no loading, on a log axis from 1 Hz to 1 MHz.

(a) The straight-line sketch of each stage alone. (b) The chain: the sketches add, rising at 20 dB per decade to
100 Hz, flat to 10 kHz, and falling at 20 dB per decade above; the true curve (solid) is 3 dB down at each corner
(3.01 + 0.0004 dB) and -0.086 dB at 1 kHz, where each stage has the gain 0.995.
"""

from _e2_02 import db, hp, log_ticks, lp

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

F_HP, F_LP = 100.0, 10.0e3                   # Hz


def chain(f: float) -> complex:
    return hp(f / F_HP) * lp(f / F_LP)


assert abs(abs(chain(1000.0)) - 0.990) < 0.0005 and abs(db(chain(1000.0)) + 0.086) < 0.0005
assert abs(db(chain(F_HP)) + 3.01) < 0.005

NAMES = {0: r"1\ \mathrm{Hz}", 2: r"100\ \mathrm{Hz}", 4: r"10\ \mathrm{kHz}", 6: r"1\ \mathrm{MHz}"}

ALT = ("Two graphs of gain in decibels, from minus 40 to plus 5, against the frequency on a logarithmic axis from 1 "
       "hertz to 1 megahertz. In the first, two dashed straight-line sketches: the high-pass rises at 20 decibels "
       "per decade to 0 decibels at 100 hertz and stays flat above; the low-pass is flat up to 10 kilohertz and "
       "falls at 20 decibels per decade above. In the second, their sum: a dashed sketch that rises to 100 hertz, is "
       "flat at 0 decibels to 10 kilohertz, and falls above, with the solid true curve 3 decibels below it at each "
       "corner.")


def frame(c):
    f = ph.Frame(c, (0, 6), (-40, 5), box=(0, 0, 2.1, 1.4))
    f.axes("", r"G_\mathrm{dB}", "", "", xticks=[], yticks=[-40, -20, 0], yticklabels=["-40", "-20", "0"], xat=-40)
    log_ticks(c, f, 0, 6, -40, NAMES)
    for lg in range(0, 7):
        c.path([f(lg, -40), f(lg, 5)], color="light", width=style.GRID)
    return f


@figure("e2-02-cascade", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def cascade(a, b):
    f = frame(a)
    f.curve(([0, 2, 6], [-40, 0, 0]), color="accent", dash="dashed", width=style.VECTOR)
    f.curve(([0, 4, 6], [0, 0, -40]), color="ink", dash="dashed", width=style.VECTOR)
    a.text(f(1.0, -30), "high-pass", pos="right", size="footnotesize", color="accent")
    a.text(f(5.0, -30), "low-pass", pos="left", size="footnotesize")
    a.caption = "each stage"
    g = frame(b)
    g.curve(([0, 2, 4, 6], [-40, 0, 0, -40]), color="ink", dash="dashed", width=style.VECTOR)
    g.curve(lambda lg: max(-40.0, db(chain(10 ** lg))), 0, 6, n=400)
    b.label(g(3, 0), r"0\ \mathrm{dB}", pos="above", size="footnotesize")
    b.caption = "the chain"
