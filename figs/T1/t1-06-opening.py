"""T1, Chapter 6, fig:eng-opening. Where the energy of the fuel goes in four engines.

Each bar is the energy of the fuel, 1. The part in the accent is the work, the efficiency; the grey part is the heat
to the surroundings. Newcomen: Smeaton's mean duty of 1767, 5.59 million pounds raised one foot for each bushel of
84 lb of coal [@thurston1878], with 1 ft lb = 1.356 J, 1 lb = 0.4536 kg and 30 MJ/kg for coal: 0.0066. Watt: 30
million pounds one foot for each bushel, the same steps: 0.036. The coal stations (steam turbines) and the gas
stations of the combined cycle of the United States in 2025, from the extract of the EIA tested heat rates, 3412.14
divided by 10040 and by 7535 Btu/kWh: 0.340 and 0.453. Asserted: the four efficiencies, and that Watt did about five
times better than Newcomen.
"""

import csv
import os

from phb.figlib import FULL, figure, style, tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "T1", "eia-heat-rates", "extract", "tested.csv")
ROWS = {(r["year"], r["prime_mover"]): r for r in csv.DictReader(open(DATA, encoding="utf-8"))}

BUSHEL = 84 * 0.4536 * 30e6
NEWCOMEN = 5.59e6 * 1.356 / BUSHEL
WATT = 30e6 * 1.356 / BUSHEL
COAL = 3412.14 / float(ROWS[("2025", "Steam Generator")]["coal"])
GAS = 3412.14 / float(ROWS[("2025", "Combined Cycle")]["natural_gas"])
assert round(NEWCOMEN, 4) == 0.0066 and round(WATT, 3) == 0.036 and round(WATT / NEWCOMEN) == 5
assert round(COAL, 3) == 0.340 and round(GAS, 3) == 0.453

BARS = [("Newcomen engine, 1767", NEWCOMEN, "0.0066"), ("Watt engine", WATT, "0.036"),
        ("coal station, 2025", COAL, "0.340"), ("gas station, 2025", GAS, "0.453")]

ALT = ("Four horizontal bars, each the whole energy of the fuel of an engine. A coloured part at the left of each bar "
       "is the work, and the grey rest is the heat given to the surroundings. The Newcomen engine of 1767 turns "
       "0.0066 of the energy into work, a sliver too thin to see. The Watt engine turns 0.036. A coal power station "
       "of 2025 turns 0.340, and a gas station of the combined cycle 0.453, nearly half.")

L = 3.0      # the length of a bar


@figure("t1-06-opening", size=(FULL, 2.1), alt=ALT)
def opening(c):
    for i, (name, eta, text) in enumerate(BARS):
        y = 1.6 - 0.48 * i
        c.polygon([(0, y), (L, y), (L, y + 0.26), (0, y + 0.26)], fill=tint("muted", 0.75), color=None)
        c.polygon([(0, y), (L * eta, y), (L * eta, y + 0.26), (0, y + 0.26)], fill="accent", color=None)
        c.polygon([(0, y), (L, y), (L, y + 0.26), (0, y + 0.26)], color="ink", width=style.CTRL)
        c.text((0, y + 0.13), name, pos="left", gap=4)
        c.label((L * eta, y + 0.13), text, pos="right", gap=3, color="ink", halo=True)
    # the scale below the bars
    c.path([(0, 0.05), (L, 0.05)], color="ink", width=style.AXIS)
    for k in (0, 0.25, 0.5, 0.75, 1):
        c.tick((L * k, 0.05), (0, 1))
        c.label((L * k, 0.05), f"{k:g}", pos="below", size="footnotesize", gap=3, tick=True)
    c.text((L / 2, -0.25), "share of the energy of the fuel", pos="below", gap=2)
    # the key
    c.polygon([(L + 0.15, 1.45), (L + 0.33, 1.45), (L + 0.33, 1.6), (L + 0.15, 1.6)], fill="accent", color=None)
    c.text((L + 0.36, 1.525), "work", pos="right", gap=2)
    c.polygon([(L + 0.15, 1.15), (L + 0.33, 1.15), (L + 0.33, 1.3), (L + 0.15, 1.3)], fill=tint("muted", 0.75),
              color="ink", width=style.CTRL)
    c.text((L + 0.36, 1.225), "heat", pos="right", gap=2)
