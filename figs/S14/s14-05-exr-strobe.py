"""S14, Chapter 5, fig:tdm-exr-strobe (exr:tdm-strobe-photo). A made-up strobe photo of a ball that rolls off a table
horizontally at 1.25 m/s, seen from the side, with a flash every 0.04 s and no air. Two rulers in centimetres give the
place of each picture: x across from the first picture and y down from it. The places are 125 t across and
g t^2 / 2 down, for t = 0 to 0.24 s, read to the nearest 0.1 cm (EXR_X, EXR_Y of _s14_05b): the readings scatter by
up to 0.1 cm about these values, as readings do. A table beside the drawing gives the seven readings.
"""

from _s14_04a import ball
from _s14_05b import EXR_DT, EXR_X, EXR_Y

from phb.figlib import figure, style

W = 1.0           # the width of a ruler, in cm of the drawing
TX = 40.0         # the x of the first column of the table
DX = 7.5          # the space between the columns
DY = 3.9          # the space between the rows

ALT = ("Seven balls, seen from the side, lie along a curve that starts level at the upper left and bends down "
       "more and more to the right. A ruler in centimetres from 0 to 32 lies across the top, and a second ruler "
       "from 0 to 30 runs down the left side. Words above say: a flash every 0.04 s. A table on the right gives t "
       "in seconds, x in centimetres and y in centimetres for each ball: 0, 0, 0; 0.04, 5.1, 0.8; 0.08, 10.0, "
       "3.1; 0.12, 15.0, 7.1; 0.16, 20.1, 12.6; 0.20, 25.0, 19.6; 0.24, 30.0, 28.3.")


def hruler(c, y, length):
    c.rounded_rect(-0.5, y, length + 0.5, y + W, 0.1, color="ink", width=style.CTRL, fill="muted!20")
    for k in range(int(length) + 1):
        h = 0.55 if k % 5 == 0 else 0.3
        c.path([(k, y), (k, y + h)], color="ink", width=style.CONSTR)
        if k % 10 == 0:
            c.label((k, y + W), f"{k}", pos="above", size="footnotesize", tick=True, gap=2)


def vruler(c, x, length):
    c.rounded_rect(x - W, -length - 0.5, x, 0.5, 0.1, color="ink", width=style.CTRL, fill="muted!20")
    for k in range(int(length) + 1):
        h = 0.55 if k % 5 == 0 else 0.3
        c.path([(x, -k), (x - h, -k)], color="ink", width=style.CONSTR)
        if k % 10 == 0:
            c.label((x - W, -k), f"{k}", pos="left", size="footnotesize", tick=True, gap=2)


@figure("s14-05-exr-strobe", size=(4.6, 2.8), alt=ALT)
def exr_strobe(c):
    hruler(c, 1.6, 32)
    vruler(c, -1.6, 30)
    c.label((33.0, 2.1), "x", pos="right", gap=3)
    c.label((-2.1, -31.0), "y", pos="below", gap=3)
    c.text((16.0, 5.6), r"a flash every 0.04 s", pos="center")
    for x, y in zip(EXR_X, EXR_Y):
        ball(c, (x, -y), r=0.6)
    heads = [r"t\;(\mathrm{s})", r"x\;(\mathrm{cm})", r"y\;(\mathrm{cm})"]
    for j, h in enumerate(heads):
        c.label((TX + j * DX, 0.0), h, pos="center")
    c.path([(TX - 3.5, -1.6), (TX + 2 * DX + 3.5, -1.6)], color="ink", width=style.CONSTR)
    for k, (x, y) in enumerate(zip(EXR_X, EXR_Y)):
        row = -(k + 1) * DY
        for j, v in enumerate((f"{k * EXR_DT:.2f}", f"{x:.1f}", f"{y:.1f}")):
            c.label((TX + j * DX, row), v, pos="center")
