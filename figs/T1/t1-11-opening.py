"""T1, Chapter 11, fig:mxr-opening. A wide rubber band at rest, and stretched fast to four times its length.

A drawing, not a photograph. (a) The band at rest as a flat loop around two pegs, at the temperature of the room.
(b) The same band stretched fast to four times its length, in the false colours of a thermal camera, with a scale
from the room, 22.0 °C, to 23.6 °C. The rise is warming(4) of _t1_11 for an ideal rubber, 1.56 K, shown as about
1.6 K. The stretched band is narrower by the square root of 4, since rubber keeps its volume. Asserted: the rise.
"""

from _t1_11 import RUBBER, rect, warming

from phb.figlib import FULL, figure, style, tint

ROOM = 22.0
RISE = warming(4.0)
assert round(RISE, 1) == 1.6
L0, W0 = 2.0, 0.6               # the loop at rest: its length and its width, in units of the drawing
BAND = 0.14                     # the width of the flat band at rest
SCALE = [tint("series1", 0.55), tint("series1", 0.8), tint("series5", 0.8), tint("series5", 0.5),
         tint("series5", 0.2)]


def flat_loop(c, x0, y0, length, width, band, fill):
    """A flat loop of rubber around two pegs, from (x0, y0) to (x0 + length, y0 + width)."""
    r = width / 2
    c.rounded_rect(x0, y0, x0 + length, y0 + width, r, fill=fill, color="ink", width=style.CTRL)
    c.rounded_rect(x0 + band, y0 + band, x0 + length - band, y0 + width - band, r - band, fill="white",
                   color="ink", width=style.CTRL)
    for x in (x0 + r, x0 + length - r):
        c.circle((x, y0 + r), r - band - 0.03, fill=tint("muted", 0.55), color="ink", width=style.CTRL)


ALT = ("Two drawings of a wide rubber band, one above the other. (a) The band at rest, a short flat loop around "
       "two pegs, in a plain brown. (b) The same band stretched to four times its length around two pegs far "
       "apart, a little narrower. It is drawn in the false colours of a thermal camera: the band glows a warm "
       "red against the dark blue of the room. A colour scale beside it runs from 22.0 degrees Celsius at the "
       "bottom to 23.6 at the top.")


@figure("t1-11-opening", size=(FULL, 2.2), panels=2, cols=1, alt=ALT)
def opening(a, b):
    flat_loop(a, 0.0, 0.0, L0, W0, BAND, RUBBER)
    a.caption = "at rest"
    rect(b, -0.2, -0.25, 8.6, 0.65, fill=SCALE[0], color="ink", width=style.CTRL)
    w, band = W0 / 2 ** 0.5, BAND / 2 ** 0.5
    flat_loop(b, 0.0, 0.2 - w / 2, 4 * L0, w, band, SCALE[-1])
    for k, col in enumerate(SCALE):
        rect(b, 9.0, -0.25 + 0.18 * k, 9.25, -0.07 + 0.18 * k, fill=col, color=col, width=style.CTRL)
    rect(b, 9.0, -0.25, 9.25, 0.65, color="ink", width=style.CTRL)
    b.label((9.25, -0.16), rf"{ROOM:.1f}\,^\circ\mathrm{{C}}", pos="right", gap=3)
    b.label((9.25, 0.56), rf"{ROOM + RISE:.1f}\,^\circ\mathrm{{C}}", pos="right", gap=3)
    b.caption = "stretched fast"
