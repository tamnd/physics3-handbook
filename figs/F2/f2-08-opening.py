"""F2, Chapter 8, fig:cmb-opening. Sixteen values of G against the year of publication (_f2_08, data/F2/codata-g).

Each value of the data set is a dot with a bar of one standard uncertainty, in units of 1e-11 m^3 kg^-1 s^-2, at its
year; the values of one year are set a little apart. The grey band is the CODATA 2022 value 6.67430 +- 0.00015. The
asserts check the numbers of the caption: 16 values from 1982 to 2018, a spread of 5.5 parts in 1e4 and a smallest
relative standard uncertainty of about 1.2 parts in 1e5, and that every bar lies inside the frame.
"""

from _f2_08 import G_CODATA, G_ID, G_N, G_RANGE_REL, G_U, G_U_CODATA, G_UR_MIN, G_X, G_YEAR

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

assert G_N == 16 and min(G_YEAR) == 1982 and max(G_YEAR) == 2018
assert f"{1e4 * G_RANGE_REL:.1f}" == "5.5" and f"{1e5 * G_UR_MIN:.1f}" == "1.2"
assert (G_CODATA, G_U_CODATA) == (6.67430, 0.00015)
Y0, Y1 = 6.6705, 6.6765
assert Y0 < min(x - u for x, u in zip(G_X, G_U)) and max(x + u for x, u in zip(G_X, G_U)) < Y1

# the values of one year side by side
SHIFT = {}
for yr in set(G_YEAR):
    same = [i for i, y in enumerate(G_YEAR) if y == yr]
    for k, i in enumerate(same):
        SHIFT[i] = 0.8 * (k - (len(same) - 1) / 2)
XS = [y + SHIFT[i] for i, y in enumerate(G_YEAR)]
assert len(G_ID) == G_N

ALT = ("A plot of G in units of 10^-11 m^3 kg^-1 s^-2, from 6.6705 to 6.6765, against the year from 1980 to 2020. "
       "Sixteen dots with vertical error bars stand at years from 1982 to 2018, three of them side by side in 2014 and "
       "three in 2018. A grey horizontal band from 6.67415 to 6.67445 is labelled CODATA 2022. The dots spread from "
       "about 6.6719 to 6.6756; some bars are long, some very short, and many of them do not reach the band.")


@figure("f2-08-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    f = ph.Frame(c, (1979, 2021), (Y0, Y1), box=(0, 0, 4.4, 2.3))
    c.region([f(1979, G_CODATA - G_U_CODATA), f(2021, G_CODATA - G_U_CODATA), f(2021, G_CODATA + G_U_CODATA),
              f(1979, G_CODATA + G_U_CODATA)], color="muted", k=0.6)
    f.axes(r"\text{year}", "G", "", r"10^{-11}\,m^3\,kg^{-1}\,s^{-2}", xticks=(1980, 1990, 2000, 2010, 2020),
           xticklabels=["1980", "1990", "2000", "2010", "2020"],
           yticks=(6.671, 6.672, 6.673, 6.674, 6.675, 6.676), grid=False, over=0.12)
    f.errorbars(XS, G_X, yerr=G_U, color="accent", r=1.7, cap=2.6)
    c.label(f(2021, G_CODATA), r"\text{CODATA 2022}", pos="right", gap=3, color="muted")
