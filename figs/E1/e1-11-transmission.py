"""E1, Chapter 11, fig:lac-transmission. (a) The grid as a chain: a generator, a transformer that raises the voltage
to 400 kV for the long line, transformers near the town that lower it in steps, and a house at 230 V. (b) The fraction
P R / V^2 of the power lost in a line of R = 5.0 ohm that carries P = 10 MW, against the RMS voltage V of the line from
10 kV to 1000 kV, on log scales: a line of slope -2. The dots are the two voltages of ex:lac-line: 10 kV, where half
the power is lost (5.0 MW), and 400 kV, where 3.1 kW is lost, the fraction 3.1e-4."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

P, R = 10e6, 5.0


def lost(v):
    return P * R / np.asarray(v, float) ** 2


assert float(lost(10e3)) == 0.5 and round(float(lost(400e3)) * P) == 3125

ALT = ("Two panels. The first is a chain from left to right: a generator, a transformer that raises the voltage, a "
       "long line at 400 kilovolts held up by towers, two transformers that lower the voltage in steps, and a house at "
       "230 volts. The second is a graph on log scales of the fraction of the power lost in the line against the "
       "voltage of the line, from 10 to 1000 kilovolts. It is a straight falling line of slope minus 2, with a dot at "
       "10 kilovolts, where the fraction is 0.5, and a dot at 400 kilovolts, where it is 3 parts in 10 thousand.")


def transformer_mark(c, x, y, r=0.16):
    """Two touching circles, the sign of a transformer."""
    c.circle((x - 0.7 * r, y), r, color="ink", width=style.VECTOR, fill="white")
    c.circle((x + 0.7 * r, y), r, color="ink", width=style.VECTOR)


def tower(c, x, y, h=0.6):
    c.path([(x - 0.12, y), (x, y + h), (x + 0.12, y)], color="muted", width=style.CTRL)
    c.segment((x - 0.14, y + 0.75 * h), (x + 0.14, y + 0.75 * h), color="muted", width=style.CTRL)


@figure("e1-11-transmission", size=(FULL, 2.1), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def transmission(a, b):
    y = 0.75
    a.circle((0, y), 0.22, color="ink", width=style.VECTOR)
    a.label((0, y), r"\mathrm{G}", pos="center")
    a.segment((0.22, y), (0.4, y), color="ink", width=style.VECTOR)
    transformer_mark(a, 0.56, y)
    for x in (1.1, 1.75, 2.4):
        tower(a, x, 0)
    a.segment((0.72, y), (2.8, y), color="ink", width=style.VECTOR)
    a.label((1.75, y), r"400\ \mathrm{kV}", pos="above")
    transformer_mark(a, 2.96, y)
    a.segment((3.12, y), (3.4, y), color="ink", width=style.VECTOR)
    transformer_mark(a, 3.56, y)
    a.segment((3.72, y), (3.95, y), color="ink", width=style.VECTOR)
    a.path([(3.95, 0.55), (4.35, 0.55), (4.35, 0.95), (4.15, 1.15), (3.95, 0.95)], color="ink", width=style.VECTOR,
           closed=True)
    a.label((4.15, 0.55), r"230\ \mathrm{V}", pos="below")
    a.text((0, y - 0.25), "generator", pos="below", size="small")
    a.text((0.56, y + 0.2), "up", pos="above", size="small")
    a.text((3.26, y + 0.2), "down", pos="above", size="small")
    a.text((1.75, -0.05), "long line", pos="below", size="small")
    a.caption = "the grid"

    f = ph.Frame(b, (1, 3), (-5, 0.6), box=(0, 0, 2.2, 1.8))
    f.axes(r"V", r"P_\mathrm{lost}/P", xunit="kV", xticks=[1, 2, 3], xticklabels=["10", "100", "1000"],
           yticks=[-5, -4, -3, -2, -1, 0], yticklabels=[f"10^{{{e}}}" if e else "1" for e in range(-5, 1)],
           over=(0.2, 0.15))
    f.curve(lambda lv: math.log10(float(lost(10 ** lv * 1e3))), 1, 3, color="accent")
    f.point(1, math.log10(0.5), r"5.0\ \mathrm{MW}", pos="above right", r=2.2)
    f.point(math.log10(400), math.log10(float(lost(400e3))), r"3.1\ \mathrm{kW}", pos="above right", r=2.2)
    b.text(f(1.25, -3.0), "slope $-2$", pos="below right", color="accent")
    b.caption = "the loss in the line"
