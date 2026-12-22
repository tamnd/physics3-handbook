"""F1, Chapter 1, fig:fer-nyc-water. The water use of New York City for each person in a day, 1979 to 2024, against
the estimate of tree A of ex:fer-city-water and its range.

The data come from data/F1/city-water, converted from US gallons to litres.
"""

from phb.figlib import FULL, figure

from _f1_01 import F_A, USE_A, Frame, water

ROWS = water()
YEARS = [r[0] for r in ROWS]
USE = [r[3] for r in ROWS]
LO, HI = USE_A / F_A, USE_A * F_A
BEFORE = [u for y, u in zip(YEARS, USE) if y < 1992]
assert YEARS[0] == 1979 and YEARS[-1] == 2024 and len(ROWS) == 46
assert round(USE[0]) == 806 and round(USE[-1]) == 447 and round(LO) == 192 and round(HI) == 703
assert all(LO < u < HI for y, u in zip(YEARS, USE) if y >= 1992)
assert len(BEFORE) == 13 and sum(u > HI for u in BEFORE) == 10

ALT = ("A graph of the water use for each person in a day, in litres, from 0 to 900 up, against the year from 1979 "
       "to 2024 across. A shaded band runs from 192 to 703 litres, with a line at 367 litres, the estimate of tree A. "
       "The dots of the data start near 806 litres in 1979, stay between about 690 and 810 until 1991, fall to about "
       "590 by 1997, and then fall slowly to 447 litres in 2024. From 1992 on, all dots are inside the band.")


@figure("f1-01-nyc-water", size=(FULL, 2.6), alt=ALT)
def nyc_water(c):
    f = Frame(c, (1977, 2026), (0, 900), (0, 0, 4.4, 2.1))
    f.axes(xlabel="year", ylabel="litres for each person in a day", xticks=[1980, 1990, 2000, 2010, 2020],
           yticks=[0, 200, 400, 600, 800], xticklabels=["1980", "1990", "2000", "2010", "2020"])
    c.region([f(1977, LO), f(2026, LO), f(2026, HI), f(1977, HI)], color="accent", k=0.88)
    f.hline(USE_A, color="accent", width=0.9)
    c.text(f(2025.5, USE_A), "tree A, 367 L", pos="below left", color="accent")
    c.text(f(2025.5, HI), "703 L", pos="above left", color="accent")
    c.text(f(2025.5, LO), "192 L", pos="below left", color="accent")
    c.path(f.pts(YEARS, USE), color="ink", width=0.6)
    for y, u in zip(YEARS, USE):
        f.mark(y, u, color="ink", r=1.5)
