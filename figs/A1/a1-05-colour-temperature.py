"""A1, Chapter 5, fig:spc-colour-temperature. The colour of the light of a black body against its temperature, from
1000 K to 12 000 K: Planck's law (eq:spc-planck) times the CIE 1931 colour matching functions, into sRGB, each slice
scaled to full brightness (blackbody_colour of _a1_05). The marks are a lamp filament (2800 K), Betelgeuse (3650 K,
levesque2005), the Sun (5772 K, prsa2016) and Rigel (12 000 K, przybilla2006).

The program checks that the colour turns from red (red channel far above blue) at 1000 K to blue-white (blue channel
the largest) at 12 000 K.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_05 as s

LO, HI = 1000.0, 12000.0
MARKS = (("lamp filament", 2800.0, 1), ("Betelgeuse", 3650.0, 0), ("Sun", s.T_SUN, 0), ("Rigel", 12000.0, 0))


def rgb(t: float) -> tuple[int, int, int]:
    h = s.blackbody_colour(t)
    return int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16)


assert rgb(1000.0)[0] == 255 and rgb(1000.0)[2] < 40
assert rgb(12000.0)[2] == 255 and rgb(12000.0)[0] < 255

ALT = ("A horizontal strip of colour against the temperature of a black body from 1000 to 12 000 kelvin. It runs from "
       "deep red at 1000 kelvin through orange and pale yellow to white near 6000 kelvin and pale blue at 12 000 "
       "kelvin. Marks above the strip show a lamp filament at 2800 kelvin, Betelgeuse at 3650 kelvin, the Sun at "
       "5772 kelvin and Rigel at 12 000 kelvin.")


@figure("a1-05-colour-temperature", size=(FULL, 1.25), aspect="auto", alt=ALT)
def colour_temperature(c):
    f = ph.Frame(c, (LO, HI), (0.0, 1.6), box=(0, 0, 9.0, 1.5))
    n = 440
    w = (HI - LO) / n
    for i in range(n):
        a = LO + i * w
        b = min(HI, a + 1.35 * w)
        c.path([f(a, 0), f(b, 0), f(b, 0.6), f(a, 0.6)], color=None, closed=True, fill=s.blackbody_colour(a + w / 2),
               layer=1)
    c.path([f(LO, 0), f(HI, 0), f(HI, 0.6), f(LO, 0.6)], color="ink", width=style.AXIS, closed=True)
    for t in range(1000, 12001, 1000):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t:d}" if t < 10000 else rf"{t // 1000:d}\,000", pos="below", size="footnotesize",
                gap=2.6, tick=True)
    c.label(f(HI, 0), r"T\ (\mathrm{K})", pos="right", gap=4)
    for name, t, row in MARKS:
        top = 0.95 + 0.45 * row
        c.path([f(t, 0.6), f(t, top)], color="ink", width=style.CTRL)
        c.text(f(t, top), name, pos="above" if t < HI else "above left", gap=1.5, size="footnotesize")
