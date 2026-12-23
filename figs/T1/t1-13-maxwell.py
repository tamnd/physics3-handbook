"""T1, Chapter 13, fig:rgs-maxwell. The Maxwell construction for carbon dioxide at 280 K in the van der Waals equation.

(a) The isotherm with the level line at 5.26 MPa from 81.1 to 267.2 cm3/mol; the two areas between them are equal.
(b) The Helmholtz energy F = -RT ln(V - b) - a/V of one mole with the straight term p1 (V - V_g) + F(V_g) at the
pressure p1 = 4.9 MPa taken away, so that the hump can be seen. Taking a straight term away moves no point of touch.
The dashed line is the common tangent. Asserted: the two areas agree to a part in ten thousand.
"""

from _t1_13 import A_CO2, B_CO2, PC, TC, VC, equal_areas, free, pvdw

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

T = 280.0
PS, VL, VG = equal_areas(T / TC)
PS, VL, VG = PS * PC, VL * VC, VG * VC      # MPa, cm3/mol
P1 = 4.9


def p(v):
    return pvdw(T, v * 1e-6, A_CO2, B_CO2) / 1e6


def fr(v):
    """F in J/mol, less the straight term."""
    return free(T, v * 1e-6, A_CO2, B_CO2) - free(T, VG * 1e-6, A_CO2, B_CO2) + P1 * (v - VG)


N = 4000
XS = [VL + (VG - VL) * (k + 0.5) / N for k in range(N)]
UP = sum(max(p(x) - PS, 0) for x in XS)
DOWN = sum(max(PS - p(x), 0) for x in XS)
assert abs(UP / DOWN - 1) < 1e-4
MID = next(x for x in XS if x > 100 and p(x) > PS)
assert abs(fr(VL) - (PS - P1) * (VG - VL)) < 0.1

ALT = ("(a) The isotherm of carbon dioxide at 280 kelvin from the van der Waals equation, the pressure in bar against "
       "the molar volume. It falls steeply, has a minimum of 42 bar near 98, rises to a maximum of 59 bar near 185 "
       "and falls slowly. A level line at 52.6 bar runs from 81 to 267 cubic centimetres. The area under the line at "
       "the left and the area above it at the right are shaded and equal. (b) The Helmholtz energy, less a "
       "straight term, against the volume. The curve has two valleys with a hump between them. A dashed straight "
       "line touches it at 81 and at 267 from below.")


@figure("t1-13-maxwell", size=(FULL, 2.7), panels=2, alt=ALT)
def maxwell(a, b):
    f = ph.Frame(a, (50, 350), (35, 75), box=(0, 0, 2.0, 1.95))
    f.axes(r"V_\mathrm{m}", "p", r"\mathrm{cm^3/mol}", r"\mathrm{bar}", xticks=[100, 200, 300], yticks=[40, 50, 60, 70],
           over=0.12)
    for x0, x1, col in ((VL, MID, "series1"), (MID, VG, "series2")):
        xs = [x0 + (x1 - x0) * k / 60 for k in range(61)]
        a.polygon([f(x, 10 * p(x)) for x in xs] + [f(x1, 10 * PS), f(x0, 10 * PS)], fill=tint(col, 0.7), color=None)
    x0 = next(50 + 0.1 * k for k in range(400) if 10 * p(50 + 0.1 * k) < 75)
    f.curve(lambda v: 10 * p(v), x0, 350, color="series5")
    a.path([f(VL, 10 * PS), f(VG, 10 * PS)], color="ink", width=style.VECTOR)
    f.point(VL, 10 * PS, color="ink", r=1.9)
    f.point(VG, 10 * PS, color="ink", r=1.9)
    a.label(f(VL, 10 * PS), r"V_\mathrm{l}", pos="below left", gap=2)
    a.label(f(VG, 10 * PS), r"V_\mathrm{g}", pos="above right", gap=2)
    a.label(f(350, 10 * PS), r"p_\mathrm{s}", pos="right", gap=2)
    a.path([f(VG, 10 * PS), f(350, 10 * PS)], color="muted", width=style.CONSTR, dash="dashed")
    a.caption = "equal areas"
    g = ph.Frame(b, (50, 350), (-20, 180), box=(0, 0, 2.0, 1.95))
    g.axes(r"V_\mathrm{m}", "F", r"\mathrm{cm^3/mol}", r"\mathrm{J/mol}", xticks=[100, 200, 300],
           yticks=[0, 50, 100, 150], over=0.12)
    x0 = next(50 + 0.1 * k for k in range(400) if fr(50 + 0.1 * k) < 180)
    g.curve(fr, x0, 350, color="series5")
    s = P1 - PS
    b.path([g(VL - 20, fr(VL) - 20 * s), g(VG + 45, 45 * s)], color="ink", width=style.VECTOR, dash="dashed")
    g.point(VL, fr(VL), color="ink", r=1.9)
    g.point(VG, 0, color="ink", r=1.9)
    b.text(g(VL, fr(VL)), "liquid", pos="below", gap=6)
    b.text(g(VG, 0), "gas", pos="above right", gap=4)
    b.caption = "one straight line below"
