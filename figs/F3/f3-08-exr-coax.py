"""F3, Chapter 8, fig:ith-exr-coax. The magnetic field of a coaxial cable from Ampere's law (exr:ith-coax).

Panel (a): a cut through the cable, to scale in millimetres. The wire of radius a = 0.50 mm (grey disc, a dot for the
current I = 2.0 A out of the page) and the thin tube of radius b = 2.3 mm (thick grey ring, crossed circles for the
return current into the page). A dashed accent circle of Ampere's law of radius 1.4 mm lies between them, with an arrow
counterclockwise: the way of B for a current out of the page, by the right-hand rule. Panel (b): B (units of 1e-4 T)
against s from 0 to 3.5 mm, with mu_0 = 1.25663706127e-6 N/A^2: B = mu_0 I s/(2 pi a^2) inside the wire (ink), a
straight line up to 8.0e-4 T at s = a; B = mu_0 I/(2 pi s) between the wire and the tube (accent), down to 1.74e-4 T at
s = b; B = 0 outside the tube (ink, on the axis). Thin grey lines at a and b. Dots at s = a, b and a/2 (the last on
the grid line of 4, with no label of its own, as there is no room between the axis and the line at a). Asserted:
B(a) = 8.0e-4 T; B(b) = 1.739e-4 T; B(a/2) = 4.0e-4 T; the two formulas meet at s = a; the circle of radius s holds the
current I s^2/a^2, I and 0, and 2 pi s B = mu_0 times it; the flux per length between a and b, (mu_0 I/2 pi) ln(b/a)
= 6.10e-7 Wb/m (the solution; checked here also by the midpoint rule). Checked for the rest of the solution:
mu_0 I/(2 pi) = 4.0e-7 T m; B(a), B(a/2) and B(b) are 16, 8 and 3.5 times the field of the Earth, 5e-5 T; ln 4.6 =
1.526; the flux divided by I, the part of the inductance per metre from the gap, is about 0.3 uH/m, and the field
inside the wire adds mu_0/(8 pi) = 0.05 uH/m; a single wire with 2.0 A gives 8e-6 T at 5 cm, a sixth of 5e-5 T.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

MU0, I, A, B = 1.25663706127e-6, 2.0, 0.50e-3, 2.3e-3


def bfield(s):
    """The size of B in tesla at the distance s (m) from the axis."""
    if s <= A:
        return MU0 * I * s / (2 * math.pi * A ** 2)
    return MU0 * I / (2 * math.pi * s) if s <= B else 0.0


def enclosed(s):
    return I * s ** 2 / A ** 2 if s <= A else (I if s <= B else 0.0)


assert round(bfield(A), 5) == 8.0e-4 and round(bfield(B), 7) == 1.739e-4 and round(bfield(B), 6) == 1.74e-4
assert round(bfield(A / 2), 5) == 4.0e-4
assert abs(MU0 * I * A / (2 * math.pi * A ** 2) - MU0 * I / (2 * math.pi * A)) < 1e-15
for _s in (0.2e-3, 1.0e-3, 2.0e-3, 3.0e-3):
    assert abs(2 * math.pi * _s * bfield(_s) - MU0 * enclosed(_s)) < 1e-15
FLUX = MU0 * I / (2 * math.pi) * math.log(B / A)
_s = A + (np.arange(20000) + 0.5) * (B - A) / 20000
assert round(FLUX, 9) == 6.10e-7 and abs(sum(bfield(x) for x in _s) * (B - A) / 20000 - FLUX) < 1e-12
assert round(MU0 * I / (2 * math.pi), 8) == 4.0e-7 and round(math.log(B / A), 3) == 1.526
assert [round(bfield(s) / 5e-5, 1) for s in (A, A / 2, B)] == [16.0, 8.0, 3.5]
assert round(FLUX / I * 1e6, 1) == 0.3 and round(MU0 / (8 * math.pi) * 1e6, 2) == 0.05
assert round(MU0 * I / (2 * math.pi * 0.05), 7) == 8e-6 and round(5e-5 / (MU0 * I / (2 * math.pi * 0.05))) == 6

RA = 1.4                                    # the radius of the circle of Ampere's law, mm

ALT = ("Two panels. (a) A cut through a coaxial cable: a grey wire of radius 0.50 millimetres in the middle with a "
       "dot, a current of 2.0 A out of the page, and a thin grey tube of radius 2.3 millimetres with crossed circles, "
       "the current going back into the page. A dashed accent circle between them has an arrow counterclockwise, the "
       "way of the field. (b) A graph of the field B, in units of 10 to the minus 4 tesla, against the distance s "
       "from the axis, 0 to 3.5 millimetres. It rises in a straight line, through 4.0 at 0.25 millimetres, to 8.0 at "
       "the surface of the wire, then falls as one over s, in the accent colour, to 1.74 at the tube, and is zero "
       "outside the tube. Thin vertical lines mark the wire and the tube.")


def polar(r, deg):
    t = math.radians(deg)
    return np.array([r * math.cos(t), r * math.sin(t)])


@figure("f3-08-exr-coax", size=(4.2, 2.35), panels=2, ratios=(1.0, 1.3), share=False, alt=ALT)
def exr_coax(a, b):
    a.circle((0, 0), B * 1e3, color="muted", width=2.6)
    a.circle((0, 0), A * 1e3, color="ink", width=style.CONSTR, fill=tint("ink", 0.75))
    a.point((0, 0), r=1.5)
    for deg in (30, 90, 150, 270, 330):
        p = polar(B * 1e3, deg)
        a.circle(p, 0.2, color="ink", width=style.CONSTR, fill="white")
        for d in (45, 135):
            a.segment(p - polar(0.14, d), p + polar(0.14, d), color="ink", width=style.CONSTR)
    a.circle((0, 0), RA, color="accent", width=style.VECTOR, dash="dashed")
    a.arc((0, 0), RA, 30, 60, color="accent", width=style.CURVE, arrow="->")
    a.label(polar(RA, 45), "\\mathbf{B}", pos="above right", color="accent", gap=2)
    a.segment((0, 0), polar(B * 1e3, 205), color="muted", width=style.CONSTR)
    a.label(polar(1.85, 205), "b", pos="above", gap=2)
    a.segment((0, 0), polar(A * 1e3, -60), color="muted", width=style.CONSTR)
    a.label(polar(A * 1e3, -60), "a", pos="below right", gap=1.5)
    a.text((0, -2.6), "$I = 2.0$ A, out of the page", pos="below", gap=2)
    a.caption = "a cut through the cable"

    g = ph.Frame(b, (0, 3.5), (0, 9), box=(0, 0, 3.6, 2.4))
    g.axes("s", "B", xunit="mm", yunit="10^{-4}\\,T", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5],
           yticks=[0, 2, 4, 6, 8], xticklabels=["0", "0.5", "1", "", "2", "", "3", ""], over=0.25)
    for s, word, y in ((A, "wire", 0.9), (B, "tube", 5.0)):
        b.path([g(s * 1e3, 0), g(s * 1e3, 9)], color="muted", width=style.CONSTR)
        b.text(g(s * 1e3, y), word, pos="right", size="footnotesize", gap=3)
    g.curve(lambda s: 1e4 * bfield(s * 1e-3), 0, A * 1e3, n=2, color="ink", width=style.CURVE)
    g.curve(lambda s: 1e4 * bfield(s * 1e-3), A * 1e3, B * 1e3, n=300)
    g.curve(lambda s: 0.0, B * 1e3, 3.5, n=2, color="ink", width=style.CURVE)
    g.point(A / 2 * 1e3, 1e4 * bfield(A / 2), r=1.9)          # 4.0, on the grid line of the tick 4: no label
    for s, pos in ((A, "right"), (B, "above right")):
        v = 1e4 * bfield(s)
        g.point(s * 1e3, v, color="accent", r=1.9)
        b.label(g(s * 1e3, v), f"{v:.2f}" if s == B else f"{v:.1f}", pos=pos, size="footnotesize", gap=3)
    b.caption = "$B$ against $s$"
