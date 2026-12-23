"""T1, Chapter 2, fig:gas-exr-syringe. Simulated readings of the pressure in a closed syringe.

For exr:gas-syringe-data: the scale readings V = 60, 50, 40, 30 and 20 mL and the pressures 101.2, 120.9, 149.5,
196.2 and 285.2 kPa, simulated as p = C / (V + V0) with C = 6280.6 kPa mL and V0 = 2.0 mL, plus a scatter of 0.3 kPa
(random.Random(7)). Asserted: the least-squares line of 1/p against V gives C = 6280 kPa mL and V0 = 2.0 mL, the
values of the solution.
"""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

V = [60.0, 50.0, 40.0, 30.0, 20.0]
P = [101.2, 120.9, 149.5, 196.2, 285.2]
_fit = ph.linear_fit(V, [1 / p for p in P])
assert round(1 / _fit.slope, -1) == 6280 and round(_fit.intercept / _fit.slope, 1) == 2.0

ALT = ("Simulated readings. A graph of the pressure in a closed syringe in kilopascals, from 0 to 300, against the "
       "reading of its scale in millilitres, from 0 to 70. Five points fall along a curve: 101.2 at 60, 120.9 at "
       "50, 149.5 at 40, 196.2 at 30 and 285.2 at 20 millilitres.")


@figure("t1-02-exr-syringe", size=(WIDE, 2.4), alt=ALT)
def exr_syringe(c):
    f = ph.Frame(c, (0, 70), (0, 300), box=(0, 0, 3.2, 2.0))
    f.axes("V", "p", "mL", "kPa", xticks=[0, 10, 20, 30, 40, 50, 60, 70], yticks=[0, 100, 200, 300], over=0.15)
    for v, p in zip(V, P):
        f.point(v, p, color="accent", r=2.4)
        # the top reading goes to the right of its dot, clear of the grid line of 300
        c.label(f(v, p), f"{p:.1f}", pos="right" if p > 250 else "above right", gap=3)
