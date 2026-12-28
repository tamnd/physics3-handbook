"""M3, Chapter 6, fig:sml-start. The start of ex:sml-start over 8 s: the light bob pulled 4.0 cm aside and the heavy
bob held at zero, both let go from rest. x1 = 1.6 cos(w1 t) + 2.4 cos(w2 t) and x2 = 1.6 cos(w1 t) - 1.6 cos(w2 t) in
cm, with w1 = 4.43 and w2 = 6.02 rad/s. The dashed envelopes are sqrt(A^2 + B^2 + 2AB cos((w2 - w1) t)): for the light
bob between 0.8 and 4.0 cm, for the heavy bob between 0 and 3.2 cm. The beat period 2 pi/(w2 - w1) = 3.94 s is marked."""

import numpy as np

import _m3_06 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 8, 1200)
DW = k.W2 - k.W1


def envelope(a, b, t):
    return np.sqrt(a * a + b * b + 2 * a * b * np.cos(DW * t))


_e1 = envelope(100 * k.A1, 100 * k.B1, T)
_e2 = envelope(100 * k.A1, 100 * k.B2, T)
assert round(_e1.min(), 1) == 0.8 and round(_e1.max(), 1) == 4.0
assert round(_e2.min(), 1) == 0.0 and round(_e2.max(), 1) == 3.2
ALT = ("Two graphs of shift in centimetres against time from 0 to 8 seconds, one above the other. (a) The light bob "
       "starts at 4 centimetres and swings back and forth; its swing shrinks to about 0.8 centimetres near 2 seconds, "
       "grows back to 4 near 4 seconds, and shrinks again, between dashed envelopes. (b) The heavy bob starts at "
       "zero; its swing grows to 3.2 centimetres near 2 seconds and falls back to zero near 3.9 seconds, where it "
       "stops for an instant. A double arrow from 0 to 3.94 seconds marks the beat period.")


def plot(c, xs, env, a, b, name, col):
    f = ph.Frame(c, (0, 8.4), (-4.6, 4.6), box=(0, 0, 4.4, 1.2))
    f.axes("t", name, "s", "cm", xticks=[0, 2, 4, 6, 8], yticks=[-4, 0, 4], xat=-4.6)
    for sg in (1, -1):
        f.curve((T, sg * env), color="muted", width=style.CTRL, dash="dashed")
    f.curve((T, xs), color=col, width=style.CURVE)
    return f


@figure("m3-06-start", size=(FULL, 2.9), panels=2, cols=1, aspect="auto", alt=ALT)
def start(a, b):
    x1, x2 = k.bobs(T)
    plot(a, x1, _e1, 100 * k.A1, 100 * k.B1, "x_1", "series1")
    a.caption = "the light bob"
    f = plot(b, x2, _e2, 100 * k.A1, 100 * k.B2, "x_2", "series2")
    b.arrow(f(0, 4.1), f(k.T_BEAT, 4.1), color="ink", width=style.CTRL, both=True,
            label=rf"{k.T_BEAT:.2f}\,\mathrm{{s}}", pos="above", at=0.5)
    b.caption = "the heavy bob"
