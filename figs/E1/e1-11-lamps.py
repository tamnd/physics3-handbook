"""E1, Chapter 11, fig:lac-lamps. The currents in the two branches of fig:lac-predict after the switch closes, for
the values of ex:lac-two-lamps: a 9.0 V battery; branch A a coil of L = 15 H and 10 ohm with a 20 ohm lamp; branch B a
10 ohm resistor with an equal lamp. Branch B jumps at once to 0.30 A. Branch A rises with tau = L/R = 0.50 s and
reaches 90 percent at 1.15 s."""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

E, L, R = 9.0, 15.0, 30.0
TAU, IF = L / R, E / R
T90 = TAU * math.log(10)
assert TAU == 0.5 and abs(IF - 0.30) < 1e-12 and round(T90, 2) == 1.15

ALT = ("A graph of current against time from 0 to 3 seconds. The current in branch B, with the resistor, jumps at "
       "once to 0.30 amperes and stays there. The current in branch A, with the coil, rises smoothly from zero and "
       "reaches 90 percent of 0.30 amperes at 1.15 seconds.")


@figure("e1-11-lamps", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def lamps(c):
    f = ph.Frame(c, (0, 3), (0, 0.35), box=(0, 0, 3.6, 2.0))
    f.axes("t", "I", xunit="s", yunit="A", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[0, 0.1, 0.2, 0.3])
    f.curve(([0, 0, 3], [0, IF, IF]), color="ink", width=style.VECTOR, dash="dashed")
    c.text(f(2.5, IF), "B", pos="above")
    f.curve(lambda t: IF * (1 - math.exp(-t / TAU)), color="accent")
    c.text(f(0.55, 0.17), "A", pos="right", color="accent")
    c.segment(f(T90, 0), f(T90, 0.9 * IF), color="muted", width=style.CTRL, dash="dashed")
    f.point(T90, 0.9 * IF, r"1.15\ \mathrm{s}", pos="below right", r=2.2)
