"""E1, Chapter 8, fig:bsv-lab-setup. The two set-ups of the lab, seen from the side, to scale in centimetres. (a)
lab:bsv-coil-field: the coil of radius 4.5 cm stands on its edge in a cardboard slot, so its centre is 4.5 cm above
the table. The phone, 15 cm by 0.8 cm, lies on a stack of books 4.1 cm high, so that its middle plane is on the axis;
the mark of the sensor is 1.5 cm from its end, and the ruler on the books has its zero in the plane of the coil. (b)
lab:bsv-coil-balance: the lower coil lies on an upside down cup 10 cm high on the scale; the upper coil is taped under
a ruler on two stacks of books, with the planes of the coils d = 1.0 cm apart (assert)."""

from phb.figlib import FULL, figure, style

R = 4.5
TH = 0.8
BOOK = R - TH / 2
assert abs(BOOK + TH / 2 - R) < 1e-12
CUP = 10.0
SCALE = 1.5
LOW = SCALE + CUP + 0.15
UP = LOW + 1.0
assert abs(UP - LOW - 1.0) < 1e-12

ALT = ("(a) A side view: a ring of wire stands on its edge on a table. To its right, a stack of books carries a phone "
       "lying flat, its end near the ring, with a mark for the sensor on the axis of the ring, and a ruler along the "
       "books. The distance z runs from the plane of the ring to the mark. (b) A side view: a kitchen scale carries an "
       "upside down cup with a flat coil on top. A second flat coil hangs just above it, taped under a ruler that rests "
       "on two stacks of books. The gap between the coils is d.")


def books(c, x0, x1, top, n):
    """A stack of n books from the table to the height top, between x0 and x1."""
    h = top / n
    for k in range(n):
        c.path([(x0 + 0.2 * (k % 2), k * h), (x1 - 0.2 * (k % 2), k * h), (x1 - 0.2 * (k % 2), (k + 1) * h),
                (x0 + 0.2 * (k % 2), (k + 1) * h)], color="ink", width=style.CTRL, closed=True, fill="white")


@figure("e1-08-lab-setup", size=(FULL, 2.2), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def setup(a, b):
    a.view(-4.0, 22.0, -1.5, 11.0)
    a.segment((-4.0, 0), (22.0, 0), color="muted", width=style.CTRL)
    a.segment((-3.0, R), (21.0, R), color="muted", width=style.CONSTR, dash="dashed")
    a.region([(-0.15, 0), (0.15, 0), (0.15, 2 * R), (-0.15, 2 * R)], "accent", k=0.6, edge="accent")
    a.path([(-2.5, 0), (2.5, 0), (2.5, 1.2), (-2.5, 1.2)], color="muted", width=style.CTRL, closed=True)
    books(a, 3.0, 21.0, BOOK, 3)
    zs = 4.0
    a.path([(zs - 1.5, BOOK), (zs + 13.5, BOOK), (zs + 13.5, BOOK + TH), (zs - 1.5, BOOK + TH)], color="ink",
           width=style.VECTOR, closed=True, fill="white", layer=2)
    a.point((zs, R), color="accent", r=1.6)
    a.path([(3.0, BOOK), (21.0, BOOK), (21.0, BOOK + 0.25), (3.0, BOOK + 0.25)], color="ink", width=style.CTRL,
           closed=True, fill="white")
    a.text((19.3, BOOK + 0.25), "ruler", pos="above", size="small", gap=2)
    a.arrow((0.0, 8.0), (zs, 8.0), color="ink", width=style.CTRL, both=True)
    a.label((zs / 2, 8.0), "z", pos="above", gap=2)
    a.helper((zs, R), (zs, 8.0))
    a.text((0.0, 2 * R), "coil", pos="above", size="small", gap=3)
    a.text((zs + 10.5, BOOK + TH), "phone", pos="above", size="small", gap=3)
    a.text((12.0, BOOK / 2), "books", pos="center", size="small")
    a.text((zs + 0.4, BOOK + TH), "sensor", pos="above right", size="small", gap=2)
    a.caption = "the field on the axis"

    b.view(-15.0, 15.0, -1.5, 16.5)
    b.segment((-15.0, 0), (15.0, 0), color="muted", width=style.CTRL)
    b.path([(-6.0, 0), (6.0, 0), (6.0, SCALE), (-6.0, SCALE)], color="ink", width=style.CTRL, closed=True,
           fill="white")
    b.path([(-2.5, SCALE), (2.5, SCALE), (3.5, SCALE + CUP), (-3.5, SCALE + CUP)], color="ink", width=style.CTRL,
           closed=True)
    for y in (LOW, UP):
        b.region([(-R, y - 0.15), (R, y - 0.15), (R, y + 0.15), (-R, y + 0.15)], "accent", k=0.3, edge="accent")
    books(b, -14.0, -9.0, UP + 0.4, 4)
    books(b, 9.0, 14.0, UP + 0.4, 4)
    b.path([(-14.0, UP + 0.4), (14.0, UP + 0.4), (14.0, UP + 0.8), (-14.0, UP + 0.8)], color="ink", width=style.CTRL,
           closed=True, fill="white")
    b.arrow((R + 1.2, LOW), (R + 1.2, UP), color="ink", width=style.CTRL, both=True)
    b.label((R + 1.2, (LOW + UP) / 2), "d", pos="right", gap=2)
    b.text((0.0, SCALE / 2), "scale", pos="center", size="small")
    b.text((0.0, SCALE + CUP / 2), "cup", pos="center", size="small")
    b.text((0.0, UP + 0.8), "ruler", pos="above", size="small", gap=2)
    b.text((-R, LOW), "coils", pos="left", size="small", color="accent", gap=4)
    b.caption = "the coil balance"
