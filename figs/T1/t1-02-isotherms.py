"""T1, Chapter 2, fig:gas-isotherms. Three isotherms of one mole of an ideal gas.

p = R T / V for n = 1 mol at 200, 300 and 400 K, with p in kPa and V in litres (R = 8.314 kPa L/(mol K)), V up
to 30 L. A dot marks the state at 300 K and 100 kPa, at V = 24.9 L (asserted).
"""

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

R = 8.314462618
TS = [200, 300, 400]
V1 = R * 300 / 100
assert round(V1, 1) == 24.9

ALT = ("A graph of the pressure in kilopascals, from 0 to 360, against the volume in litres, from 0 to 30, for one "
       "mole of a gas. Three falling curves, hyperbolas, for 200, 300 and 400 kelvins, the warmer ones higher. A dot "
       "on the curve for 300 kelvins marks 100 kilopascals at 24.9 litres.")


@figure("t1-02-isotherms", size=(WIDE, 2.5), alt=ALT)
def isotherms(c):
    f = ph.Frame(c, (0, 30), (0, 360), box=(0, 0, 3.0, 2.0))
    f.axes("V", "p", "L", "kPa", xticks=[0, 10, 20, 30], yticks=[0, 100, 200, 300], over=0.15)
    for i, t in enumerate(TS):
        f.curve(lambda v, t=t: R * t / v, R * t / 350, 30, color=tint("accent", 0.5 - 0.25 * i),
                width=style.VECTOR)
        c.label(f(30, R * t / 30), rf"{t}\ \mathrm{{K}}", pos="right", gap=3)
    f.point(V1, 100, color="ink", r=2.4)
