"""T1, Chapter 1, fig:tem-predict. The Predict of the chapter: two readings of the pressure of a sealed jar of air.

The pressure p in kPa against the Celsius temperature of the water around the jar: 100.0 kPa at 0.0 °C (melting ice)
and 136.6 kPa at 100.0 °C (boiling water), the readings of ex:tem-jar-zero. The axes run from -300 °C to 120 °C and
from 0 kPa, so that the reader can draw the line down to zero pressure; the figure draws no line.
"""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

PTS = [(0.0, 100.0), (100.0, 136.6)]

ALT = ("A graph of pressure in kilopascals, from 0 to 150, against the temperature in degrees Celsius, from minus 300 "
       "to 100. Two points: 100.0 kilopascals at 0 degrees, in melting ice, and 136.6 kilopascals at 100 degrees, in "
       "boiling water. The rest of the graph, down to zero pressure and far below zero degrees, is empty.")


@figure("t1-01-predict", size=(WIDE, 2.4), alt=ALT)
def predict(c):
    f = ph.Frame(c, (-300, 120), (0, 150), box=(0, 0, 3.4, 2.0))
    f.axes(r"\theta", "p", r"^\circ C", "kPa", xticks=[-300, -200, -100, 0, 100], yticks=[0, 50, 100, 150],
           over=0.15)
    for (x, y), name in zip(PTS, ["melting ice", "boiling water"]):
        f.point(x, y, color="accent", r=2.4)
        c.text(f(x, y), name, pos="above left", gap=3, size="footnotesize")
    c.label(f(0, 100.0), r"100.0\ \mathrm{kPa}", pos="below right", gap=3)
    c.label(f(100, 136.6), r"136.6\ \mathrm{kPa}", pos="below right", gap=3)
