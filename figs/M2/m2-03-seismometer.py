"""M2, Chapter 3, fig:rsn-seismometer. A mass on a spring in a case on the ground, and its motion relative to the case.

(a) The model: a case fixed to the ground, which moves by x_g = X_g cos(omega t); a mass m hangs in it on a spring k
and a dashpot b; z is the motion of the mass relative to the case. (b) Z/X_g = u^2/sqrt((1 - u^2)^2 + u^2/Q^2)
(@eq:rsn-seismometer) on logarithmic scales, u from 0.1 to 10, for Q = 0.71, 2 and 10. Below resonance Z/X_g goes as
u^2 (dashed), so z measures the acceleration of the ground: 0.243 at u = 0.5 for Q = 0.71. Above it Z/X_g goes to 1,
so z measures the displacement: 0.972 at u = 2 and 0.9995 at u = 5 for Q = 0.71.
"""

import numpy as np
from _m2_02 import dashpot
from _m2_03 import amp

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

QS3 = (0.71, 2, 10)
LU = np.linspace(-1, 1, 801)


def ratio(u, q):
    return u * u * amp(u, q)


assert abs(float(ratio(0.5, 0.71)) - 0.243) < 1e-3 and abs(float(ratio(2, 0.71)) - 0.972) < 1e-3
assert abs(float(ratio(5, 0.71)) - 0.9995) < 1e-4

ALT = ("(a) A drawing of a box standing on the ground, which moves from side to side by x g. Inside, a block of mass"
       " m hangs from the top of the box on a spring and a dashpot side by side; z is the motion of the block in "
       "the box. (b) A graph of z over the ground motion against the drive frequency over the natural frequency, "
       "both on logarithmic scales, from 0.1 to 10 across and from 0.01 to 10 up, for Q equal to 0.71, 2 and 10. "
       "At low frequency all curves rise along a dashed line that goes as the square of the frequency. At high "
       "frequency all curves level off at 1. The curve for Q equal to 10 has a tall peak of 10 at 1; the curve for "
       "0.71 has no peak.")


@figure("m2-03-seismometer", size=(FULL, 2.6), panels=2, share=False, ratios=(0.8, 2.0), alt=ALT)
def seismometer(a, b):
    a.view(-1.0, 1.3, -0.55, 2.0)
    ph.ground(a, -0.95, 1.0, 0.0)
    a.path([(-0.6, 0.0), (-0.6, 1.7), (0.6, 1.7), (0.6, 0.0)], color="ink", width=ph.PART)
    ph.block(a, (0.0, 0.45), 0.6, 0.4, label="m")
    ph.spring(a, (-0.15, 1.7), (-0.15, 0.65), coils=6, width=0.16)
    a.label((-0.27, 1.2), "k", pos="left")
    dashpot(a, (0.17, 0.65), (0.17, 1.7), width=0.16)
    a.label((0.27, 1.2), "b", pos="right")
    a.arrow((-0.6, -0.3), (-0.1, -0.3), color="ink", width=style.VECTOR, label=r"x_\mathrm{g}", pos="below")
    a.segment((0.75, 0.45), (0.95, 0.45), color="muted", width=style.CTRL)
    a.arrow((0.85, 0.45), (0.85, 0.85), color="ink", width=style.VECTOR, label="z", pos="right")
    a.caption = "the model"
    f = ph.Frame(b, (-1, 1), (-2, 1.1), box=(0, 0, 5.6, 3.0))
    f.axes(r"\omega/\omega_0", r"Z/X_\mathrm{g}", xticks=[-1, 0, 1], xticklabels=["0.1", "1", "10"],
           yticks=[-2, -1, 0, 1], yticklabels=["0.01", "0.1", "1", "10"], over=0.2)
    f.curve(lambda x: 2 * x, -1, 0.25, color="muted", width=style.CTRL, dash="dashed")
    b.label(f(-0.62, -1.24), r"u^2", pos="above left", color="mutedtext")
    for i, q in enumerate(QS3):
        col = f"series{i + 1}"
        f.curve((LU, np.log10(ratio(10**LU, q))), color=col)
        yl = 0.85 - 0.22 * i
        b.segment(f(-0.95, yl), f(-0.8, yl), color=col, width=style.CURVE)
        b.label(f(-0.8, yl), rf"Q = {q:g}", pos="right", color=col, gap=3)
    b.text(f(-0.55, -1.75), "acceleration", pos="right", size="small")
    b.text(f(0.45, -0.3), "displacement", pos="center", size="small")
    b.caption = "the motion in the case"
