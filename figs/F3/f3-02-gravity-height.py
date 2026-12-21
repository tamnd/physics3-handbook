"""F3, Chapter 2, fig:ser-gravity-height. g against the height, exact and to first order (still of gravity-height).

R = 6371 km and g0 = 9.80665 m/s^2. (a) g(h) = g0/(1 + h/R)^2 (solid) and the first-order line g0(1 - 2h/R) (dashed)
for h from 0 to 2000 km. At the ISS, h = 400 km and h/R = 0.0628: the exact value is 8.68 m/s^2 (accent dot) and the
line gives 8.58 (asserted). (b) The error of the line, 100 (line - exact)/exact, in percent (accent), with the guide
-100 x 3(h/R)^2 (dotted). At 400 km the error is -1.2 percent (asserted). The numbers of ex:ser-iss-gravity are
asserted too: g/g0 = 0.8744 to first order and 0.8853 exact, the second-order 0.8862 (0.88626 unrounded, 0.1 percent above), the term
3(h/R)^2 = 0.0118 against the error 0.0109, 2 parts in a million for 6.4 m, and 7 parts in a million at 10 km.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R, G0, ISS = 6371.0, 9.80665, 400.0


def exact(h):
    return G0 / (1 + np.asarray(h, float) / R) ** 2


def line(h):
    return G0 * (1 - 2 * np.asarray(h, float) / R)


def error(h):
    return 100 * (line(h) - exact(h)) / exact(h)


E = ISS / R
assert round(E, 4) == 0.0628 and round(float(exact(ISS)), 2) == 8.68 and round(float(line(ISS)), 2) == 8.58
assert round(float(error(ISS)), 1) == -1.2
assert round(1 - 2 * E, 4) == 0.8744 and round(1 / (1 + E) ** 2, 4) == 0.8853
S2 = 1 - 2 * E + 3 * E ** 2
assert round(0.8744 + 0.0118, 4) == 0.8862 and abs(S2 - 0.8862) < 1e-4 and round(100 * (S2 * (1 + E) ** 2 - 1), 1) == 0.1
assert round(3 * E ** 2, 4) == 0.0118 and round(1 / (1 + E) ** 2 - (1 - 2 * E), 4) == 0.0109
assert round(2 * 6.4e-3 / R * 1e6, 1) == 2.0 and round(3 * (10 / R) ** 2 * 1e6) == 7

ALT = ("(a) A graph of the free-fall acceleration g in metres per second squared against the height h in kilometres "
       "from 0 to 2000. The exact curve falls from 9.81 and bends up; the dashed first-order line starts with it and "
       "falls straight, below the curve, to 3.65 at 2000 kilometres, where the curve is at 5.68. At 400 kilometres "
       "the International Space Station is marked: the curve gives 8.68 and the line 8.58. (b) The error of the line "
       "in percent against the height: it starts at 0 and falls ever faster, to about minus 36 percent at 2000 "
       "kilometres. A dotted guide, minus 300 times h over R squared, stays close to it at small heights. At 400 "
       "kilometres the error is minus 1.2 percent.")


@figure("f3-02-gravity-height", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def gravity(a, b):
    hs = np.linspace(0, 2000, 201)
    f = ph.Frame(a, (0, 2000), (3, 10), box=(0, 0, 4.6, 4.4))
    f.axes("h", "g", "km", "m/s^2", xticks=[0, 500, 1000, 1500, 2000], xticklabels=["0", "", "1000", "", "2000"],
           yticks=[4, 6, 8, 10])
    f.curve((hs, exact(hs)), color="ink")
    f.curve((hs, line(hs)), color="ink", width=style.VECTOR, dash="dashed")
    a.segment(f(ISS, 3), f(ISS, float(line(ISS))), color="muted", width=style.CONSTR, dash="dashed")
    a.text(f(ISS, 3), "ISS", pos="above right", size="footnotesize", gap=3)
    f.point(ISS, float(line(ISS)), r=1.8, hollow=True)
    f.point(ISS, float(exact(ISS)), r=2.4, color="accent")
    a.label(f(ISS, float(exact(ISS))), f"{float(exact(ISS)):.2f}", pos="above right", color="accent", gap=3)
    a.label(f(ISS, float(line(ISS))), f"{float(line(ISS)):.2f}", pos="below left", gap=3)
    a.caption = "the acceleration"

    g = ph.Frame(b, (0, 2000), (-40, 0), box=(0, 0, 4.6, 4.4))
    g.axes("h", "", "km", xticks=[0, 500, 1000, 1500, 2000], xticklabels=["0", "", "1000", "", "2000"],
           yticks=[-40, -30, -20, -10, 0])
    b.text(g(0, 0) + (0, 0.25), "error (\\%)", pos="above", size="footnotesize")
    g.curve((hs, -300 * (hs / R) ** 2), color="ink", width=style.VECTOR, dash="dotted")
    g.curve((hs, error(hs)), color="accent")
    g.point(ISS, float(error(ISS)), r=2.4, color="accent")
    b.label(g(ISS, float(error(ISS))), f"{float(error(ISS)):.1f}\\%", pos="below left", color="accent", gap=3)
    b.label(g(1700, -300 * (1700 / R) ** 2), "-300\\,(h/R)^2", pos="above right", gap=3)
    b.caption = "the error of the line"
