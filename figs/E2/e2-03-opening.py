"""E2, Chapter 3, fig:dio-opening. What goes into a phone charger and what comes out, over the same 40 ms.

(a) The wall socket: 230 V rms at 50 Hz, a sine of amplitude sqrt(2) x 230 V = 325 V that changes sign a hundred
times a second. (b) The USB plug: 5.0 V, steady, as a meter on DC volts reads it. The two plots have their own
vertical scales.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

VP = math.sqrt(2) * 230
assert abs(VP - 325.27) < 0.01

ALT = ("Two graphs of voltage against time, each over 40 milliseconds. The first, the wall socket, is a sine that "
       "swings between plus and minus 325 volts and passes through zero every 10 milliseconds, four periods in all. "
       "The second, the USB plug of the charger, is a flat line at 5.0 volts on a scale from 0 to 6 volts.")


@figure("e2-03-opening", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def opening(a, b):
    f = ph.Frame(a, (0, 40), (-400, 400), box=(0, 0, 2.1, 1.5))
    f.axes("t", "v", "ms", "V", xticks=[0, 10, 20, 30, 40], yticks=[-325, 0, 325], xat=-400, grid=False)
    a.path([f(0, 0), f(40, 0)], color="light", width=style.GRID)
    for y in (-325, 325):
        a.path([f(0, y), f(40, y)], color="light", width=style.GRID)
    f.curve(lambda t: VP * math.sin(2 * math.pi * 50 * t / 1000), 0, 40, n=400)
    a.caption = "the wall socket"
    g = ph.Frame(b, (0, 40), (0, 6), box=(0, 0, 2.1, 1.5))
    g.axes("t", "v", "ms", "V", xticks=[0, 10, 20, 30, 40], yticks=[0, 2, 4, 5, 6],
           yticklabels=["0", "2", "4", "", "6"], grid=False)
    g.curve(lambda t: 5.0, 0, 40)
    b.label(g(20, 5.0), r"5.0\ \mathrm{V}", pos="above", size="footnotesize", color="accent")
    b.caption = "the USB plug"
