"""Q1, Chapter 4, fig:pho-iv-intensity. The current of a model phototube with a potassium cathode in the violet
line of mercury, 404.7 nm: (a) the current against the anode voltage for two powers of the light, from the model of
der:pho-retarding with the stopping potential 0.76 V of Einstein's equation; (b) the saturation current against
the power, a line through zero. A model, not a measurement."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_04 import WF, retarding, stopping  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

V0 = stopping(404.66, WF["K"])
assert f"{V0:.2f}" == "0.76"
IS = {50: 1.0, 100: 2.0}     # uW -> uA: the saturation current is proportional to the power
assert all(abs(i / p - 0.02) < 1e-12 for p, i in IS.items())

ALT = ("Two panels. Left panel: the current I in microamperes, from 0 to 2.2, against the anode voltage V from "
       "minus 1.5 to 3 volts. Two curves start at zero at V equal to minus V0, minus 0.76 volts, rise smoothly "
       "and become flat at V equal to 0: the upper curve, labelled 2P, at 2.0 microamperes, and the lower, "
       "labelled P, at 1.0 microampere. Right panel: the saturation current against the power of the light from "
       "0 to 120 microwatts; two points, 1.0 microampere at 50 microwatts and 2.0 at 100, lie on a straight line "
       "from the origin.")


@figure("q1-04-iv-intensity", size=(FULL, 2.4), panels=2, ratios=(1.4, 1), share=False, alt=ALT)
def iv_intensity(a, b):
    g = ph.Frame(a, (-1.5, 3), (0, 2.2), box=(0, 0, 4.4, 2.6))
    g.axes("V", r"I\;(\mu\mathrm{A})", "V", "", xticks=[-1, 0, 1, 2, 3], yticks=[0, 1, 2])
    for (p, i), lab, col in zip(sorted(IS.items()), ("P", "2P"), ("series2", "series1")):
        g.curve(lambda v, i=i: i * retarding(v, V0), -1.5, 3, color=col, width=style.VECTOR, n=400)
        a.label(g(3, i), lab, pos="right", color=col)
    a.label(g(-V0, 0), r"-V_0", pos="above left", size="footnotesize")
    a.caption = "current against voltage"

    h = ph.Frame(b, (0, 120), (0, 2.2), box=(0, 0, 3.0, 2.6))
    h.axes(r"P\;(\mu\mathrm{W})", r"I_\mathrm{s}\;(\mu\mathrm{A})", "", "", xticks=[0, 50, 100], yticks=[0, 1, 2])
    h.curve(lambda p: 0.02 * p, 0, 110, color="ink", width=style.VECTOR)
    for p, i in IS.items():
        h.point(p, i, color="series1", r=2.2)
    b.caption = "saturation current against power"
