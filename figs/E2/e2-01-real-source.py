"""E2, Chapter 1, fig:ckt-real-source. A battery as an ideal voltage source in series with a resistor.

(a) Inside the dashed box, the ideal source E and the resistor r; the terminals a and b are outside. (b) The terminal
voltage V = E - I r against the current I for the simulated battery of fig:ckt-opening, E = 9.40 V and r = 4.0 ohm
(solid), and the ideal source V = 9.40 V (dashed). The line of the model meets V = 0 at E/r = 2.35 A, where a real
battery is far outside its model; the loads of fig:ckt-opening use only the first 0.2 A.
"""

from _e2_01 import EMF, R_INT, terminal

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

I_SC = EMF / R_INT
assert abs(I_SC - 2.35) < 1e-12

ALT = ("Two panels. The first is a circuit: a dashed box, the battery, holds an ideal voltage source script E in "
       "series with a resistor r, and leads go out to the terminals a and b. The second is a graph of the terminal "
       "voltage against the current, from 0 to 2.5 amperes. A dashed level line at 9.40 volts is the ideal "
       "source. A solid line, the model, starts at 9.40 volts and falls to zero at 2.35 amperes, script E over r.")


@figure("e2-01-real-source", size=(FULL, 2.2), panels=2, share=False, ratios=(1, 1.7), alt=ALT)
def real_source(a, b):
    # (a) the model
    ph.battery(a, (0, 0.2), (0, 1.0), r"\mathcal{E}", size=0.12, plate=0.22, side=1)
    ph.wire(a, [(0, 1.0), (0, 1.15)])
    ph.resistor(a, (0, 1.15), (0, 1.85), "r", size=0.5, side=1)
    ph.wire(a, [(0, 1.85), (0, 2.0), (0.9, 2.0)])
    ph.wire(a, [(0, 0.2), (0, 0.0), (0.9, 0.0)])
    a.path([(-0.55, -0.15), (0.45, -0.15), (0.45, 2.15), (-0.55, 2.15)], color="muted", width=style.CTRL,
           dash="dashed", closed=True)
    a.text((-0.05, 2.15), "battery", pos="above", size="footnotesize")
    terminal(a, (0.9, 2.0), "a")
    terminal(a, (0.9, 0.0), "b")
    a.caption = "the model"
    # (b) the line of the model
    f = ph.Frame(b, (0, 2.5), (0, 10), box=(0, 0, 3.2, 2.0))
    f.axes("I", "V", "A", "V", xticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5], yticks=[0, 5, 10])
    f.curve(([0, 2.5], [EMF, EMF]), color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda i: EMF - i * R_INT, 0, I_SC)
    b.label(f(2.0, EMF), r"V = \mathcal{E}", pos="above", size="footnotesize")
    b.label(f(1.2, EMF - 1.2 * R_INT), r"V = \mathcal{E} - Ir", pos="above right", size="footnotesize")
    b.label(f(I_SC, 0), r"\mathcal{E}/r", pos="above right", size="footnotesize")
    b.caption = "terminal voltage"
