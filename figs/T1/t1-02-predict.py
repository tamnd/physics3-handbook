"""T1, Chapter 2, fig:gas-predict. The Predict of the chapter: one reading of the gauge of a tyre.

The gauge pressure in kPa against the Celsius temperature of the air in the tyre: 220 kPa at 30 °C, the reading of
the opening. The axes run from -20 °C to 40 °C and from 0 to 300 kPa; dashed lines mark -5 °C and 0 °C, where the
reader puts the two predictions. The figure draws no line.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the gauge pressure of a tyre in kilopascals, from 0 to 300, against the temperature of its air in "
       "degrees Celsius, from minus 20 to 40. One point: 220 kilopascals at 30 degrees. Two dashed upright lines "
       "mark minus 5 and 0 degrees, where the reader marks the predicted readings.")


@figure("t1-02-predict", size=(WIDE, 2.4), alt=ALT)
def predict(c):
    f = ph.Frame(c, (-20, 40), (0, 300), box=(0, 0, 3.3, 2.0))
    f.axes(r"\theta", r"p_\mathrm{gauge}", r"^\circ C", "kPa", xticks=[-20, -10, 0, 10, 20, 30, 40],
           yticks=[0, 100, 200, 300], over=0.15)
    for t, name in ((-5, "-5"), (0, "0")):
        c.path([f(t, 0), f(t, 300)], color="muted", width=style.CTRL, dash="dashed")
        c.text(f(t, 300), "?", pos="above", gap=2)
    f.point(30, 220, color="accent", r=2.4)
    c.label(f(30, 220), r"220\ \mathrm{kPa}", pos="above", gap=4)
