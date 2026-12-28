"""Q1, Chapter 13, fig:sch-phase-turn. The lowest state of a box, Psi = psi_1(x) exp(-i E_1 t/hbar), at t = 0, T/8
and T/4 with T = h/E_1, drawn with psi_1 scaled to the height 1: the real part sin(pi u) cos(2 pi t/T) (solid), the
imaginary part -sin(pi u) sin(2 pi t/T) (dashed) and |Psi| = sin(pi u) (dotted). The program checks that the sum of
the squares of the two parts is the same at the three times.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three panels side by side, labelled t equals 0, T over 8 and T over 4. Each shows a graph against x from 0 to "
       "L. A solid hump is the real part of Psi and a dashed hump the imaginary part; a thin dotted hump on top is the "
       "absolute value of Psi. In the first panel the solid hump is full height and the dashed one is flat at zero. In "
       "the second both humps are at 0.71 of full height, the dashed one below the axis. In the third the solid one "
       "is flat at zero and the dashed one is a full hump below the axis. The dotted hump is the same in all three "
       "panels.")

TIMES = ((0.0, "t = 0"), (1 / 8, "t = T/8"), (1 / 4, "t = T/4"))
for f, _ in TIMES:
    for u in (0.1, 0.3, 0.5):
        re_, im_ = math.sin(math.pi * u) * math.cos(2 * math.pi * f), -math.sin(math.pi * u) * math.sin(2 * math.pi * f)
        assert abs(re_ * re_ + im_ * im_ - math.sin(math.pi * u) ** 2) < 1e-12
assert round(math.cos(math.pi / 4), 2) == 0.71


@figure("q1-13-phase-turn", size=(FULL, 1.75), panels=3, share=False, alt=ALT)
def phase_turn(*panels):
    for c, (f, cap) in zip(panels, TIMES, strict=True):
        g = ph.Frame(c, (0, 1), (-1.2, 1.2), box=(0, 0, 1.6, 1.5))
        g.axes("x", "", xticks=(0, 1), yticks=(), xticklabels=("", "L"), grid=False, xat=0)
        c.label(g(0, 0), "0", pos="below left", size="footnotesize", gap=2.6)
        cs, sn = math.cos(2 * math.pi * f), math.sin(2 * math.pi * f)
        g.curve(lambda u: math.sin(math.pi * u), 0, 1, color="muted", width=style.CTRL, dash="dotted", n=200)
        g.curve(lambda u, cs=cs: cs * math.sin(math.pi * u), 0, 1, color="accent", width=style.CURVE, n=200)
        g.curve(lambda u, sn=sn: -sn * math.sin(math.pi * u), 0, 1, color="ink", width=style.VECTOR, dash="dashed",
                n=200)
        if f == 0.0:
            c.label(g(0.5, 1.0), r"|\Psi|", pos="above", size="footnotesize")
        if f == 1 / 8:
            c.label(g(0.8, cs * math.sin(0.8 * math.pi)), r"\mathrm{Re}\,\Psi", pos="above right", size="footnotesize")
            c.label(g(0.8, -sn * math.sin(0.8 * math.pi)), r"\mathrm{Im}\,\Psi", pos="below right",
                    size="footnotesize")
        c.caption = f"${cap}$"
