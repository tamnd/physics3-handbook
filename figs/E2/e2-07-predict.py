"""E2, Chapter 7, fig:nse-predict. A resistor of 10 kohm at 20 degC with nothing joined, and an ideal voltmeter that
passes a band of 1 Hz across it. The four choices, each a thousand times the one before: 13 pV, 13 nV, 13 uV and
13 mV. The answer, 12.7 nV (ex:nse-ten-kilohm), is not shown.
"""

from _e2_07 import johnson

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

assert abs(johnson(1e4) ** 0.5 - 12.7e-9) < 0.05e-9

ALT = ("A resistor of 10 kilohms at 20 degrees Celsius, drawn on its own, with a voltmeter joined across its two "
       "leads. The voltmeter is marked band 1 hertz. Beside it, four boxes give the choices: 13 picovolts, 13 "
       "nanovolts, 13 microvolts and 13 millivolts, each with a question mark.")


@figure("e2-07-predict", size=(WIDE, 1.6), alt=ALT)
def predict(c):
    x0, x1, yt, yb = 0.0, 1.2, 1.2, 0.2
    ph.resistor(c, (x0, yt), (x0, yb), r"10\ \mathrm{k}\Omega", size=0.55, side=1)
    c.label((x0, yb - 0.2), r"20\ {}^\circ\mathrm{C}", pos="center", size="scriptsize")
    ph.wire(c, [(x0, yt), (x1, yt)])
    ph.wire(c, [(x0, yb), (x1, yb)])
    for p in ((x0, yt), (x0, yb)):
        ph.junction(c, p)
    ph.meter(c, (x1, yt), (x1, yb), kind="V", side=-1)
    c.text((x1 + 0.3, (yt + yb) / 2), "band 1 Hz", pos="right", size="scriptsize")
    xs = 2.35
    for k, v in enumerate((r"13\ \mathrm{pV}", r"13\ \mathrm{nV}", r"13\ \mu\mathrm{V}", r"13\ \mathrm{mV}")):
        y = 1.25 - 0.33 * k
        c.path([(xs, y - 0.12), (xs + 1.0, y - 0.12), (xs + 1.0, y + 0.12), (xs, y + 0.12)], color="muted",
               width=0.6, closed=True)
        c.label((xs + 0.5, y), v + r"\,?", pos="center", size="footnotesize")
