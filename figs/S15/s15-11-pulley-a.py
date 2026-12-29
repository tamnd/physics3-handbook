"""S15, Chapter 11, fig:moi-pulley-a (sec:moi-second-law, ex:moi-pulley). The acceleration a = m g/(m + I/R^2) of a
hanging mass of 0.20 kg against the extra mass I/R^2 of the wheel, from 0 to 2.0 kg (PUL_* of _s15_11b.py). A dashed
line at g = 9.81 m/s^2, the limit of a light wheel, and a point at the disc of ex:moi-pulley, 0.50 kg and 2.80 m/s^2,
with dotted lines to the axes.
"""

from _s15_11b import G, PUL_A, PUL_IR2, PUL_M

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (f"{PUL_IR2:.2f}", f"{PUL_A:.2f}", f"{PUL_M:.2f}") == ("0.50", "2.80", "0.20")


def acc(x):
    return PUL_M * G / (PUL_M + x)


ALT = ("A graph of the acceleration a in metres per second squared, from 0 to 10, against I over R squared in "
       "kilograms, from 0 to 2. A dashed level line at the top is marked g. A curve starts on the dashed line at 0, "
       "falls steeply and then more slowly, to under 1 at 2 kg. A dot on the curve at 0.50 kg is marked 2.80 m/s "
       "squared, with dotted lines from it to the two axes.")


@figure("s15-11-pulley-a", size=(3.1, 1.85), alt=ALT)
def pulley_a(c):
    f = ph.Frame(c, (0, 2.1), (0, 10.5), box=(0, 0, 2.5, 1.4))
    f.axes("I/R^2", "a", "kg", "m/s^2", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[0, 2, 4, 6, 8, 10],
           over=(0.15, 0.12))
    c.path([tuple(f(0, G)), tuple(f(2.1, G))], color="muted", width=style.CTRL, dash="dashed")
    c.label(tuple(f(2.1, G)), "g", pos="above left", gap=2, color="muted")
    f.curve(acc, 0, 2.0, color="accent")
    p = f(PUL_IR2, PUL_A)
    c.path([tuple(f(PUL_IR2, 0)), tuple(p), tuple(f(0, PUL_A))], color="muted", width=style.CONSTR, dash="dotted")
    c.point(tuple(p))
    c.label(tuple(p), r"2.80\,\mathrm{m/s^2}", pos="above right", gap=3)
