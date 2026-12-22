"""E1, Chapter 6, fig:cur-battery-model. A real battery as an ideal emf in series with an internal resistance.

(a) The model: inside the dashed box, an ideal source of emf E and a resistor r; outside, a load R joined to the two
terminals a and b. (b) The potential round the loop for the numbers of Example ex:cur-battery-load, E = 1.5 V,
r = 0.5 ohm, R = 2.5 ohm, so I = 0.5 A. Start at b (V = 0). The ideal source lifts the potential by E = 1.5 V, the
internal resistance takes Ir = 0.25 V away, so the terminal a is at 1.25 V. The load then takes the remaining
IR = 1.25 V, and the loop closes at 0.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EMF, R_INT, R_LOAD = 1.5, 0.5, 2.5
I = EMF / (R_INT + R_LOAD)
V_TERM = EMF - I * R_INT
assert abs(I - 0.5) < 1e-12 and abs(V_TERM - 1.25) < 1e-12

ALT = ("Two panels. The first is a circuit. A dashed box holds an ideal source of emf, script E, in series with a "
       "small resistor r; the box is the real battery, with terminals a and b. Outside the box a load resistor R "
       "joins a to b, and a current I goes round the loop. The second panel is a graph of the potential round the "
       "loop. From b at 0 volts the potential jumps up by 1.5 volts in the ideal source, falls by 0.25 volts in "
       "r to 1.25 volts at the terminal a, stays level along the wire, and falls by 1.25 volts in the load back "
       "to 0 at b.")


@figure("e1-06-battery-model", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def battery_model(a, b):
    # (a) the circuit
    ph.battery(a, (0, 0.2), (0, 1.0), r"\mathcal{E}", size=0.12, plate=0.22, side=1)
    ph.wire(a, [(0, 1.0), (0, 1.15)])
    ph.resistor(a, (0, 1.15), (0, 1.85), "r", size=0.5, side=1)
    ph.wire(a, [(0, 1.85), (0, 2.0), (0.75, 2.0)])
    ph.wire(a, [(0, 0.2), (0, 0.0), (0.75, 0.0)])
    a.path([(-0.55, -0.15), (0.45, -0.15), (0.45, 2.15), (-0.55, 2.15)], color="muted", width=style.CTRL, dash="dashed",
           closed=True)
    a.text((-0.05, 2.15), "battery", pos="above", size="footnotesize")
    ph.junction(a, (0.75, 2.0), "a", pos="above")
    ph.junction(a, (0.75, 0.0), "b", pos="below")
    ph.wire(a, [(0.75, 2.0), (1.6, 2.0), (1.6, 1.4)])
    ph.resistor(a, (1.6, 1.4), (1.6, 0.6), "R", size=0.6, side=1)
    ph.wire(a, [(1.6, 0.6), (1.6, 0.0), (0.75, 0.0)])
    ph.current(a, (0.9, 2.0), (1.5, 2.0), "I", t=0.5, side=1)
    a.caption = "the model"
    # (b) the potential round the loop
    f = ph.Frame(b, (0, 4), (0, 1.7), box=(0, 0, 2.5, 2.0))
    xs = [0, 0.5, 0.5, 1.0, 1.5, 2.0, 3.5, 4.0]
    ys = [0, 0, EMF, EMF, V_TERM, V_TERM, 0, 0]
    f.axes("", "V", "", "V", xticks=[], yticks=[0, 0.5, 1.0, 1.5], grid=False)
    f.curve((xs, ys), color="accent")
    for x, name in ((0.25, "b"), (0.75, r"\mathcal{E}"), (1.25, "r"), (1.75, "a"), (2.75, "R"), (3.75, "b")):
        b.label(f(x, 0), name, pos="below", size="footnotesize")
    b.label(f(0.5, 0.75), r"+\mathcal{E}", pos="right", size="footnotesize")
    b.label(f(1.25, 1.375), r"-Ir", pos="above right", size="footnotesize")
    b.label(f(2.75, 0.625), r"-IR", pos="above right", size="footnotesize")
    b.caption = "potential round the loop"
