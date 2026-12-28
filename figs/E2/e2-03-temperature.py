"""E2, Chapter 3, fig:dio-temperature. The forward voltage of the 1N4148 against the temperature of its junction.

Four straight lines from -40 degC to 150 degC at 0.1, 1, 10 and 100 mA, read from the data sheet [vishay2024diode]
(see _e2_03.TEMP). Their slopes are -2.2, -1.8, -1.5 and -1.1 mV/K. At 25 degC, marked dotted, they pass the points of
the forward curve.
"""

from _e2_03 import TEMP, temp_line

from phb.figlib import figure, style
from phb.figlib import physics as ph

SLOPES = [(a - b) / 190 * 1e3 for _, a, b in TEMP]
assert [round(s, 1) for s in SLOPES] == [2.2, 1.8, 1.5, 1.1]
NAMES = (r"0.1\ \mathrm{mA}", r"1\ \mathrm{mA}", r"10\ \mathrm{mA}", r"100\ \mathrm{mA}")

ALT = ("A graph of the forward voltage of a small diode, from 0.2 to 1.0 volt, against the temperature of its "
       "junction, from minus 40 to 150 degrees Celsius. Four straight lines fall from left to right, one for each "
       "current: 0.1, 1, 10 and 100 milliamperes, the line of the largest current on top. The line at 0.1 "
       "milliamperes falls the most steeply, by 2.2 millivolts per kelvin, and the line at 100 milliamperes the "
       "least, by 1.1 millivolts per kelvin. A dotted vertical line marks 25 degrees.")


@figure("e2-03-temperature", size=(4.8, 2.3), alt=ALT)
def temperature(c):
    f = ph.Frame(c, (-40, 150), (0.1, 1.0), box=(0, 0, 3.4, 1.9))
    f.axes("T", r"V_\mathrm{D}", r"{}^\circ C", "V", xticks=[-40, 0, 25, 50, 100, 150],
           xticklabels=["-40", "0", "25", "50", "100", "150"], yticks=[0.2, 0.4, 0.6, 0.8, 1.0],
           yticklabels=["0.2", "0.4", "0.6", "0.8", "1.0"])
    c.path([f(25, 0.1), f(25, 1.0)], color="muted", width=style.CTRL, dash="dotted")
    for k in range(4):
        f.curve(lambda t, k=k: temp_line(k, t), -40, 150, color="accent" if k == 1 else "ink",
                width=style.CURVE if k == 1 else style.VECTOR, n=2)
        c.label(f(150, temp_line(k, 150)), NAMES[k], pos="right", size="footnotesize")
    # in the open space between the lines of 1 mA and 10 mA, right of the 100 degC grid line and between the grid
    # lines of 0.4 V and 0.6 V, so that it touches no line
    assert temp_line(1, 106) < 0.48 and temp_line(2, 144) > 0.55
    c.label(f(125, 0.512), r"-1.8\ \mathrm{mV/K}", pos="center", size="footnotesize", color="accent")
