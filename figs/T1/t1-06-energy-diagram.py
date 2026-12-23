"""T1, Chapter 6, fig:eng-energy-diagram. The energy diagram of a heat engine.

The hot reservoir at the top, the cold one at the bottom, the engine a circle between them. In one turn the engine
takes Q_h from the hot reservoir, gives out W_out to the right and Q_c to the cold reservoir. The arrows are as wide
as their energies, here for the efficiency 0.34 of a coal station: Q_h = 1, W_out = 0.34, Q_c = 0.66 in units of
Q_h. The reservoirs are in the two series colours of hot and cold (series5 and series1) and the arrows of energy take
their tints; the figure has no accent, since the library allows the accent or the series colours, not both.
Asserted: the first law for the turn, Q_h = W_out + Q_c, and the efficiency.
"""

from _t1_06 import band

from phb.figlib import WIDE, figure, style, tint

ETA, QH = 0.34, 1.0
W, QC = ETA * QH, (1 - ETA) * QH
assert abs(QH - (W + QC)) < 1e-12 and round(W / QH, 2) == 0.34 and round(QC, 2) == 0.66

S = 0.62                 # the width of an arrow for the energy Q_h
X0, Y0, RE = 0.0, 1.1, 0.42

ALT = ("An energy diagram. A long box at the top is the hot reservoir at the temperature T h, and a long box at the "
       "bottom is the cold reservoir at T c. A circle between them is the engine. A broad arrow Q h comes down from "
       "the hot reservoir into the engine. A narrower arrow W out leaves the engine to the right: its width is 0.34 "
       "of the first. An arrow Q c goes down from the engine into the cold reservoir, 0.66 as wide as the first.")


@figure("t1-06-energy-diagram", size=(WIDE, 2.7), alt=ALT)
def energy_diagram(c):
    c.rounded_rect(-1.7, 2.25, 1.7, 2.8, 0.06, fill=tint("series5", 0.7), color="ink", width=style.VECTOR)
    c.rounded_rect(-1.7, -0.6, 1.7, -0.05, 0.06, fill=tint("series1", 0.7), color="ink", width=style.VECTOR)
    c.text((-1.55, 2.525), "hot reservoir", pos="right", gap=0)
    c.label((1.55, 2.525), r"T_\mathrm{h}", pos="left", gap=0)
    c.text((-1.55, -0.325), "cold reservoir", pos="right", gap=0)
    c.label((1.55, -0.325), r"T_\mathrm{c}", pos="left", gap=0)
    band(c, (X0, 2.25), (X0, Y0 + RE - 0.02), S * QH, tint("series5", 0.45))
    band(c, (X0, Y0 - RE + 0.02), (X0, -0.05), S * QC, tint("series1", 0.45))
    band(c, (X0 + RE - 0.02, Y0), (X0 + 1.7, Y0), S * W, tint("muted", 0.55))
    c.circle((X0, Y0), RE, color="ink", width=style.CURVE, fill="white")
    c.text((X0, Y0), "engine", pos="center")
    c.label((X0 - S * QH * 0.8, 1.85), r"Q_\mathrm{h}", pos="left", gap=3)
    c.label((X0 - S * QH * 0.8, 0.35), r"Q_\mathrm{c}", pos="left", gap=3)
    c.label((X0 + 1.7, Y0), r"W_\mathrm{out}", pos="right", gap=3)
