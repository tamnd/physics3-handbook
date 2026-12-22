"""Q1, Chapter 4, fig:pho-iv-colours. The current of the model phototube of fig:pho-iv-intensity (potassium,
der:pho-retarding) in three lines of mercury: 365.0, 404.7 and 435.8 nm. The stopping potentials come from
Einstein's equation with the work function 2.30 eV: 1.10, 0.76 and 0.54 V. The saturation currents are chosen
different on purpose, since each line of a lamp has its own power."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_04 import WF, retarding, stopping  # noqa: E402

from phb.figlib import WIDE, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

LINES = [(365.02, "365.0", 1.2, "series3"), (404.66, "404.7", 2.0, "series1"), (435.83, "435.8", 1.5, "series2")]
V0 = {name: stopping(lam, WF["K"]) for lam, name, _, _ in LINES}
assert [f"{V0[n]:.2f}" for _, n, _, _ in LINES] == ["1.10", "0.76", "0.54"]

ALT = ("A plot of the current I in microamperes, from 0 to 2.2, against the anode voltage V from minus 1.5 to 2 "
       "volts, with three curves. Each starts at zero at a negative voltage, rises smoothly and becomes flat at "
       "V equal to 0. The curve for 365.0 nm starts at minus 1.10 volts and is flat at 1.2 microamperes; the "
       "curve for 404.7 nm starts at minus 0.76 volts and is flat at 2.0; the curve for 435.8 nm starts at minus "
       "0.54 volts and is flat at 1.5.")


@figure("q1-04-iv-colours", size=(WIDE, 2.4), alt=ALT)
def iv_colours(c):
    g = ph.Frame(c, (-1.5, 2), (0, 2.2), box=(0, 0, 5.0, 3.0))
    g.axes("V", r"I\;(\mu\mathrm{A})", "V", "", xticks=[-1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2], yticks=[0, 1, 2])
    for lam, name, i, col in LINES:
        g.curve(lambda v, i=i, v0=V0[name]: i * retarding(v, v0), -1.5, 2, color=col, width=style.VECTOR, n=500)
        c.label(g(2, i), rf"{name}\ \mathrm{{nm}}", pos="right", color=col)
        g.point(-V0[name], 0, color=col, r=2.0)
