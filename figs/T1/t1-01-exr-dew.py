"""T1, Chapter 1, fig:tem-exr-dew. When the vapour in the jar of lab:tem-jar-zero condenses.

For exr:tem-lab-dew. The curve: the saturated vapour pressure of water over liquid water, Buck's formula
p = 0.61121 exp((18.678 - t/234.5) (t / (257.14 + t))) kPa, from 0 to 30 °C. The line: the vapour of air at 20 °C and
50 % humidity, 1.169 kPa, sealed at 70 °C and cooled with no condensation, 1.169 (t + 273.15)/343.15 kPa (the glass
neglected). Asserted: the line gives 0.93 kPa at 0.3 °C where the curve gives 0.62, and they cross between 6 and
7 °C; the crossing is not marked, the reader finds it.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def psat(t):
    return 0.61121 * math.exp((18.678 - t / 234.5) * (t / (257.14 + t)))


def vap(t):
    return 1.169 * (t + 273.15) / 343.15


assert round(vap(0.3), 2) == 0.93 and round(psat(0.3), 2) == 0.62
assert vap(6.0) > psat(6.0) and vap(7.0) < psat(7.0)

ALT = ("A graph of pressure in kilopascals, from 0 to 4.5, against the Celsius temperature, from 0 to 30. A curve, "
       "the saturated vapour pressure of water, rises ever faster from 0.6 at 0 degrees to 4.2 at 30 degrees. A "
       "nearly flat line, the pressure of the water vapour sealed in the jar, falls slowly from 1.03 at 30 degrees "
       "to 0.93 at 0 degrees and crosses the curve at a few degrees above zero.")


@figure("t1-01-exr-dew", size=(WIDE, 2.4), alt=ALT)
def exr_dew(c):
    f = ph.Frame(c, (0, 30), (0, 4.5), box=(0, 0, 3.2, 2.0))
    f.axes(r"\theta", "p", r"^\circ C", "kPa", xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[0, 1, 2, 3, 4], over=0.15)
    f.curve(psat, 0, 30, color="accent", width=style.CURVE)
    f.curve(vap, 0, 30, color="ink", width=style.VECTOR)
    c.text(f(20, psat(20)), "saturated", pos="above left", gap=6, size="footnotesize")
    c.text(f(22, vap(22)), "sealed vapour", pos="above", gap=3, size="footnotesize")
