"""T1, Chapter 11, fig:mxr-squeeze. The entropy of water squeezed at 298.15 K.

The isotherm of the NIST WebBook from _t1_11.isotherm(), from 0.1 MPa to 10.1 MPa in steps of 0.5 MPa, as dots.
The dashed line starts at the first dot with the slope -V alpha_V = -alpha_V/rho of eq:mxr-ds-dp, from the expansion
of _t1_11.water() at 298.15 K and 0.101325 MPa: -0.258 J/(kg K) for each megapascal. Asserted: the slope, the fall
of the data, 2.630 J/(kg K), and the share by which it beats the line, 1.9 per cent.
"""

from _t1_11 import at, isotherm, water

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ISO = isotherm()
R0 = at(water(), 298.15)
SLOPE = -R0["alpha"] / R0["rho_kgm3"] * 1e6          # J/(kg K) for each MPa
assert round(SLOPE, 3) == -0.258
S0 = ISO[0]["s_J_kgK"]
DROP = S0 - ISO[-1]["s_J_kgK"]
assert round(DROP, 3) == 2.630 and round(100 * (DROP / (-SLOPE * 10.0) - 1), 1) == 1.9

ALT = ("A graph of the specific entropy of water at 298.15 kelvin, in joules per kilogram kelvin, against the "
       "pressure in megapascals, from 0 to 10. The dots of the data fall almost in a straight line, from 367.20 at "
       "0.1 megapascals to 364.57 at 10.1. A dashed straight line from the first dot falls with the slope minus "
       "0.258 for each megapascal and ends a little above the last dot.")


@figure("t1-11-squeeze", size=(WIDE, 2.4), alt=ALT)
def squeeze(c):
    f = ph.Frame(c, (0, 10.5), (364.4, 367.4), box=(0, 0, 3.0, 1.8))
    f.axes("p", "s", r"\mathrm{MPa}", r"\mathrm{J/(kg\,K)}", xticks=[0, 2, 4, 6, 8, 10],
           yticks=[364.5, 365, 365.5, 366, 366.5, 367], grid=True, over=0.12)
    f.curve(lambda p: S0 + SLOPE * (p - 0.1), 0.1, 10.1, color="ink", width=style.VECTOR, dash="dashed")
    for r in ISO:
        f.point(r["p_MPa"], r["s_J_kgK"], color="series1", r=1.7)
    c.label(f(5.5, S0 + SLOPE * 5.4), r"-V\alpha_V", pos="above right", gap=4)
