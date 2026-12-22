"""E3, Chapter 2, fig:rfr-ptolemy. Ptolemy's table of refraction from air into water [smith1996] (PTOLEMY in
_e3_02) against Snell's law with n = 1.333, and the line theta_2 = theta_1 of a ray that does not bend. Up to 60
degrees his angles are within 0.7 degrees of the law; at 80 degrees his angle is 2.4 degrees too large (asserted).
"""

import numpy as np

from _e3_02 import PTOLEMY, W, snell
from phb.figlib import figure, style
from phb.figlib import physics as ph

DIFF = [b - snell(a) for a, b in PTOLEMY]
assert max(abs(d) for d in DIFF[:6]) < 0.7 and round(DIFF[-1], 1) == 2.4

ALT = ("A graph of the angle of refraction in water, from 0 to 90 degrees, against the angle of incidence in air, from "
       "0 to 90 degrees. Eight dots show Ptolemy's values at 10, 20 and so on up to 80 degrees. A curve shows "
       "Snell's law: it rises nearly straight at first and then bends over to about 48 degrees at 80 degrees. The "
       "dots lie on the curve up to 60 degrees and above it at 70 and 80 degrees. A dashed diagonal line shows a "
       "ray that does not bend.")


@figure("e3-02-ptolemy", size=(W(0.75), 2.7), alt=ALT)
def ptolemy(c):
    c.view(-14, 104, -14, 70)
    f = ph.Frame(c, (0, 90), (0, 60), box=(0, 0, 90, 60))
    f.axes(r"\theta_1", r"\theta_2", r"^\circ", r"^\circ", xticks=[0, 30, 60, 90], yticks=[0, 20, 40, 60])
    f.curve(([0, 60], [0, 60]), color="muted", width=style.CTRL, dash="dashed")
    xs = np.linspace(0, 90, 181)
    f.curve((xs, [snell(x) for x in xs]))
    for a, b in PTOLEMY:
        f.point(a, b, r=2.2)
    c.text(f(62, 38), "Snell's law", pos="below right")
    c.text(f(PTOLEMY[-1][0], PTOLEMY[-1][1]), "Ptolemy", pos="above")
    c.text(f(57, 57), "no bending", pos="left")
