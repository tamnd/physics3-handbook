"""M3, Chapter 2, fig:lag-hoop-frequency. The angular frequency of small swings of a bead on a turning hoop, from
@eq:lag-hoop-omega, against the rate, both in units of Omega_c = sqrt(g/R): omega = sqrt(1 - w^2) about the bottom
for w < 1, and omega = w sin theta_b = sqrt(w^2 - 1/w^2) about the tilted place for w > 1. The dashed line is omega
= Omega, which the curve approaches. The dot marks ex:lag-hoop-rates, w = 2, omega = 1.936."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W2 = math.sqrt(4 - 1 / 4)
assert abs(W2 * math.sqrt(9.81 / 0.15) - 15.66) < 0.01
ALT = ("A graph of omega over omega c, from 0 to 3, against capital omega over omega c, from 0 to 3. The curve "
       "starts at 1 and falls as a quarter circle to 0 at 1, marked bottom. From there it rises steeply and then "
       "bends toward a dashed line omega equals capital omega, marked tilted place. A dot sits on the curve at 2, "
       "at 1.94.")


@figure("m3-02-hoop-frequency", size=(0.75 * FULL, 2.4), alt=ALT)
def frequency(c):
    f = ph.Frame(c, (0, 3), (0, 3), box=(0, 0, 3.0, 2.0))
    f.axes(r"\Omega/\Omega_\mathrm{c}", r"\omega/\Omega_\mathrm{c}", xticks=[0, 1, 2, 3], yticks=[0, 1, 2, 3])
    f.curve(lambda w: w, 0, 3, color="muted", width=style.CTRL, dash="dashed")
    f.curve(lambda w: math.sqrt(max(0.0, 1 - w * w)), 0, 1, n=400)
    f.curve(lambda w: math.sqrt(max(0.0, w * w - 1 / (w * w))), 1, 3, n=400)
    f.point(2, W2, color="ink", r=2.0)
    c.text(f(0.3, math.sqrt(1 - 0.09)), "bottom", pos="above right", gap=3)
    c.text(f(2.4, math.sqrt(2.4 ** 2 - 1 / 2.4 ** 2)), "tilted place", pos="below right", gap=4)
    c.label(f(2.6, 2.6), r"\omega = \Omega", pos="above left", gap=3, color="mutedtext")
