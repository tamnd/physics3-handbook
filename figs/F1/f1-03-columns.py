"""F1, Chapter 3, fig:dim-columns. The dimensions of ten quantities of mechanics as columns of the exponents of L, M
and T, in two rows of five: length, volume, mass, time and frequency; speed, acceleration, force, energy and power.
Each column is three bars, up for a positive exponent and down for a negative one, with the number of the exponent.
"""

from phb.figlib import FULL, figure

from _f1_03 import QUANTITIES, colbars

ROW1 = ["length", "volume", "mass", "time", "frequency"]
ROW2 = ["speed", "acceleration", "force", "energy", "power"]
assert set(ROW1 + ROW2) == set(QUANTITIES)

ALT = ("Ten small groups of three bars, in two rows of five. Under each bar is the letter L, M or T, and under each "
       "group the name of the quantity. Each bar rises or falls by its exponent, with the number on it. Top row: "
       "length 1, 0, 0; volume 3, 0, 0; mass 0, 1, 0; time 0, 0, 1; frequency 0, 0, minus 1. Bottom row: speed 1, "
       "0, minus 1; acceleration 1, 0, minus 2; force 1, 1, minus 2; energy 2, 1, minus 2; power 2, 1, minus 3.")


@figure("f1-03-columns", size=(FULL, 3.3), alt=ALT)
def columns(c):
    for i, n in enumerate(ROW1):
        colbars(c, 0.5 + i * 1.05, 2.1, QUANTITIES[n], n)
    for i, n in enumerate(ROW2):
        colbars(c, 0.5 + i * 1.05, 0.55, QUANTITIES[n], n)
