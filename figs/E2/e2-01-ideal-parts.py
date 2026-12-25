"""E2, Chapter 1, fig:ckt-ideal-parts. The five simplest models as plots of V against I.

Each panel has the current I across and the voltage V up, both through zero. (a) A resistor: V = IR, a line through
the origin with the slope R. (b) A wire: V = 0, the current axis itself. (c) An open circuit: I = 0, the voltage
axis itself. (d) An ideal voltage source: V = V_s for every current. (e) An ideal current source: I = I_s for every
voltage.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Five small graphs of voltage V up against current I across, each with both axes through zero, and one "
       "thick line. For a resistor, a line through the origin with the slope R. For a wire, the line lies along "
       "the current axis, V equals 0. For an open circuit, the line lies along the voltage axis, I equals 0. For "
       "an ideal voltage source, a level line at V equals V s. For an ideal current source, an upright line at I "
       "equals I s.")


def frame(c):
    f = ph.Frame(c, (-1, 1), (-1, 1), box=(0, 0, 1.0, 1.0))
    f.axes("I", "V", xticks=[], yticks=[], grid=False, over=0.08, xat=0, yat=0)
    return f


@figure("e2-01-ideal-parts", size=(FULL, 1.45), panels=5, alt=ALT)
def ideal_parts(a, b, c, d, e):
    f = frame(a)
    f.curve(lambda i: 0.8 * i, -1, 1)
    a.label(f(0.3, 0.6), "R", pos="center", size="footnotesize")
    a.caption = "resistor"
    f = frame(b)
    f.curve(([-1, 1], [0, 0]))
    b.label(f(0.5, -0.12), "V = 0", pos="below", size="footnotesize")
    b.caption = "wire"
    f = frame(c)
    f.curve(([0, 0], [-1, 1]))
    c.label(f(0, -0.6), "I = 0", pos="right", size="footnotesize")
    c.caption = "open circuit"
    f = frame(d)
    f.curve(([-1, 1], [0.6, 0.6]))
    d.label(f(-0.5, 0.6), r"V_\mathrm{s}", pos="above", size="footnotesize")
    d.caption = "voltage source"
    f = frame(e)
    f.curve(([0.6, 0.6], [-1, 1]))
    e.label(f(0.6, -0.6), r"I_\mathrm{s}", pos="right", size="footnotesize")
    e.caption = "current source"
