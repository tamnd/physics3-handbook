"""T1, Chapter 1, fig:tem-exr-bath-data. Simulated readings of a nitrogen gas thermometer in melting gallium.

For exr:tem-bath-data: the reading T* at the fillings 20, 40, 60 and 80 kPa at the triple point, 302.966, 303.021,
303.070 and 303.126 K (simulated: the line 302.9146 + 0.00264 p_tp of a nitrogen thermometer, with a scatter of a
few mK). The figure gives the points with their values and no line; the reader fits the line. Asserted: the
least-squares line of the four points has the intercept 302.9135 K and the slope 0.002645 K/kPa of the solution.
"""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

P = [20.0, 40.0, 60.0, 80.0]
T = [302.966, 303.021, 303.070, 303.126]
_fit = ph.linear_fit(P, T)
assert round(_fit.intercept, 4) == 302.9135 and round(_fit.slope, 6) == 0.002645

ALT = ("Simulated readings. A graph of the reading of a gas thermometer in kelvins, from 302.90 to 303.15, against "
       "the filling at the triple point of water in kilopascals, from 0 to 100. Four points rise almost on a "
       "straight line: 302.966 at 20, 303.021 at 40, 303.070 at 60 and 303.126 at 80 kilopascals.")


@figure("t1-01-exr-bath-data", size=(WIDE, 2.4), alt=ALT)
def exr_bath_data(c):
    f = ph.Frame(c, (0, 100), (302.90, 303.15), box=(0, 0, 3.2, 2.0))
    f.axes(r"p_\mathrm{tp}", "T^*", "kPa", "K", xticks=[0, 20, 40, 60, 80, 100],
           yticks=[302.90, 302.95, 303.00, 303.05, 303.10, 303.15],
           yticklabels=["302.90", "302.95", "303.00", "303.05", "303.10", "303.15"], over=0.15)
    for p, t in zip(P, T):
        f.point(p, t, color="accent", r=2.4)
        c.label(f(p, t), f"{t:.3f}", pos="above left", gap=3)
