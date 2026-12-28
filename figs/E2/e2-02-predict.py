"""E2, Chapter 2, fig:sig-predict. The question of the chapter opening: a square wave of 1 kHz, from 0 V to 1 V,
into an RC low-pass whose corner is also 1 kHz. The input is drawn on the left for two periods; the output, on the
right, is left blank, for the reader to sketch. Example ex:sig-predict-square gives the answer.
"""

from _e2_01 import ground, terminal
from _e2_02 import square_source

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("On the left, a small graph of the input: a square wave from 0 to 1 volt, two periods of 1 millisecond. In "
       "the middle, the circuit: a source of a square wave of 1 kilohertz, a resistor R in series, and a capacitor C "
       "to ground, with the corner frequency 1 kilohertz. The output is taken across the capacitor. On the right, "
       "an empty graph with a question mark, where the reader sketches the output.")


def square(t: float) -> float:
    return 1.0 if (t % 1.0) < 0.5 else 0.0


@figure("e2-02-predict", size=(WIDE, 1.7), alt=ALT)
def predict(c):
    # the input, two periods of 1 ms
    f = ph.Frame(c, (0, 2), (0, 1.3), box=(-2.6, 0.1, -1.0, 1.1))
    f.axes("t", "", "ms", "", xticks=[0, 1, 2], yticks=[0, 1], grid=False)
    xs, ys = [0.0], [1.0]
    for k in range(2):
        xs += [k + 0.5, k + 0.5, k + 1.0, k + 1.0]
        ys += [1.0, 0.0, 0.0, 1.0]
    f.curve((xs[:-1], ys[:-1]))
    c.text(f(1.0, 1.3), "in", pos="above", size="footnotesize")
    # the circuit
    square_source(c, (0, 0), (0, 1.2), r"1\ \mathrm{kHz}", side=1)
    ph.wire(c, [(0, 1.2), (0.2, 1.2)])
    ph.resistor(c, (0.2, 1.2), (1.2, 1.2), "R", size=0.6, side=1)
    ph.wire(c, [(1.2, 1.2), (2.0, 1.2)])
    ph.capacitor(c, (1.4, 1.2), (1.4, 0.0), "C", side=-1)
    ph.junction(c, (1.4, 1.2))
    ph.junction(c, (1.4, 0.0))
    ph.wire(c, [(0, 0), (2.0, 0)])
    terminal(c, (2.0, 1.2))
    terminal(c, (2.0, 0.0))
    ground(c, (0.7, 0.0))
    c.label((0.7, -0.45), r"f_\mathrm{c} = 1\ \mathrm{kHz}", pos="center", size="footnotesize")
    # the output, left for the reader
    g = ph.Frame(c, (0, 2), (0, 1.3), box=(2.6, 0.1, 4.2, 1.1))
    g.axes("t", "", "ms", "", xticks=[0, 1, 2], yticks=[0, 1], grid=False)
    c.text(g(1.0, 1.3), "out", pos="above", size="footnotesize")
    c.text(g(1.0, 0.6), "?", pos="center", size="large")
    c.path([g(0, 1.0), g(2, 1.0)], color="light", width=style.GRID)
