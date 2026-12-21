"""E1, Chapter 5, fig:cap-energy-density. (a) Two parallel plates, +Q above and -Q below, with a uniform field E
(arrows down) and a uniform tint between them: the energy per volume u_E = eps0 E^2/2 is the same at each point.
(b) The thin coaxial cable of ex:cap-coax, a = 0.45 mm and b = 1.47 mm. Solid: u_E(r)/u_E(a) = (a/r)^2, from 1 at
the wire to (0.45/1.47)^2 = 0.094 at the tube. Dashed: the part of the energy inside the radius r,
ln(r/a)/ln(b/a), from 0 to 1; it is 1/2 at r = sqrt(ab) = 0.813 mm."""

import math

from phb.figlib import FULL, figure, tint
from phb.figlib import physics as ph

ALT = ("Two parts. Left: two horizontal plates, plus Q above and minus Q below, with field arrows pointing down "
       "and an even tint between them, labelled u E equals one half epsilon zero E squared. Right: a graph against "
       "the radius r in millimetres, from the wire at 0.45 to the tube at 1.47. A solid curve falls from 1 at the "
       "wire to 0.09 at the tube. A dashed curve rises from 0 to 1, and passes one half at 0.81 millimetres.")

A, B = 0.45, 1.47           # mm, the thin cable of ex:cap-coax
RM = math.sqrt(A * B)       # 0.813 mm


@figure("e1-05-energy-density", size=(FULL, 2.1), alt=ALT)
def energy_density(c):
    # (a) plates
    x0, x1, yt, yb = 0.0, 2.6, 2.0, 0.6
    c.polygon([(x0, yb), (x1, yb), (x1, yt), (x0, yt)], fill=tint("accent", 0.82), color=None)
    c.segment((x0, yt), (x1, yt), color="accent", width=2.4)
    c.segment((x0, yb), (x1, yb), color="ink", width=2.4)
    c.label((x1, yt), "+Q", pos="right", color="accent")
    c.label((x1, yb), "-Q", pos="right")
    for x in (0.35, 0.95, 1.65, 2.25):
        c.arrow((x, yt - 0.12), (x, yb + 0.12), width=0.6)
    c.label((1.3, (yt + yb) / 2), r"u_E = \frac{1}{2}\varepsilon_0E^2", pos="center", halo=True)
    c.text((-0.3, 2.45), "(a)", pos="right")
    # (b) coaxial cable
    f = ph.Frame(c, (0, 1.6), (0, 1.1), box=(4.2, 0.3, 8.6, 2.5))
    f.axes("r", "", xunit="mm", xticks=[0, A, RM, B], xticklabels=["0", "0.45", "0.81", "1.47"],
           yticks=[0, 0.5, 1], yticklabels=["0", "0.5", "1"], grid=False)
    for x in (A, B):
        c.path([f(x, 0), f(x, 1.05)], color="muted", width=0.5)
    c.text(f(A, 1.05), "wire", pos="above")
    c.text(f(B, 1.05), "tube", pos="above")
    f.curve(lambda r: (A / r) ** 2, A, B, color="accent")
    c.label(f(1.0, (A / 1.0) ** 2), r"u_E(r)/u_E(a)", pos="above right", color="accent")
    f.curve(lambda r: math.log(r / A) / math.log(B / A), A, B, color="ink", width=0.8, dash="dashed")
    c.text(f(1.2, math.log(1.2 / A) / math.log(B / A)), "part inside $r$", pos="above left")
    c.path([f(RM, 0), f(RM, 0.5), f(0, 0.5)], color="muted", width=0.4, dash="dotted")
    f.point(RM, 0.5)
    f.point(B, (A / B) ** 2, color="accent")
    c.label(f(B, (A / B) ** 2), "0.09", pos="right", color="accent")
    c.text((3.4, 2.45), "(b)", pos="right")
