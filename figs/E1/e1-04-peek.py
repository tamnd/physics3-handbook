"""E1, Chapter 4, fig:pot-peek. The field and the voltage at which a small sphere in air keeps a corona.

Peek's law for spheres as the text gives it [riba2018]: E_c = 2.97e6 V/m (1 + 0.485/sqrt(r/cm)), fitted for radii
from 1.5 mm to 12 mm. At 1.5 mm it gives 6.69e6 V/m, more than twice E_b = 3e6 V/m. Carried down to 0.1 mm it gives
1.74e7 V/m, 5.8 times E_b. (a) E_c against r on a log scale, solid in the measured range and dashed below it, with
E_b. (b) The voltage of a lone sphere at that surface field, V = E r (eq:pot-sphere-limit with E_c in place of E_b):
at 0.1 mm, E_c r = 1.74 kV against E_b r = 300 V; at 12 mm, 51 kV against 36 kV.
"""

import math

from _e1_04 import EB

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def e_c(r_mm):
    return 2.97e6 * (1 + 0.485 / math.sqrt(r_mm / 10))


R_LO, R_HI, R_NEEDLE = 1.5, 12.0, 0.1
assert round(e_c(R_LO) / 1e6, 2) == 6.69 and e_c(R_LO) > 2 * EB
assert round(e_c(R_NEEDLE) / 1e7, 1) == 1.7 and round(e_c(R_NEEDLE) / EB, 1) == 5.8
assert round(e_c(R_NEEDLE) * R_NEEDLE * 1e-3 / 1e3, 1) == 1.7 and round(EB * R_NEEDLE * 1e-3) == 300
assert round(e_c(R_HI) * R_HI * 1e-3 / 1e3) == 51 and round(EB * R_HI * 1e-3 / 1e3) == 36

ALT = ("Two graphs against the radius of a sphere on a logarithmic scale, from 0.1 to 20 millimetres. The first is "
       "the surface field for a corona, in millions of volts per metre: a solid curve from 1.5 to 12 millimetres, "
       "6.7 at 1.5 millimetres and falling slowly toward the dashed level line of the breakdown field, 3, and a "
       "dashed continuation that rises to 17 at 0.1 millimetre. The second is the voltage of a lone sphere, on a "
       "logarithmic scale from 100 volts to 100 kilovolts: the corona curve lies above the straight line of the "
       "breakdown field times the radius, 1.7 kilovolts against 300 volts at 0.1 millimetre.")

XT = [-1, math.log10(0.3), 0, math.log10(3), 1]
XL = ["0.1", "0.3", "1", "3", "10"]


def segments(fr, f, lo, hi, solid_lo, solid_hi, n=200):
    """The curve of f(r) over log10 r: solid from solid_lo to solid_hi, dashed elsewhere."""
    lg = math.log10
    fr.curve(lambda x: f(10 ** x), lg(lo), lg(solid_lo), color="accent", dash="dashed", n=n)
    fr.curve(lambda x: f(10 ** x), lg(solid_lo), lg(solid_hi), color="accent", n=n)
    if hi > solid_hi:
        fr.curve(lambda x: f(10 ** x), lg(solid_hi), lg(hi), color="accent", dash="dashed", n=n)


@figure("e1-04-peek", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def peek(a, b):
    lg = math.log10
    f = ph.Frame(a, (-1, lg(20)), (0, 20), box=(0, 0, 3.0, 2.3))
    f.axes("r", "E", "mm", r"10^6\ \mathrm{V/m}", xticks=XT, xticklabels=XL, yticks=[0, 5, 10, 15, 20])
    a.path([f(-1, 3), f(lg(20), 3)], color="ink", width=style.CTRL, dash="dashed")
    a.label(f(lg(20), 3), r"E_\mathrm{b}", pos="below left", size="footnotesize")
    segments(f, lambda r: e_c(r) / 1e6, R_NEEDLE, 20, R_LO, R_HI)
    for r in (R_NEEDLE, R_LO):
        f.point(lg(r), e_c(r) / 1e6, color="accent")
    a.label(f(-1, e_c(R_NEEDLE) / 1e6), r"17", pos="right", color="accent", size="footnotesize")
    a.label(f(lg(R_LO), e_c(R_LO) / 1e6), r"6.7", pos="above right", color="accent", size="footnotesize")
    a.text(f(lg(4.2), e_c(4.2) / 1e6), "measured", pos="above right", gap=2, size="footnotesize")
    a.caption = r"the field $E_\mathrm{c}$ for a corona"

    g = ph.Frame(b, (-1, lg(20)), (2, 5), box=(0, 0, 3.0, 2.3))
    g.axes("r", "V", "mm", "V", xticks=XT, xticklabels=XL, yticks=[2, 3, 4, 5],
           yticklabels=["10^{2}", "10^{3}", "10^{4}", "10^{5}"])
    g.curve(lambda x: lg(EB * 10 ** x * 1e-3), -1, lg(20), color="ink", dash="dashed", n=20)
    segments(g, lambda r: lg(e_c(r) * r * 1e-3), R_NEEDLE, 20, R_LO, R_HI)
    g.point(-1, lg(e_c(R_NEEDLE) * R_NEEDLE * 1e-3), color="accent")
    g.point(-1, lg(EB * R_NEEDLE * 1e-3), color="ink")
    tip = (lg(0.18), lg(7e3))                                     # a free place above the corona curve
    b.path([g(-1, lg(e_c(R_NEEDLE) * R_NEEDLE * 1e-3)), g(*tip)], color="accent", width=style.CONSTR)
    b.label(g(*tip), r"1.7\ \mathrm{kV}", pos="above", color="accent", gap=1, size="footnotesize")
    b.label(g(-1, lg(300)), r"300\ \mathrm{V}", pos="below right", size="footnotesize")
    b.label(g(lg(8), lg(EB * 8e-3)), r"E_\mathrm{b}r", pos="below right", size="footnotesize")
    b.label(g(lg(4), lg(e_c(4) * 4e-3)), r"E_\mathrm{c}r", pos="above left", color="accent", size="footnotesize")
    b.caption = "the voltage of a lone sphere"
