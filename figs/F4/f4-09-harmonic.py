"""F4, Chapter 9, fig:lgd-harmonic. The real spherical harmonic l = 3, m = 2 of eq:lgd-general.

(a) S_3^2(cos theta) cos(2 phi) on the unit sphere in the orthographic view from latitude 20 degrees and east
longitude 15 degrees, by harmonic() of _f4_09b: the patches where it is positive are filled with a tint of accent,
the negative ones with grey, and the nodal lines are thin ink lines, the equator and the two great circles through
the poles at phi = 45 and 135 degrees. The rim is an ink circle. (b) The factor in latitude, the Schmidt function
S_3^2 = (1/60)^(1/2) P_3^2 = 1.936 sin^2(theta) cos(theta) of eq:lgd-schmidt (asserted against schmidt() of _f4_09),
against theta from 0 to 180 degrees: zero at both poles and at 90 degrees, largest 0.745 at cos(theta) = 3^(-1/2)
(asserted). The still of the moving figure lgd-harmonics at its start.
"""

import math

import numpy as np
from _f4_09 import schmidt
from _f4_09b import harmonic

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

L, M = 3, 2
TH = np.linspace(0, math.pi, 721)
S32 = schmidt(L, TH)[0][L][M]
assert np.max(np.abs(S32 - math.sqrt(1 / 60) * 15 * np.sin(TH) ** 2 * np.cos(TH))) < 1e-12
assert round(math.sqrt(1 / 60) * 15, 3) == 1.936 and round(float(S32.max()), 3) == 0.745
PATCHES, LINES = harmonic(L, M)
POS, NEG = tint("accent", 0.45), tint("ink", 0.7)

ALT = ("(a) A sphere seen from a little above its equator, divided into eight patches by the equator and by two great "
       "circles through the poles; the patches are highlighted and grey by turns, like a beach ball of four panels "
       "cut also round its middle. (b) A curve against theta from 0 to 180 degrees: it starts at zero at the north "
       "pole, rises to 0.745, falls through zero at 90 degrees to -0.745 and returns to zero at the south pole.")


def sphere(c, f, patches, lines):
    for sign, poly in patches:
        shade = POS if sign > 0 else NEG
        c.path([f(x, y) for x, y in poly], color=shade, width=style.CONSTR, closed=True, fill=shade, layer=1)
    for line in lines:
        c.path([f(x, y) for x, y in line], color="ink", width=style.CTRL)
    t = np.linspace(0, 2 * math.pi, 241)
    c.path([f(math.cos(a), math.sin(a)) for a in t], color="ink", width=style.VECTOR, closed=True)


@figure("f4-09-harmonic", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def harmonic_fig(a, b):
    f = ph.Frame(a, (-1.1, 1.1), (-1.1, 1.1), box=(0, 0, 1.6, 1.6))
    sphere(a, f, PATCHES, LINES)
    a.caption = "on the sphere"

    g = ph.Frame(b, (0, 180), (-1, 1), box=(0, 0, 2.0, 1.6))
    g.axes("\\theta", "S_3^2", "{}^\\circ", "", xticks=[0, 90, 180], yticks=[-0.5, 0, 0.5], grid=False, xat=-1)
    b.path([g(0, 0), g(180, 0)], color="light", width=style.GRID)
    g.curve((np.degrees(TH), S32), color="accent", width=style.CURVE)
    for x in (0, 90, 180):
        b.point(g(x, 0), color="ink", r=1.5)
    b.caption = "the factor in latitude"
