"""T1, Chapter 12, fig:phs-height. The boiling point of water against the height, at the pressure of the standard
atmosphere.

isa(z) of _t1_12 is the pressure of the lowest layer of the standard atmosphere [@ussa1976]. (a) The boiling point
tb(isa(z)) from the rows of data/T1/nist-webbook-fluids/extract/water-saturation.csv, from 0 to 9 km, with the five
places of fig:phs-opening as dots, and an open circle at the top of Everest for the pressure measured there in 1981,
33.7 kPa [@west1983]. (b) The error of the two integrated forms against the data, in kelvins: eq:bol-cc-boiling with
L0 = 2256.4 kJ/kg, dashed, and eq:phs-cc-linear with lam = -2.65 kJ/(kg K), solid. Asserted: the boiling points of
the five places, 99.94, 94.98, 89.50, 87.84 and 70.22 °C, and at 33.7 kPa, 71.79 °C; the errors on Everest, -0.79 K
and -0.29 K.
"""

from _t1_12 import P_EVEREST, PLACES, isa, tb, tb_const, tb_lin

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TB = [tb(isa(z)) - 273.15 for _, z in PLACES]
assert [round(t, 2) for t in TB] == [99.94, 94.98, 89.50, 87.84, 70.22]
T_MEAS = tb(P_EVEREST) - 273.15
assert round(T_MEAS, 2) == 71.79
P_TOP = isa(8849.0)
assert round(tb_const(P_TOP) - tb(P_TOP), 2) == -0.79 and round(tb_lin(P_TOP) - tb(P_TOP), 2) == -0.29

ZS = [0.1 * k for k in range(91)]

ALT = ("Two graphs against the height in kilometres, from 0 to 9. (a) The boiling point of water in degrees "
       "Celsius. It falls almost straight, a little faster near the top, from 100.0 at the sea to 69.7 at 9 "
       "kilometres. Dots mark Hanoi, 99.9 degrees; Đà Lạt, 95.0; Fansipan, 89.5; La Paz, 87.8; and Everest, 70.2. "
       "An open circle above the dot of Everest marks 71.8 degrees, the boiling point at the pressure measured on "
       "the top in 1981. (b) The error of each integrated form in kelvins. Both start at zero at the sea and fall "
       "below zero. The dashed line, with a constant latent heat, reaches minus 0.8 at 9 kilometres; the solid "
       "line, with a latent heat that changes, reaches minus 0.3.")


@figure("t1-12-height", size=(FULL, 2.3), panels=2, alt=ALT)
def height(a, b):
    f = ph.Frame(a, (0, 9), (65, 106), box=(0, 0, 2.0, 1.6))
    f.axes("z", r"T_\mathrm{b}", r"\mathrm{km}", r"^\circ\mathrm{C}", xticks=[0, 3, 6, 9],
           yticks=[70, 80, 90, 100], grid=True, over=0.12)
    f.curve((ZS, [tb(isa(1e3 * z)) - 273.15 for z in ZS]), color="series1")
    for (name, z), t in zip(PLACES, TB):
        f.point(z / 1e3, t, color="series5", r=1.9)
    for k, pos in ((0, "above right"), (1, "above right"), (2, "above right"), (3, "below left"), (4, "left")):
        a.text(f(PLACES[k][1] / 1e3, TB[k]), PLACES[k][0], pos=pos, gap=3)
    f.point(8.849, T_MEAS, color="series5", r=1.9, hollow=True)
    a.caption = "boiling point"
    g = ph.Frame(b, (0, 9), (-1.0, 0.2), box=(0, 0, 2.0, 1.6))
    g.axes("z", r"\delta T_\mathrm{b}", r"\mathrm{km}", r"\mathrm{K}", xticks=[0, 3, 6, 9],
           yticks=[-1.0, -0.8, -0.6, -0.4, -0.2, 0], grid=True, over=0.12)
    b.path([g(0, 0), g(9, 0)], color="ink", width=style.CONSTR)
    g.curve((ZS, [tb_const(isa(1e3 * z)) - tb(isa(1e3 * z)) for z in ZS]), color="series5", dash="dashed")
    g.curve((ZS, [tb_lin(isa(1e3 * z)) - tb(isa(1e3 * z)) for z in ZS]), color="series1")
    b.label(g(7.0, tb_const(isa(7e3)) - tb(isa(7e3))), r"L_0", pos="below left", gap=3, color="series5")
    b.label(g(7.0, tb_lin(isa(7e3)) - tb(isa(7e3))), r"\lambda", pos="above right", gap=3, color="series1")
    b.caption = "error"
