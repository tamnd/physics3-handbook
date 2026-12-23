"""E3, Chapter 4, fig:opi-f-stops. To scale, in mm: the openings of a lens with f = 50 mm at the full stops f/1.4 to
f/16, circles of diameter D = f/N = 35.7, 25.0, 17.9, 12.5, 8.9, 6.3, 4.5 and 3.1 mm (one decimal, rounded half up,
asserted). The centres lie on one line, at least 20.5 mm apart so that the numbers under them keep clear. Seven stops
from f/1.4 to f/16 let in 2^-7 = 1/128 of the light.
"""

from decimal import ROUND_HALF_UP, Decimal

from _e3_04 import W
from phb.figlib import figure, style

F = 50.0
STOPS = ["1.4", "2", "2.8", "4", "5.6", "8", "11", "16"]
D = [F / float(n) for n in STOPS]
SHOWN = [str(Decimal(repr(d)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)) for d in D]
assert SHOWN == ["35.7", "25.0", "17.9", "12.5", "8.9", "6.3", "4.5", "3.1"]
assert len(STOPS) - 1 == 7 and 2 ** 7 == 128
GAP, STEP = 4.0, 20.5

ALT = ("Eight circles in a row, drawn to scale, the openings of a lens of focal length 50 millimetres at f/1.4, 2, "
       "2.8, 4, 5.6, 8, 11 and 16. Their diameters, written under them, are 35.7, 25.0, 17.9, 12.5, 8.9, 6.3, 4.5 "
       "and 3.1 millimetres. Each circle has half the area of the one before it.")


@figure("e3-04-f-stops", size=(W(1.0), 1.45), alt=ALT)
def f_stops(c):
    x = 0.0
    xs = []
    for k, d in enumerate(D):
        if k:
            x += max((D[k - 1] + d) / 2 + GAP, STEP)
        xs.append(x)
    top, bottom = max(D) / 2 + 1.5, -max(D) / 2 - 1.5
    for x, d, n, s in zip(xs, D, STOPS, SHOWN, strict=True):
        c.circle((x, 0.0), d / 2, color="ink", width=style.VECTOR, fill="accent!15")
        c.text((x, top), f"f/{n}", pos="above")
        c.label((x, bottom), rf"{s}\ \mathrm{{mm}}", pos="below")
