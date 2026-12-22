"""T1, Chapter 2, fig:gas-real. The compressibility factor of five gases at 0 °C.

Z = p V / (n R T) = 1 + B p / (R T) to first order in the pressure, with the second virial coefficients B at
273.15 K of _t1_01 (Dymond and Smith 1980), for p from 0 to 1 MPa. Straight lines from Z = 1; the ideal gas is the
dashed line Z = 1. Asserted at 1 MPa: helium +0.52 %, hydrogen +0.60 %, nitrogen -0.46 %, oxygen -0.97 % and
carbon dioxide -6.56 %.
"""

from _t1_01 import RGAS, T0, VIRIAL

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

GASES = [("helium", "He", "series1", "below right"), ("hydrogen", "H_2", "series2", "above right"),
         ("nitrogen", "N_2", "series3", "right"), ("oxygen", "O_2", "series4", "below right"),
         ("carbon dioxide", "CO_2", "series5", "right")]


def z(gas, p_kpa):
    return 1 + VIRIAL[gas][0] * 1e-6 * p_kpa * 1e3 / (RGAS * T0)


assert [round(100 * (z(g, 1000) - 1), 2) for g, *_ in GASES] == [0.52, 0.6, -0.46, -0.97, -6.56]

ALT = ("A graph of the compressibility factor Z, from 0.92 to 1.01, against the pressure in kilopascals, from 0 to "
       "1000, for five gases at 0 degrees Celsius. A dashed level line at Z equal to 1 marks the ideal gas. Five "
       "straight lines start at 1 at zero pressure. Helium and hydrogen rise a little, to about 1.005 and 1.006 at "
       "1000 kilopascals; nitrogen and oxygen fall a little, to 0.995 and 0.990; carbon dioxide falls to 0.934.")


@figure("t1-02-real-gases", size=(WIDE, 2.6), alt=ALT)
def real_gases(c):
    f = ph.Frame(c, (0, 1000), (0.92, 1.01), box=(0, 0, 3.0, 2.1))
    f.axes("p", "Z", "kPa", "", xticks=[0, 250, 500, 750, 1000], yticks=[0.92, 0.94, 0.96, 0.98, 1.0],
           yticklabels=["0.92", "0.94", "0.96", "0.98", "1.00"], over=0.15)
    c.path([f(0, 1), f(1000, 1)], color="ink", width=style.CONSTR, dash="dashed")
    for gas, sym, col, pos in GASES:
        f.curve(lambda p, g=gas: z(g, p), 0, 1000, color=col, width=style.VECTOR)
        c.label(f(1000, z(gas, 1000)), rf"\mathrm{{{sym}}}", pos=pos, gap=3, color=col)
