"""A1, Chapter 4, fig:tel-exr-sensor. The camera sensor of @exr:tel-moon-sensor, to scale, with a few pixels
enlarged.

The sensor is 23.5 mm by 15.6 mm and its pixels are 3.76 micrometres wide. The program draws the sensor with a scale
bar of 5 mm and a box of 5 by 5 pixels enlarged 600 times. The figure gives no image of the Moon, since the exercise
asks for its size.
"""

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

W, H = 23.5, 15.6                     # mm
PIXEL = 3.76e-3                       # mm
ZOOM = 600
assert round(5 * PIXEL * ZOOM, 2) == 11.28

ALT = ("A camera sensor drawn to scale as a grey rectangle 23.5 millimetres wide and 15.6 millimetres high, with a "
       "scale bar of 5 millimetres. Beside it, a square of 5 by 5 pixels enlarged 600 times, each pixel 3.76 "
       "micrometres wide.")


@figure("a1-04-exr-sensor", size=(WIDE, 1.9), alt=ALT)
def sensor(c):
    c.path([(0, 0), (W, 0), (W, H), (0, H)], color="ink", width=0.8, closed=True, fill=tint("muted", 0.8))
    ph.dimension(c, (0, -1.2), (W, -1.2), None)
    c.label((W / 2, -1.2), r"23.5\ \mathrm{mm}", pos="below", gap=2)
    ph.dimension(c, (-1.2, 0), (-1.2, H), None)
    c.label((-1.2, H / 2), r"15.6\ \mathrm{mm}", pos="left", gap=2)
    c.path([(1, H + 1.2), (6, H + 1.2)], color="ink", width=1.0)
    c.text((3.5, H + 1.2), "5 mm", pos="above", gap=1.5)
    s = PIXEL * ZOOM
    x0, y0 = W + 4.0, 2.0
    for i in range(5):
        for j in range(5):
            c.path([(x0 + i * s, y0 + j * s), (x0 + (i + 1) * s, y0 + j * s), (x0 + (i + 1) * s, y0 + (j + 1) * s),
                    (x0 + i * s, y0 + (j + 1) * s)], color="ink", width=0.4, closed=True,
                   fill=tint("muted", 0.85 if (i + j) % 2 else 0.7))
    ph.dimension(c, (x0, y0 - 1.0), (x0 + s, y0 - 1.0), None)
    c.label((x0 + s / 2, y0 - 1.0), r"3.76\ \mu\mathrm{m}", pos="below", gap=2)
    c.text((x0 + 2.5 * s, y0 + 5 * s), "pixels, enlarged", pos="above", gap=2)
