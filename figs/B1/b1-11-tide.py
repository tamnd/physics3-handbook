"""B1, Chapter 11, fig:wth-tide, Section 1 (air pressure). The daily tide of the pressure at Noi Bai in 2024
(_b1_11.tide): for January, April and July, the mean QNH of each local hour minus the mean of the month. The air is
heaviest near 9-10 h and lightest near 16 h, with a smaller second high near 22-23 h: the pressure tide that the
Sun drives by warming the air (dai1999). The swings (highest minus lowest hour) of the text: January 4.2 hPa,
April 5.2 hPa, July 3.3 hPa."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import tide

TIDES = {m: tide(m) for m in range(1, 13)}
SWING = {m: max(v) - min(v) for m, v in TIDES.items()}
assert round(SWING[1], 1) == 4.2 and round(SWING[4], 1) == 5.2 and round(SWING[7], 1) == 3.3
YEAR = [sum(TIDES[m][h] for m in TIDES) / 12 for h in range(24)]
assert YEAR.index(max(YEAR)) == 9 and YEAR.index(min(YEAR)) == 16
assert round(max(YEAR), 1) == 2.1 and round(min(YEAR), 1) == -2.3
assert max(range(18, 24), key=lambda h: YEAR[h]) == 23

ALT = ("A graph of the change of pressure in hectopascals, from minus 3 to plus 3, against the local hour from 0 to "
       "24, with three wavy curves labelled January, April and July. All three rise in the morning to a high near "
       "9 hours, fall to a low near 16 hours, rise to a smaller second high near 22 hours and dip a little before "
       "dawn. The April curve swings most, from about plus 2.5 to minus 2.7; the July curve swings least.")


def loop(v):
    return list(range(25)), v + v[:1]


@figure("b1-11-tide", size=(5.0, 2.8), aspect="auto", alt=ALT)
def tide_fig(c):
    ph.plot_frame(c, 0, 24, -3.4, 3.4, x="t", xunit="h", y=r"\Delta p", yunit="hPa",
                  xticks=[0, 3, 6, 9, 12, 15, 18, 21, 24], yticks=[-3, -2, -1, 0, 1, 2, 3], grid=False)
    c.segment((0, 0), (24, 0), color="light", width=0.5, dash="dashed")
    for m, color, dash in ((1, "ink", "solid"), (4, "accent", "solid"), (7, "muted", "dashed")):
        xs, ys = loop(TIDES[m])
        c.curve(list(zip(xs, ys)), color=color, width=1.0, dash=dash)
    c.text((8.6, TIDES[4][9] + 0.05), "April", pos="above left", halo=True)
    c.text((4.0, TIDES[1][4] - 0.05), "January", pos="below", halo=True)
    c.text((22.0, TIDES[7][22] + 0.05), "July", pos="above", halo=True)
