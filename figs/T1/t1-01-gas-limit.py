"""T1, Chapter 1, fig:tem-gas-limit. The reading of a constant-volume gas thermometer in a bath at 373.15 K, five gases.

T* against the filling p_tp at the triple point, from 0 to 100 kPa, by gas_reading of _t1_01 (the second virial
coefficients of Dymond and Smith 1980): straight lines that meet at 373.15 K at zero filling. The dots are the
readings of the table of the section at 25, 50 and 100 kPa (asserted in _t1_01). Helium and hydrogen lie close to
373.15 K, nitrogen and oxygen rise by 0.3 K at 100 kPa, carbon dioxide by 1.3 K.
"""

from _t1_01 import gas_reading

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

GASES = [("helium", "He", "series1", "below right"), ("hydrogen", "H_2", "series2", "above right"),
         ("nitrogen", "N_2", "series3", "below right"), ("oxygen", "O_2", "series4", "above right"),
         ("carbon dioxide", "CO_2", "series5", "right")]
assert round(gas_reading("carbon dioxide", 100) - 373.15, 1) == 1.3
assert round(gas_reading("nitrogen", 100) - 373.15, 1) == 0.3 and round(gas_reading("oxygen", 100) - 373.15, 1) == 0.3

ALT = ("A graph of the reading of a gas thermometer in a bath of oil, in kelvins from 373.0 to 374.6, against the "
       "pressure of the filling at the triple point of water, in kilopascals from 0 to 100. Five straight lines, one "
       "for each gas, start together at 373.15 kelvins at zero filling. Helium and hydrogen stay almost level; "
       "nitrogen and oxygen rise to about 373.4 at 100 kilopascals; carbon dioxide rises to 374.4. Dots mark the "
       "readings at 25, 50 and 100 kilopascals.")


@figure("t1-01-gas-limit", size=(WIDE, 2.6), alt=ALT)
def gas_limit(c):
    f = ph.Frame(c, (0, 110), (373.0, 374.6), box=(0, 0, 3.0, 2.1))
    f.axes(r"p_\mathrm{tp}", "T^*", "kPa", "K", xticks=[0, 25, 50, 75, 100],
           yticks=[373.0, 373.5, 374.0, 374.5], yticklabels=["373.0", "373.5", "374.0", "374.5"], over=0.15)
    for gas, sym, col, pos in GASES:
        f.curve(lambda p, g=gas: gas_reading(g, p), 0, 100, color=col)
        for p in (25, 50, 100):
            f.point(p, gas_reading(gas, p), color=col, r=1.8)
        c.label(f(100, gas_reading(gas, 100)), rf"\mathrm{{{sym}}}", pos=pos, gap=3, color=col)
    f.point(0, 373.15, r=2.4)
    c.label(f(0, 373.15), r"373.15\ \mathrm{K}", pos="below right", gap=3)
