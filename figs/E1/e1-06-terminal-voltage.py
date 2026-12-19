"""E1, Chapter 6, fig:cur-terminal-voltage. The terminal voltage of a battery falls as the current rises.

The model of fig:cur-battery-model gives V = E - Ir: a straight line from V = E at I = 0 (no current, the meter
reads the emf) to V = 0 at the short-circuit current E/r = 3 A. The load R = 2.5 ohm sets a second line, V = IR,
through the origin. The circuit works where the two lines cross, at I = 0.5 A and V = 1.25 V. Numbers of Example
ex:cur-battery-load: E = 1.5 V, r = 0.5 ohm.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

EMF, R_INT, R_LOAD = 1.5, 0.5, 2.5
I_SC = EMF / R_INT
I_OP = EMF / (R_INT + R_LOAD)
assert abs(I_SC - 3.0) < 1e-12 and abs(I_OP - 0.5) < 1e-12

ALT = ("A graph of terminal voltage V against current I. A straight line, labelled V equals script E minus I r, "
       "falls from 1.5 volts at zero current to zero at the short-circuit current of 3 amperes; its slope is minus "
       "r. A second line through the origin, labelled V equals I R for a load of 2.5 ohms, rises. The two lines "
       "cross at 0.5 amperes and 1.25 volts, which is where the circuit works.")


@figure("e1-06-terminal-voltage", size=(WIDE, 2.4), alt=ALT)
def terminal(c):
    f = ph.Frame(c, (0, 3.3), (0, 1.75), box=(0, 0, 3.6, 2.1))
    f.axes("I", "V", "A", "V", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1.0, 1.5])
    f.curve(lambda i: EMF - i * R_INT, 0, I_SC, color="accent")
    f.curve(lambda i: i * R_LOAD, 0, 0.68, color="ink", width=style.CTRL, dash="dashed")
    v_op = EMF - I_OP * R_INT
    c.path([f(I_OP, 0), f(I_OP, v_op)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([f(0, v_op), f(I_OP, v_op)], color="muted", width=style.CONSTR, dash="dotted")
    f.point(I_OP, v_op)
    c.label(f(0.72, 1.40), r"(0.5\ \mathrm{A},\ 1.25\ \mathrm{V})", pos="right", size="footnotesize")
    c.label(f(1.8, EMF - 1.8 * R_INT), r"V = \mathcal{E} - Ir", pos="above right", size="footnotesize")
    c.label(f(0.66, 1.65), r"V = IR", pos="right", size="footnotesize")
    c.label(f(0, EMF), r"\mathcal{E}", pos="above right", size="footnotesize")
    c.label(f(I_SC, 0), r"\mathcal{E}/r", pos="above right", size="footnotesize")
