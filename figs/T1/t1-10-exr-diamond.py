"""T1, Chapter 10, fig:fre-exr-diamond. Graphite and diamond at 298.15 K against the pressure.

Per mole, counted from graphite at 1 bar: graphite 5.298 cm^3 x p, diamond 2.90 kJ + 3.417 cm^3 x p (Robie and Hemingway
1995; 1 cm^3 x 1 GPa = 1 kJ). They cross at 1.54 GPa and 8.17 kJ. Asserted: these numbers.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

V_GR, V_DI = 5.298, 3.417
DG = 1.9 - 298.15 * (2.38 - 5.74) / 1000
CROSS = DG / (V_GR - V_DI)
assert round(DG, 2) == 2.90 and round(CROSS, 2) == 1.54 and round(CROSS * V_GR, 2) == 8.17

ALT = ("A graph of the Gibbs energy of one mole, from 0 to 14 kilojoules, against the pressure, from 0 to 2.5 "
       "gigapascals. The line of graphite starts at 0 and rises faster. The line of diamond starts at 2.9 and rises "
       "more gently. They cross at 1.54 gigapascals. The lower line is drawn strong: graphite to the left of the "
       "crossing, diamond to the right.")


@figure("t1-10-exr-diamond", size=(WIDE, 2.6), alt=ALT)
def exr_diamond(c):
    f = ph.Frame(c, (0, 2.5), (0, 14), box=(0, 0, 3.1, 2.1))
    f.axes("p", "G", "GPa", "kJ", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[0, 2, 4, 6, 8, 10, 12, 14], grid=True,
           over=0.12)
    f.curve(lambda p: V_GR * p, 0, CROSS, color="accent", width=1.8 * style.CURVE)
    f.curve(lambda p: V_GR * p, CROSS, 2.5, color="ink", width=style.CTRL)
    f.curve(lambda p: DG + V_DI * p, 0, CROSS, color="ink", width=style.CTRL)
    f.curve(lambda p: DG + V_DI * p, CROSS, 2.5, color="accent", width=1.8 * style.CURVE)
    c.path([f(CROSS, 0), f(CROSS, CROSS * V_GR)], color="muted", width=style.CTRL, dash="dashed")
    f.point(CROSS, CROSS * V_GR, r=2.0, color="ink")
    c.text(f(0.55, V_GR * 0.55), "graphite", pos="below right", gap=3)
    c.text(f(0.55, DG + V_DI * 0.55), "diamond", pos="above left", gap=7)
    c.label(f(CROSS, 0.9), r"1.54\,\mathrm{GPa}", pos="right", gap=4, size="footnotesize")
