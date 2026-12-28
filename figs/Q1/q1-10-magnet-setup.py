"""Q1, Chapter 10, fig:stg-magnet-setup. The two set-ups of the phone and scale lab of @sec:stg-magnet-lab, side views,
not to scale (the magnets are drawn thicker than they are). (a) The field: the phone lies flat, the sensor marked by a
cross a little below its back, and a disc magnet hangs above it at the tip of a clothes peg held by a pile of books;
d runs from the back of the phone to the centre of the magnet, read on a ruler that stands beside the phone. (b) The
force: the second magnet is taped to the flat bottom of an upturned drinking glass on a kitchen scale, which keeps it
away from the steel of the scale; the first magnet hangs above it in the peg with like poles (N) facing, and z runs
between the centres of the magnets.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels, side views. Panel a: a phone lying flat on a table, with a small cross inside it marking the "
       "sensor. Above the cross a disc magnet is held at the tip of a clothes peg fixed to a pile of books. A vertical "
       "ruler stands beside the phone, and a dimension line marks the distance d from the back of the phone to the "
       "centre of the magnet. Panel b: a kitchen scale with an upturned drinking glass on it and a disc magnet taped "
       "to the flat bottom of the glass. Above it a second disc magnet is held at the tip of a clothes peg fixed to a "
       "pile of books, with a dimension line z between the centres of the magnets. The faces of each magnet are "
       "labelled N and S, and in panel b the two N faces point at each other.")

HALF, RAD = 0.15, 0.25


def box(c, x0, y0, x1, y1, fill="light"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="ink", width=style.CTRL)


def magnet(c, yc, n_down):
    """A disc magnet seen side on, centre height yc, the N half below when n_down."""
    for lo, name in ((yc - HALF, "N" if n_down else "S"), (yc, "S" if n_down else "N")):
        box(c, -RAD, lo, RAD, lo + HALF, fill="accent" if name == "N" else "light")
        c.text((0, lo + HALF / 2), name, size="footnotesize", color="white" if name == "N" else "ink")


def peg_and_books(c, yc, top, bx=1.2):
    box(c, RAD, yc - 0.06, bx, yc + 0.06, fill="white")
    c.text(((RAD + bx) / 2, yc + 0.06), "peg", pos="above", size="footnotesize", gap=2)
    h = top / 3
    for k in range(3):
        box(c, bx, k * h, bx + 0.75, (k + 1) * h)
    c.text((bx + 0.375, 1.5 * h), "books", size="footnotesize")


def zdim(c, y0, y1, name="z"):
    c.arrow((-0.45, y0), (-0.45, y1), color="ink", width=style.CTRL, both=True)
    c.label((-0.45, (y0 + y1) / 2), name, pos="left", size="footnotesize", gap=3)
    for y in (y0, y1):
        c.segment((-0.55, y), (-0.27, y), color="muted", width=style.CONSTR, dash="dashed")


@figure("q1-10-magnet-setup", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def magnet_setup(a, b):
    a.segment((-1.75, 0), (2.05, 0), color="ink", width=style.AXIS)
    PH = 0.24
    box(a, -1.4, 0, 0.95, PH)
    a.text((-1.36, PH / 2), "phone", pos="right", size="footnotesize", gap=2)
    a.segment((-0.05, 0.09), (0.05, 0.09), color="ink", width=style.VECTOR)
    a.segment((0, 0.04), (0, 0.14), color="ink", width=style.VECTOR)
    a.text((0.06, 0.09), "sensor", pos="right", size="footnotesize", gap=3)
    ZC = 1.2
    magnet(a, ZC, True)
    a.text((0, ZC + HALF), "magnet", pos="above", size="footnotesize", gap=2)
    peg_and_books(a, ZC, 1.5)
    box(a, -1.65, 0, -1.48, 1.7, fill="white")
    for k in range(1, 17):
        a.segment((-1.48, 0.1 * k), (-1.48 - (0.08 if k % 5 == 0 else 0.04), 0.1 * k), color="ink",
                  width=style.CONSTR)
    a.text((-1.565, 1.7), "ruler", pos="above", size="footnotesize", gap=2)
    zdim(a, PH, ZC, "d")
    a.caption = "the field"
    b.segment((-1.2, 0), (2.25, 0), color="ink", width=style.AXIS)
    box(b, -0.95, 0, 0.95, 0.3)
    b.text((-0.55, 0.15), "scale", size="footnotesize")
    GT = 0.9
    b.polygon([(-0.62, 0.3), (0.62, 0.3), (0.52, GT), (-0.52, GT)], fill="white", color="ink", width=style.CTRL)
    b.segment((-0.533, GT - 0.08), (0.533, GT - 0.08), color="ink", width=style.CTRL)
    b.text((0, 0.55), "glass", size="footnotesize")
    LO, UP = GT + HALF, 1.95
    magnet(b, LO, False)
    T, M, w = GT, GT + 2 * HALF, 0.035
    b.polygon([(-0.48, T), (-0.48, T + w), (-RAD - w, T + w), (-RAD - w, M + w), (RAD + w, M + w), (RAD + w, T + w),
               (0.48, T + w), (0.48, T), (RAD, T), (RAD, M), (-RAD, M), (-RAD, T)], fill="muted", color="ink",
              width=style.CONSTR)
    b.text((RAD + w, M - 0.06), "tape", pos="right", size="footnotesize", gap=4)
    magnet(b, UP, True)
    peg_and_books(b, UP, 2.2, 1.42)
    zdim(b, LO, UP)
    b.caption = "the force"
