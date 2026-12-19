"""E1, Chapter 8, fig:bsv-lab-field. The simulated run of lab:bsv-coil-field (_e1_08_lab: N = 50, R = 4.50 cm,
I = 0.600 A, random errors of 1 mm in the place of the sensor and 1 uT in each reading). Not a measurement. (a) The
readings against z, with the prediction eq:bsv-lab-axis, B0 = 418.9 uT. (b) The same readings against
u = (1 + z^2/R^2)^(-3/2), with the line through the origin that fits best: slope 417.6 uT (assert in _e1_08_lab)."""

import numpy as np
from _e1_08_lab import B0_FIT, B0_TRUE, BF, ZF, u_of

from _e1_02 import Frame
from phb.figlib import FULL, figure, style

ZS = np.linspace(0, 0.125, 200)
assert abs(BF[0] - B0_TRUE * 1e6) < 5

ALT = ("(a) A graph of the field on the axis of the coil, in microtesla, against z from 0 to 12 centimetres. Thirteen "
       "points follow a falling bell curve from about 420 at the centre to about 17 at 12 centimetres. (b) The same "
       "points against u, which runs from 0 to 1; they lie on a straight line through the origin with a slope of "
       "about 418 microtesla.")


@figure("e1-08-lab-field", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def labfield(a, b):
    f = Frame(a, (0, 12.5), (0, 450), (0, 0, 3.2, 2.0))
    f.axes(r"z\ (\mathrm{cm})", r"B\ (\mu\mathrm{T})", xticks=(0, 2, 4, 6, 8, 10, 12), yticks=(0, 100, 200, 300, 400))
    f.curve(ZS * 100, B0_TRUE * 1e6 * u_of(ZS), color="accent")
    for z, v in zip(ZF, BF):
        f.mark(float(z) * 100, float(v), color="ink")
    a.text(f(4.5, 330), "prediction", pos="right", color="accent", size="small")
    a.caption = r"the field against $z$"

    g = Frame(b, (0, 1.05), (0, 450), (0, 0, 3.2, 2.0))
    g.axes(r"u", r"B\ (\mu\mathrm{T})", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 100, 200, 300, 400))
    xs = np.array([0.0, 1.03])
    g.curve(xs, B0_FIT * xs, color="accent", width=style.CTRL)
    for z, v in zip(ZF, BF):
        g.mark(float(u_of(z)), float(v), color="ink")
    b.label(g(0.55, B0_FIT * 0.55), r"B_0 = 417.6\ \mu\mathrm{T}", pos="below right", color="accent", gap=5)
    b.caption = r"the field against $u$"
