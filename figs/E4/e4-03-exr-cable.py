"""E4, Chapter 3, fig:fim-exr-cable. A cable with two layers of insulation: its cross-section, and the field in it.

The wire has the radius a = 1 mm, the inner layer eps_r = 4 out to c = 2 mm, the outer layer eps_r = 2 out to the tube
at b = 5 mm. D = lambda/(2 pi r) in both layers, so E = lambda/(2 pi eps0 eps_r r). The voltage is
(lambda/2 pi eps0)(ln(c/a)/4 + ln(b/c)/2) = 0.63143 lambda/(2 pi eps0); at 10 kV, lambda/(2 pi eps0) = 10 kV/0.63143
= 15.84 kV. The field peaks at r = a in the inner layer and at r = c in the outer one, and since 4a = 2c the two peaks
are equal, 3.96 MV/m. A cable of one layer, of any eps_r, has E = V/(r ln(b/a)), 6.21 MV/m at the wire. Asserted, with
C/l = 2 pi eps0/0.63143 = 88.1 pF/m (sol:exr:fim-cable).
(a) The cross-section to scale (1 mm = 1 unit): the wire, the two layers (two tints), and the tube, 0.6 mm thick.
(b) E against r from 0 to 5.5 mm: the two layers (accent, solid), with its jump at r = c drawn dotted, and one layer
(ink, dashed); thin lines mark r = a, c and b.
"""

import math

from _e4_03a import EPS0
from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

A, C, B = 1e-3, 2e-3, 5e-3
V = 10e3
G = math.log(C / A) / 4 + math.log(B / C) / 2
LAM = V / G                      # lambda / (2 pi eps0), in volts
assert abs(G - 0.63143) < 0.000005


def two(r):
    return LAM / ((4 if r < C else 2) * r)


def one(r):
    return V / (r * math.log(B / A))


assert abs(two(A) - 3.96e6) < 0.005e6 and abs(two(C * 1.000001) - 3.96e6) < 0.005e6
assert abs(two(A) - two(C * 1.000001)) < 10
assert abs(one(A) - 6.21e6) < 0.005e6
assert abs(2 * math.pi * EPS0 / G - 88.1e-12) < 0.05e-12

ALT = ("(a) The cross-section of a cable, to scale: a small dark wire at the centre, a darker ring of insulation "
       "with relative permittivity 4 out to twice the radius of the wire, a lighter ring with relative "
       "permittivity 2 out to five times that radius, and a thin metal tube round it; a line from the centre marks "
       "the radii a, c and b. (b) The field against the distance r from the axis, from 0 to 5.5 millimetres. The "
       "solid accent curve for the two layers falls from 3.96 megavolts per metre at the wire to half that at c, "
       "jumps back up to 3.96 there, and falls again to 1.58 at the tube. The dashed curve for a single layer "
       "starts higher, at 6.21 megavolts per metre at the wire, stays above the solid curve in the inner layer and "
       "lies below it in the outer layer.")


@figure("e4-03-exr-cable", size=(4.75, 2.05), panels=2, share=False, ratios=(1.75, 3.0), alt=ALT)
def cable(a, b):
    a.view(-6.4, 6.4, -6.9, 6.4)
    a.circle((0, 0), 5.6, color="ink", width=style.VECTOR, fill=tint("ink", 0.5))
    a.circle((0, 0), 5.0, color="ink", width=style.CTRL, fill=tint("muted", 0.9))
    a.circle((0, 0), 2.0, color="ink", width=style.CTRL, fill=tint("muted", 0.62))
    a.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill=tint("ink", 0.25))
    a.segment((0, 0), (5.0, 0), color="ink", width=style.CTRL)
    for r, name in ((1.0, "a"), (2.0, "c"), (5.0, "b")):
        a.tick((r, 0), (0, 1), length=4)
        a.label((r, 0), name, pos="below", size="footnotesize", halo=True)
    a.label((0, 3.5), "\\varepsilon_\\mathrm{r} = 2", pos="center", size="footnotesize")
    a.segment((-1.06, -1.06), (-3.6, -6.0), color="ink", width=style.CONSTR)
    a.label((-3.6, -6.0), "\\varepsilon_\\mathrm{r} = 4", pos="below", size="footnotesize")
    a.text((2.6, -5.75), "tube", pos="below", size="footnotesize")
    a.caption = "cross-section"

    f = ph.Frame(b, (0.0, 5.5), (0.0, 7.0), box=(0, 0, 3.0, 2.0))
    f.axes("r", "E", "mm", "MV/m", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 2, 4, 6], grid=False)
    for r in (1.0, 2.0, 5.0):
        b.segment(f(r, 0), f(r, 7.0), color="light", width=style.GRID)
    f.curve(lambda r: two(r * 1e-3 * 0.999999) / 1e6, 1.0, 2.0, color="accent")
    f.curve(lambda r: two(r * 1e-3 * 1.000001) / 1e6, 2.0, 5.0, color="accent")
    b.segment(f(2.0, two(C * 0.999999) / 1e6), f(2.0, two(C * 1.000001) / 1e6), color="accent",
              width=style.CTRL, dash="dotted")
    f.curve(lambda r: one(r * 1e-3) / 1e6, 1.0, 5.0, color="ink", width=style.VECTOR, dash="dashed")
    f.point(1.0, two(A) / 1e6, color="accent", r=1.9)
    f.point(2.0, two(C * 1.000001) / 1e6, color="accent", r=1.9)
    b.label(f(2.0, two(C * 1.000001) / 1e6), "3.96", pos="above right", size="footnotesize", color="accent")
    b.label(f(1.0, two(A) / 1e6), "3.96", pos="left", size="footnotesize", color="accent")
    b.label(f(1.0, one(A) / 1e6), "6.21", pos="left", size="footnotesize")
    b.text(f(3.6, two(3.6e-3) / 1e6), "two layers", pos="above right", size="footnotesize", color="accent")
    b.text(f(4.0, one(4.0e-3) / 1e6), "one layer", pos="below", size="footnotesize")
    b.caption = "the field at 10 kV"
