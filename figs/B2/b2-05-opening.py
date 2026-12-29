"""B2, Chapter 5, fig:bld-opening (index). The flows of energy of a split air conditioner at its rated point, a room
at 27 °C and a street at 35 °C: 3.52 kW of heat taken from the room, 0.96 kW of electricity, and their sum, 4.48 kW,
given to the street (the row at 35 °C of the cooling table of the Daikin FTKF12A, refs/daikin2024, p. 19, through
_b2_05.py). A drawing, not to scale."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_05 import COOL  # noqa: E402

from phb.figlib import figure  # noqa: E402

ROW = [r for r in COOL if r[0] == 35][0]
Q_ROOM, P_IN = ROW[1], ROW[3]
assert (Q_ROOM, P_IN, round(Q_ROOM + P_IN, 2)) == (3.52, 0.96, 4.48)

ALT = ("A drawing of a room on the left and a street on the right, with a wall between them. On the room side an "
       "indoor unit hangs high on the wall; a broad arrow labelled heat from the room, 3.52 kW, runs into it. Two "
       "refrigerant pipes go through the wall to an outdoor unit with a fan on the street side. An arrow from below "
       "labelled electricity, 0.96 kW, runs into the outdoor unit, and a broader arrow labelled heat to the street, "
       "4.48 kW, leaves it to the right.")


@figure("b2-05-opening", size=(5.3, 2.4), aspect="equal", alt=ALT)
def opening(c):
    # the wall and the floor
    c.region([(5.0, 0), (5.35, 0), (5.35, 4.2), (5.0, 4.2)], color="muted", k=0.6, edge="ink", width=0.5)
    c.segment((0, 0), (10.6, 0), color="ink", width=0.8)
    c.text((1.4, 3.95), r"room, 27\,°C", pos="center")
    c.text((9.0, 3.95), r"street, 35\,°C", pos="center")
    # the indoor unit
    c.rounded_rect(3.6, 2.95, 5.0, 3.6, 0.12, color="ink", width=0.8, fill="white")
    c.text((4.3, 2.95), "indoor unit", pos="below")
    # the outdoor unit with its fan
    c.region([(6.4, 0.9), (8.4, 0.9), (8.4, 2.3), (6.4, 2.3)], color="muted", k=0.85, edge="ink", width=0.8)
    c.circle((7.4, 1.6), 0.5, color="ink", width=0.5)
    c.segment((7.0, 1.6), (7.8, 1.6), color="ink", width=0.5)
    c.segment((7.4, 1.2), (7.4, 2.0), color="ink", width=0.5)
    c.text((7.3, 0.9), "outdoor unit", pos="below")
    # the two pipes of refrigerant
    c.path([(5.0, 3.35), (6.95, 3.35), (6.95, 2.3)], color="series1", width=1.0)
    c.path([(5.0, 3.15), (6.75, 3.15), (6.75, 2.3)], color="series1", width=1.0)
    c.text((7.05, 2.85), "refrigerant", pos="right")
    # the flows of energy
    c.arrow((0.3, 3.27), (3.5, 3.27), color="series1", width=3.0)
    c.text((1.8, 3.27), "heat from the room,", pos="below", gap=6)
    c.text((1.8, 2.82), r"3.52\,kW", pos="below", gap=6)
    c.arrow((8.15, -0.95), (8.15, 0.8), color="series3", width=1.6)
    c.text((8.25, -0.6), r"electricity, 0.96\,kW", pos="right")
    c.arrow((8.5, 1.6), (10.5, 1.6), color="series5", width=3.6)
    c.text((9.5, 1.6), "heat to the street,", pos="above", gap=7)
    c.text((9.5, 1.6), r"4.48\,kW", pos="below", gap=7)
