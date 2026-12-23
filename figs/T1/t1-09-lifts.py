"""T1, Chapter 9, fig:frg-lifts. The ladder of temperatures of a heat pump on a day at -5 °C.

The house is at 21 °C and the cold coils run 6 K below the air, at -11 °C. (a) With underfloor heating the water
flows out at 35 °C and the hot side of the fluid runs 5 K above it, at 40 °C: a lift of 51 K, with the limit
313.15/51 = 6.14. (b) With small radiators the water flows out at 55 °C, the hot side runs at 60 °C: a lift of 71 K
and the limit 333.15/71 = 4.69. Asserted: the two lifts and the two limits.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

AIR, HOUSE, COLD_GAP, HOT_GAP = -5.0, 21.0, 6.0, 5.0
COILS = AIR - COLD_GAP
CASES = [(35.0, "underfloor heating"), (55.0, "radiators")]
LIFTS = [w + HOT_GAP - COILS for w, _ in CASES]
LIMITS = [(w + HOT_GAP + 273.15) / lift for (w, _), lift in zip(CASES, LIFTS)]
assert LIFTS == [51.0, 71.0] and [round(k, 2) for k in LIMITS] == [6.14, 4.69]

ALT = ("Two scales of temperature in degrees Celsius, from minus 20 to 70, with marks on each. In both, the air "
       "outside is at minus 5, the cold coils at minus 11 and the house at 21. (a) Underfloor heating: the water "
       "flows out at 35 and the hot side of the fluid runs at 40. A double arrow from minus 11 to 40 marks a lift of "
       "51 kelvins. (b) Radiators: the water flows out at 55 and the hot side runs at 60, and the double arrow marks "
       "a lift of 71 kelvins.")


def deg(t):
    return f"{t:g}" + r"\,^\circ\mathrm{C}"


@figure("t1-09-lifts", size=(FULL, 2.8), panels=2, alt=ALT)
def lifts(a, b):
    for c, (water, title), lift in zip((a, b), CASES, LIFTS):
        f = ph.Frame(c, (0, 1), (-20, 70), box=(0, 0, 2.6, 2.2))
        f.axes("", "T", "", r"^\circ\mathrm{C}", xticks=[], yticks=[-20, 0, 20, 40, 60], grid=False, over=0.12)
        hot = water + HOT_GAP
        marks = [(AIR, "air outside", "series1", "left"), (COILS, "cold coils", "series1", "right"),
                 (HOUSE, "house", "muted", "left"), (water, "water out", "series5", "left"),
                 (hot, "hot side", "series5", "right")]
        for t, words, col, side in marks:
            c.path([f(0.4, t), f(0.55, t)], color=col, width=style.CURVE)
            if side == "left":
                c.text(f(0.4, t), words, pos="left", gap=3)
            else:
                c.text(f(0.55, t), words, pos="right", gap=3)
        c.path([f(0.85, COILS), f(0.85, hot)], color="ink", width=style.VECTOR, arrow="<->")
        c.label(f(0.85, 0.5 * (COILS + hot)), f"{lift:g}" + r"\,\mathrm{K}", pos="right", gap=3, halo=True)
        c.caption = title
