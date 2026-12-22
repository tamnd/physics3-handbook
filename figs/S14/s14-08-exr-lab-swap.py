"""S14, Chapter 8, fig:trd-exr-lab-swap (exr:trd-lab-swap, SIMULATED; SWAP of _s14_08c). The reading of scale B
against the reading of scale A for the six pairs of readings in each order of the scales: filled dots (series1) for
the first order (A at your hand), rings (series2) for the second order (B at your hand). The line of equal readings
in ink. Every point lies above the line, and farther above it at larger readings.
"""

from _s14_08c import SWAP

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert len(SWAP[0][0]) == len(SWAP[1][0]) == 6

ALT = ("A graph of the reading of scale B in newtons, from 20 to 42, against the reading of scale A in newtons, from "
       "20 to 42. A straight line at 45 degrees is marked equal readings. Filled dots mark the first order of the "
       "scales and rings mark the second order. All twelve points lie a little above the line, and the gap grows "
       "a little at larger readings.")


@figure("s14-08-exr-lab-swap", size=(3.6, 2.5), aspect="auto", alt=ALT)
def lab_swap(c):
    f = ph.Frame(c, (20, 42), (20, 42), box=(0.0, 0.0, 2.2, 2.2))
    f.axes(r"F_\text{BA}", r"F_\text{AB}", "N", "N", xticks=[20, 25, 30, 35, 40], yticks=[20, 25, 30, 35, 40],
           over=(0.06, 0.08))
    f.curve(lambda x: x, 20, 42, color="ink", width=style.CTRL)
    for a, b in zip(*SWAP[0]):
        c.point(f(a, b), color="series1", r=1.9)
    for a, b in zip(*SWAP[1]):
        c.point(f(a, b), color="series2", hollow=True, r=2.9)
    c.text(f(36, 36), "equal readings", pos="below right", gap=6)
    x, y = 2.45, 0.42
    c.point((x, y), color="series1", r=1.9)
    c.text((x + 0.06, y), "first order", pos="right", gap=2)
    c.point((x, y - 0.22), color="series2", hollow=True, r=2.9)
    c.text((x + 0.06, y - 0.22), "second order", pos="right", gap=2)
