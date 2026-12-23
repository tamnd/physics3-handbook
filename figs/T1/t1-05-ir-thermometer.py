"""T1, Chapter 5, fig:htr-ir-thermometer. An infrared thermometer reads a bright steel pan and a tape on it.

The pan holds water at 80 degrees C. With eps = 0.10, a room at 20 degrees C and the device set to 0.95, the balance
eps T^4 + (1 - eps) T_r^4 = 0.95 T_i^4 + 0.05 T_r^4 gives a reading of 28 degrees C (asserted). The tape has 0.95 and
reads 80. The coloured arrow is the radiation of the pan, the grey ones the reflected radiation of the room; their widths
show the shares.
"""

from _t1_05 import rect

from phb.figlib import FULL, figure, style, tint

TR, T = 293.15, 353.15
assert round((0.10 * (T ** 4 - TR ** 4) / 0.95 + TR ** 4) ** 0.25 - 273.15) == 28
ALT = ("Two sketches of an infrared thermometer that points at the side of a pan of hot water. (a) The pan is "
       "bare, bright steel. A thin arrow from the pan and two thick arrows, which come from the room and are "
       "reflected by the steel, reach the lens, and the display shows 28 degrees Celsius. (b) A piece of tape "
       "sticks on the pan. A thick arrow goes from the tape to the lens, and the display shows 80 degrees.")


def gun(c, words):
    """The device on the right, its lens at (1.45, 0.62)."""
    c.polygon([(1.45, 0.5), (1.45, 0.74), (2.2, 0.74), (2.2, 0.5), (2.12, 0.5), (2.2, 0.02), (1.98, 0.02), (1.9, 0.5)],
              fill=tint("muted", 0.7), color="ink", width=style.CTRL)
    c.rounded_rect(1.58, 0.82, 2.28, 1.1, 0.04, fill="white", color="ink", width=style.CTRL)
    c.path([(1.93, 0.82), (1.93, 0.74)], color="ink", width=style.CTRL)
    c.label((1.93, 0.96), words, pos="center", size="small")


def pan(c):
    rect(c, 0, 0.0, 0.62, 0.95, fill=tint("series1", 0.85), color=None)
    c.path([(0, 1.2), (0, 0), (0.62, 0), (0.62, 1.2)], color="ink", width=1.6)
    c.path([(0, 0.95), (0.62, 0.95)], color="series1", width=style.CTRL)
    c.label((0.31, 0.45), r"80\ {}^\circ\mathrm{C}", pos="center", size="small")


@figure("t1-05-ir-thermometer", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def thermometer(a, b):
    for c in (a, b):
        c.view(-0.04, 2.3, -0.22, 1.5)
    pan(a)
    gun(a, r"28\ {}^\circ\mathrm{C}")
    a.arrow((0.68, 0.62), (1.4, 0.62), color="series2", width=style.VECTOR)
    for y0, y1, y2 in ((1.45, 0.72, 0.68), (-0.2, 0.52, 0.56)):
        a.path([(1.2, y0), (0.66, y1)], color="muted", width=style.CURVE)
        a.path([(0.66, y1), (1.4, y2)], color="muted", width=style.CURVE, arrow="->")
    a.text((1.2, 1.45), "from the room", pos="right", gap=3, size="small")
    a.caption = "bright steel"
    pan(b)
    gun(b, r"80\ {}^\circ\mathrm{C}")
    rect(b, 0.62, 0.45, 0.69, 0.79, fill=tint("series2", 0.5), color="ink", width=style.CTRL)
    b.arrow((0.74, 0.62), (1.4, 0.62), color="series2", width=2.2)
    b.path([(0.70, 0.8), (0.86, 1.42)], color="ink", width=style.CTRL)
    b.text((0.86, 1.42), "paper tape", pos="right", gap=3, size="small")
    b.caption = "tape on the steel"
