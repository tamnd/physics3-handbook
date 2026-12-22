"""T1, Chapter 2, fig:gas-molar-volume. The molar volume of five gases at 0 °C and 101.325 kPa.

V = R T / p + B to first order in the pressure, with the second virial coefficients B at 273.15 K of _t1_01
(Dymond and Smith 1980). The ideal value R T / p = 22.414 L is the dashed line. Asserted: helium and hydrogen lie
0.05 % above it, carbon dioxide 0.7 % below.
"""

from _t1_01 import RGAS, T0, VIRIAL

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

P = 101325.0
VID = RGAS * T0 / P * 1e3
GASES = [("helium", r"\mathrm{He}"), ("hydrogen", r"\mathrm{H_2}"), ("nitrogen", r"\mathrm{N_2}"),
         ("oxygen", r"\mathrm{O_2}"), ("carbon dioxide", r"\mathrm{CO_2}")]
VM = {g: VID + VIRIAL[g][0] / 1e3 for g, _ in GASES}
assert round(VID, 3) == 22.414
assert round(100 * (VM["helium"] / VID - 1), 2) == 0.05 and round(100 * (VM["hydrogen"] / VID - 1), 2) == 0.06
assert round(100 * (VM["carbon dioxide"] / VID - 1), 1) == -0.7

ALT = ("A bar chart of the volume of one mole of five gases at 0 degrees Celsius and one standard atmosphere, on an "
       "axis from 22.0 to 22.5 litres. Helium 22.43, hydrogen 22.43, nitrogen 22.40, oxygen 22.39 and carbon "
       "dioxide 22.27 litres. A dashed line at 22.414 litres marks the ideal gas.")


@figure("t1-02-molar-volume", size=(WIDE, 2.4), alt=ALT)
def molar_volume(c):
    f = ph.Frame(c, (0, 5.5), (22.0, 22.5), box=(0, 0, 3.2, 2.0))
    f.axes("", r"V_\mathrm{m}", "", "L", xticks=[], yticks=[22.0, 22.1, 22.2, 22.3, 22.4, 22.5],
           yticklabels=["22.0", "22.1", "22.2", "22.3", "22.4", "22.5"], over=(0.0, 0.15), grid=False)
    for i, (g, name) in enumerate(GASES):
        x = i + 0.75
        c.polygon([f(x - 0.3, 22.0), f(x + 0.3, 22.0), f(x + 0.3, VM[g]), f(x - 0.3, VM[g])],
                  fill=tint("accent", 0.55), color="ink", width=style.CTRL)
        c.label(f(x, 22.0), name, pos="below", gap=3)
    c.path([f(0, VID), f(5.4, VID)], color="ink", width=style.VECTOR, dash="dashed")
    c.label(f(5.4, VID), r"22.414", pos="right", gap=3)
