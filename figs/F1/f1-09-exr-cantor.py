"""F1, Chapter 9, fig:pwl-exr-cantor. The first four steps k = 0 to 3 of the middle-third Cantor set: at each step the
middle third of every piece is taken away, so step k has 2^k pieces of length 3^-k.
"""

from phb.figlib import WIDE, figure

ALT = ("Four rows of black bars, one under the other, each 3.6 inches wide in all, marked k = 0 to 3. Row k = 0 is one "
       "bar. Row k = 1 has two bars, the outer thirds of the first, with a gap in the middle. Row k = 2 has four "
       "bars and row k = 3 has eight short bars, each time with the middle third of every bar of the row above "
       "taken away.")


def pieces(k):
    out = [(0.0, 1.0)]
    for _ in range(k):
        out = [q for a, b in out for q in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
    return out


@figure("f1-09-exr-cantor", size=(WIDE, 1.6), alt=ALT)
def exr_cantor(c):
    w = 3.6
    for k in range(4):
        y = -k * 0.35
        for a, b in pieces(k):
            c.polygon([(a * w, y), (b * w, y), (b * w, y + 0.09), (a * w, y + 0.09)], fill="ink", color="ink",
                      width=0.3)
        c.text((-0.08, y + 0.045), f"$k = {k}$", pos="left")
