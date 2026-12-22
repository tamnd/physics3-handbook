"""T1, Chapter 1, fig:tem-isotherms. Isotherms of a gas and of a rubber band, labelled by one thermometer.

The readings 0, 20, 40, 60 and 80 of one thermometer, drawn darker as the reading grows. (a) A gas, one amount at low
pressure: p V = n R T with n R = 1 J/K, so p in kPa is T/V with V in litres, from 0.5 to 3 L. (b) A rubber band in
the simple model of rubber elasticity: the tension F = k T (lambda - 1/lambda^2) with k = 0.01 N/K, lambda the length
over the length with no load, from 1 to 3; at a fixed length the tension grows with T (not measured). A dot marks a
state on the curve 40 of each panel; the two states are in equilibrium with each other. Asserted: the tension of the
band at lambda = 3 and 80 is 10.2 N, and at a fixed length the curves of both panels rise with the reading.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

T0 = 273.15
READ = [0, 20, 40, 60, 80]
K = 0.01


def p_gas(v, r):
    return (r + T0) / v


def f_band(lam, r):
    return K * (r + T0) * (lam - 1 / lam ** 2)


assert round(f_band(3.0, 80), 1) == 10.2
assert all(p_gas(1.0, a) < p_gas(1.0, b) and f_band(2.0, a) < f_band(2.0, b) for a, b in zip(READ, READ[1:]))

ALT = ("Two graphs with five curves each, for the readings 0, 20, 40, 60 and 80 of one thermometer; the curves "
       "0, 40 and 80 are labelled. (a) The "
       "pressure of a gas in kilopascals against its volume in litres: five falling curves, the higher ones for the "
       "higher readings. (b) The tension of a rubber band in newtons against its length divided by its length with "
       "no load, from 1 to 3: five rising curves from zero, the higher ones for the higher readings. A dot marks a "
       "state on the curve 40 in each graph.")


def shade(i):
    return tint("accent", 0.7 - 0.7 * i / (len(READ) - 1))


@figure("t1-01-isotherms", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def isotherms(a, b):
    f = ph.Frame(a, (0, 3.2), (0, 800), box=(0, 0, 2.2, 1.9))
    f.axes("V", "p", "L", "kPa", xticks=[0, 1, 2, 3], yticks=[0, 200, 400, 600, 800], over=0.15)
    for i, r in enumerate(READ):
        f.curve(lambda v, r=r: p_gas(v, r), 0.45, 3.0, color=shade(i), width=style.VECTOR)
    for r in (0, 40, 80):
        a.text(f(0.45, p_gas(0.45, r)), str(r), pos="left", gap=2, size="footnotesize")
    f.point(1.5, p_gas(1.5, 40), color="ink", r=2.2)
    a.caption = "a gas"

    g = ph.Frame(b, (1, 3.2), (0, 12), box=(0, 0, 2.2, 1.9))
    g.axes("L/L_0", "F", "", "N", xticks=[1, 2, 3], yticks=[0, 4, 8, 12], over=0.15)
    for i, r in enumerate(READ):
        g.curve(lambda x, r=r: f_band(x, r), 1.0, 3.0, color=shade(i), width=style.VECTOR)
    for r in (0, 40, 80):
        b.text(g(3.0, f_band(3.0, r)), str(r), pos="right", gap=2, size="footnotesize")
    g.point(2.2, f_band(2.2, 40), color="ink", r=2.2)
    b.caption = "a rubber band"
