"""F5, Chapter 1, fig:gop-units. One impulse in two units, and the bar that a misreading program draws.

The upper bar is 1 lbf s = 4.4482216152605 N s (exact: 0.45359237 kg times 9.80665 m/s²), on a scale of newton
seconds below and of pound-force seconds above. The lower bar is 1 N s, what a program draws when it reads the
number 1 as newton seconds: 1/4.448 = 0.225 of the true impulse (_f5_01).
"""

from _f5_01 import NS_PER_LBFS

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Two horizontal bars over a scale in newton seconds from 0 to 5. The upper bar, labelled 1 lbf s, reaches 4.448. "
       "Above it a second scale in pound-force seconds marks 0, 0.5 and 1, with 1 above the end of the bar. The lower "
       "bar, labelled read as 1 N s, reaches 1, about a quarter of the upper one.")


@figure("f5-01-units", size=(FULL, 1.9), aspect="auto", alt=ALT)
def units(c):
    f = ph.Frame(c, (0, 5), (0, 2.2), box=(0, 0, 4.6, 1.4))
    c.segment(f(0, 0), f(5, 0), color="ink", width=style.AXIS)
    for x in range(6):
        c.tick(f(x, 0), (0, 1))
        c.label(f(x, 0), f"{x}", pos="below", tick=True)
    c.text(f(5, 0), "N s", pos="right")
    for y0, x1, k in ((1.2, NS_PER_LBFS, 0.75), (0.35, 1.0, 0.85)):
        c.polygon([f(0, y0), f(x1, y0), f(x1, y0 + 0.5), f(0, y0 + 0.5)], fill=tint("accent", k), color="ink",
                  width=style.VECTOR)
    c.text(f(NS_PER_LBFS, 1.45), "1 lbf s", pos="right")
    c.text(f(1.0, 0.6), "read as 1 N s", pos="right")
    c.label(f(NS_PER_LBFS, 1.2), "4.448", pos="below right")
    top = 2.05
    c.segment(f(0, top), f(5, top), color="ink", width=style.AXIS)
    for lbf in (0, 0.5, 1):
        x = lbf * NS_PER_LBFS
        c.tick(f(x, top), (0, -1))
        c.label(f(x, top), f"{lbf:g}", pos="above", tick=True)
    c.text(f(5, top), "lbf s", pos="right")
