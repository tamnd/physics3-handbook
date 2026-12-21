"""F3, Chapter 7, fig:lsi-wire-circulation. The circulation of the magnetic field round a long straight wire.

(a) The wire comes out of the page at the centre with the current I = 10 A. The field B = mu0 I / (2 pi s) goes round
it; it is drawn on circles of radius s = 2, 4 and 6 cm with arrows of a length proportional to B, and on a loop of
another shape round the wire (dashed). (b) B against s, falling as 1/s, and the product B x 2 pi s, the circulation
round a circle, which is the same at each s: mu0 I = 1.257e-5 T m. At s = 5.0 cm, B = 4.00e-5 T (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MU0, I = 1.25663706127e-6, 10.0


def B(s):
    return MU0 * I / (2 * math.pi * s)


assert round(B(0.05) / 1e-5, 2) == 4.00 and round(MU0 * I / 1e-5, 3) == 1.257
assert all(abs(B(s) * 2 * math.pi * s - MU0 * I) < 1e-20 for s in (0.02, 0.04, 0.06))

ALT = ("(a) A dot in a circle at the centre marks a wire that comes out of the page. Three circles round it, at 2, 4 "
       "and 6 centimetres, carry arrows that go round anticlockwise; the arrows are longest on the inner circle and "
       "shortest on the outer one. A dashed loop of an odd shape also goes round the wire. (b) A graph against s "
       "from 0 to 8 centimetres: the field B falls as one over s, and a dashed level line shows that B times 2 pi s "
       "has the same value at every s.")


@figure("f3-07-wire-circulation", size=(FULL, 2.4), panels=2, ratios=(0.9, 1.1), share=False, alt=ALT)
def wire_circulation(a, b):
    a.view(-7.4, 7.4, -7.4, 7.4)
    for s in (2, 4, 6):
        a.circle((0, 0), s, color="muted", width=style.CONSTR)
        L = 1.7 * B(s / 100) / B(0.02)
        for k in range(6 if s > 2 else 4):
            t = 2 * math.pi * k / (6 if s > 2 else 4) + 0.3 * s
            p = np.array([s * math.cos(t), s * math.sin(t)])
            d = L * np.array([-math.sin(t), math.cos(t)])
            a.path([p - d / 2, p + d / 2], color="accent", width=style.VECTOR, arrow="->")
        a.label((s * math.cos(-0.35), s * math.sin(-0.35)), rf"{s}\,\mathrm{{cm}}", pos="right", size="footnotesize",
                halo=True, gap=1)
    odd = np.array([((5 + 1.3 * math.cos(3 * t)) * math.cos(t), (5 + 1.3 * math.cos(3 * t)) * 0.8 * math.sin(t))
                    for t in np.linspace(0, 2 * math.pi, 181)])
    a.path(odd, color="ink", width=style.CTRL, dash="dashed")
    a.circle((0, 0), 0.55, color="ink", width=style.VECTOR, fill="white")
    a.point((0, 0), color="ink", r=1.2)
    a.label((0.4, 0.4), "I", pos="above right", gap=1)
    a.caption = "the field round a wire"

    f = ph.Frame(b, (0, 8), (0, 14), box=(0, 0, 2.7, 2.0))
    f.axes("s", "", "cm", "", xticks=[0, 2, 4, 6, 8], yticks=[0, 4, 8, 12])
    f.curve(lambda s: B(s / 100) / 1e-5, 1.6, 8.0, color="accent", width=style.CURVE)
    f.curve(lambda s: MU0 * I / 1e-6, 0.0, 8.0, color="ink", width=style.VECTOR, dash="dashed")
    b.label(f(2.2, 9.5), r"B\ (10^{-5}\,\mathrm{T})", pos="right", color="accent", size="footnotesize")
    b.label(f(4.0, MU0 * I / 1e-6), r"2\pi s B\ (10^{-6}\,\mathrm{T\,m})", pos="above", size="footnotesize")
    b.caption = "the field and its circulation"
