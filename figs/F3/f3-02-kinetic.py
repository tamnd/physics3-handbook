"""F3, Chapter 2, fig:ser-kinetic. Einstein's kinetic energy, Newton's, and the series to the first correction.

With beta = v/c, K/(m c^2) is 1/sqrt(1 - beta^2) - 1 (@eq:ser-kinetic-exact, solid), beta^2/2 (Newton, dashed) and
beta^2/2 (1 + 3 beta^2/4) (@eq:ser-kinetic-series, dotted), for beta from 0 to 0.9. At beta = 0.3 the three differ by
less than 0.004 (asserted), too little to see. At beta = 0.5 (accent) Einstein gives 0.1547, Newton 0.1250, which is 19
percent low, and the series 0.1484 (asserted).
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph


def einstein(b):
    return 1 / np.sqrt(1 - b * b) - 1


def newton(b):
    return b * b / 2


def series(b):
    return b * b / 2 * (1 + 3 * b * b / 4)


assert round(einstein(0.5), 4) == 0.1547 and round(newton(0.5), 4) == 0.125 and round(series(0.5), 4) == 0.1484
assert round(100 * (1 - newton(0.5) / einstein(0.5))) == 19
assert einstein(0.3) - newton(0.3) < 0.004 and einstein(0.3) - series(0.3) < 0.001

ALT = ("A graph of the kinetic energy in units of m c squared against v over c from 0 to 0.9. Three curves start "
       "together at 0 and stay together up to about 0.3. Einstein's energy, solid, then bends up steeply and reaches "
       "1.29 at 0.9. Newton's one half m v squared, dashed, is a parabola that stays lowest and reaches 0.41. The "
       "series with the first correction, dotted, lies between them and reaches 0.65. At v over c = 0.5 two dots "
       "mark Einstein's 0.155 and Newton's 0.125: Newton is 19 percent low.")


@figure("f3-02-kinetic", size=(4.5, 2.6), alt=ALT)
def kinetic(c):
    f = ph.Frame(c, (0, 0.9), (0, 1.4), box=(0, 0, 3.8, 2.5))
    f.axes("v/c", "K/(mc^2)", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9], yticks=[0, 0.5, 1])
    f.curve(newton, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(series, color="ink", width=style.VECTOR, dash="dotted")
    f.curve(einstein, color="ink", width=style.CURVE)
    for fn, name in ((einstein, "Einstein"), (series, "first correction"), (newton, "Newton")):
        c.text(f(0.9, fn(0.9)), name, pos="right", gap=3)
    c.segment(f(0.5, newton(0.5)), f(0.5, einstein(0.5)), color="accent", width=style.VECTOR)
    f.point(0.5, newton(0.5), color="accent", r=1.6)
    f.point(0.5, einstein(0.5), color="accent", r=1.6)
    c.text(f(0.5, einstein(0.5)), "Newton 19 percent low", pos="above left", color="accent", gap=3)
