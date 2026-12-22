"""B1, Chapter 5, fig:bik-lean-speed, Section 2 (turning). The lean in a steady turn, tan(phi) = v^2 / (g R) from
eq:bik-lean, against the speed in km/h for R = 5, 10 and 20 m. The dashed line is the largest lean on a dry road,
arctan(0.8) = 38.7 degrees (mu_s = 0.8, a model value). The asserts check the leans at 20 km/h (ex:bik-lean-20 gives
17.5 degrees for 10 m) and the limit."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G = 9.81
RADII = (5, 10, 20)
COLS = ("series1", "series2", "series3")


def lean(v_kmh: float, r: float) -> float:
    v = v_kmh / 3.6
    return math.degrees(math.atan(v * v / (G * r)))


assert [round(lean(20, r), 1) for r in RADII] == [32.2, 17.5, 8.9]
LIMIT = math.degrees(math.atan(0.8))
assert round(LIMIT, 1) == 38.7

ALT = ("A graph of the lean angle in degrees, from 0 to 60, against the speed in kilometres per hour, from 0 to 40. "
       "Three curves start at 0 and rise, first slowly and then faster: the curve for R equals 5 metres rises "
       "most steeply and reaches 60 degrees near 33 kilometres per hour, the curve for 10 metres reaches about 52 "
       "degrees at 40, and the curve for 20 metres about 32 degrees at 40. A dashed horizontal line at 38.7 "
       "degrees is labelled mu s equals 0.8.")


@figure("b1-05-lean-speed", size=(4.0, 2.5), aspect="auto", alt=ALT)
def lean_speed(c):
    ph.plot_frame(c, 0, 40, 0, 60, x="v", xunit="km/h", y=r"\phi", yunit=r"^\circ",
                  xticks=[0, 10, 20, 30, 40], yticks=[0, 10, 20, 30, 40, 50, 60])
    c.path([(0, LIMIT), (40, LIMIT)], color="ink", width=0.8, dash="dashed")
    c.label((2, LIMIT), r"\mu_s = 0.8", pos="above right")
    for r, col in zip(RADII, COLS):
        pts = [(v / 10, lean(v / 10, r)) for v in range(0, 401) if lean(v / 10, r) <= 60]
        c.curve(pts, color=col)
        c.label(pts[-1], rf"R = {r}\ \mathrm{{m}}", pos="right" if r > 5 else "above", color=col)
    assert abs(lean(40, 10) - 51.5) < 0.1 and abs(lean(40, 20) - 32.2) < 0.1
