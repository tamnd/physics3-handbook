"""F2, Chapter 6, fig:prp-sphere (ex:prp-sphere). Why the volume of a ball has three times the relative uncertainty
of its diameter.

(a) A ball of diameter D inside a shell of thickness delta/2, not to scale, so that the outer diameter is D + delta.
The volume of the shell is its area pi D^2 times its thickness, pi D^2 delta/2, which is 3 delta/D of the volume
pi D^3/6. (b) The relative standard uncertainties of D = 25.40 mm with u(D) = 0.02 mm, 0.079 percent, and of V,
0.236 percent, as horizontal bars. The asserts check the printed percentages and the shell.
"""

import math

import numpy as np

from _f2_06 import D_BALL, PI, U_DBALL, U_VBALL, V_BALL

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

RD, RV = 100 * U_DBALL / D_BALL, 100 * U_VBALL / V_BALL
assert f"{RD:.3f}" == "0.079" and f"{RV:.3f}" == "0.236" and abs(RV - 3 * RD) < 1e-12
# the shell of thickness delta/2 on a ball of diameter D: to first order pi D^2 delta/2 = (3 delta/D) V
_dl = 2 * U_DBALL
_shell = PI * (D_BALL + _dl) ** 3 / 6 - V_BALL
assert abs(_shell - PI * D_BALL ** 2 * _dl / 2) / _shell < 0.01 and abs(PI * D_BALL ** 2 * _dl / 2 / V_BALL
                                                                        - 3 * _dl / D_BALL) < 1e-12

ALT = ("Two panels. (a) A disc labelled with its diameter D inside a shaded ring, the shell, whose thickness is "
       "labelled delta over 2 and whose outer diameter is labelled D + delta. Below: the shell is pi D squared "
       "times delta over 2, which is 3 delta over D times V. (b) Two horizontal bars of relative standard "
       "uncertainty in percent: D, 0.079, and V, 0.236, three times as long.")

R, W = 1.0, 0.22   # the radius of the ball and the thickness of the shell in the drawing, not to scale


@figure("f2-06-sphere", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1.1), alt=ALT)
def sphere(a, b):
    t = np.linspace(0, 2 * math.pi, 181)
    outer = [((R + W) * math.cos(x), (R + W) * math.sin(x)) for x in t]
    inner = [(R * math.cos(x), R * math.sin(x)) for x in t[::-1]]
    a.path(outer + inner, color=None, closed=True, fill=tint("accent", 0.6))
    a.circle((0, 0), R + W, color="accent", width=style.VECTOR)
    a.circle((0, 0), R, color="ink", width=style.CURVE, fill=tint("muted", 0.85))
    a.arrow((-R, 0), (R, 0), both=True, color="ink", width=style.VECTOR)
    a.label((0, 0), "D", pos="above", gap=3)
    c45 = math.sqrt(0.5)
    a.arrow((R * c45, R * c45), ((R + W) * c45, (R + W) * c45), both=True, color="ink", width=style.CTRL)
    a.segment(((R + W) * c45, (R + W) * c45), (1.0, 1.0), color="ink", width=style.CTRL)
    a.label((1.0, 1.0), r"\delta/2", pos="above right", gap=1)   # outside the shell, on a leader
    ph.dimension(a, (-R - W, 0), (R + W, 0), r"D + \delta", offset=-(R + W + 0.25))
    a.label((0, -R - W - 0.75), r"\pi D^2 \times \delta/2 = (3\delta/D)\,V", pos="below", gap=0)
    a.caption = "the ball and a shell"

    f = ph.Frame(b, (0, 0.25), (0, 2), box=(0, 0, 1.9, 1.2))
    f.axes("", "", "", "", xticks=(0, 0.1, 0.2), yticks=[], grid=False, over=0.12)
    b.label(f(0.125, 0) + (0, -0.32), r"u_\mathrm{r}\;(\%)", pos="below", gap=0)
    for y, v, name, col in ((1.4, RD, "D", "muted"), (0.6, RV, "V", "accent")):
        b.polygon([f(0, y - 0.25), f(v, y - 0.25), f(v, y + 0.25), f(0, y + 0.25)], color=col, width=style.CTRL,
                  fill=tint(col, 0.55))
        b.label(f(0, y), name, pos="left", gap=4)
        b.label(f(v, y), f"{v:.3f}", pos="right", gap=3)
    b.caption = "the relative uncertainties"
