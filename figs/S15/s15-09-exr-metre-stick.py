"""S15, Chapter 9, fig:trq-exr-metre-stick (exr:trq-metre-stick). A uniform metre stick on a knife edge at its 50.0 cm
mark, seen from the front: 200 g hangs at the 30.0 cm mark and 100 g at the 60.0 cm mark, and a second 100 g hangs on
the right half, with a double arrow that shows that the pupil slides it (MS_* of _s15_09c.py). The mass that slides
is drawn at the 87 cm mark, away from the answer, which is left for the reader. In the drawing 1 unit is 1 m.
"""

from _s15_09b import axis_mark, bar, wedge
from _s15_09c import MS_A, MS_B, MS_C, MS_PIV, MS_XA, MS_XB

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (MS_A, MS_B, MS_C, MS_PIV, MS_XA, MS_XB) == (0.200, 0.100, 0.100, 50.0, 30.0, 60.0)

ALT = ("A metre stick lies level on a triangle knife edge under its 50 cm mark, and a small circle with a dot marks the "
       "top of the knife edge. Marks above the stick read 0, 30, 50, 60 and 100 cm. On threads under the stick hang a "
       "block marked 200 g at the 30 cm mark, a block marked 100 g at the 60 cm mark, and a second block marked "
       "100 g further right, with a double arrow under it that shows it can slide along the stick.")

YS = 0.30          # the top of the stick
T = 0.025          # its thickness
XC = 0.87          # where the mass that slides is drawn (not the answer)


def hang(c, x, w, h, top, label):
    """A block w by h on a thread from the stick at x, its top at `top`, with its label on the right."""
    c.segment((x, YS - T), (x, top), color="ink", width=style.CTRL)
    c.polygon([(x - w / 2, top - h), (x + w / 2, top - h), (x + w / 2, top), (x - w / 2, top)], fill="light",
              color="ink", width=style.VECTOR)
    c.label((x + w / 2, top - h / 2), label, pos="right", gap=3)


@figure("s15-09-exr-metre-stick", size=(3.9, 1.45), alt=ALT)
def metre_stick(c):
    xp = MS_PIV / 100
    ph.ground(c, xp - 0.12, xp + 0.12, 0.0)
    wedge(c, (xp, YS - T), w=0.07, h=YS - T)
    bar(c, 0.0, 1.0, YS, t=T)
    for m, txt in ((0.0, "0"), (MS_XA, "30"), (MS_PIV, "50"), (MS_XB, "60"), (100.0, r"100\,\mathrm{cm}")):
        x = m / 100
        c.segment((x, YS), (x, YS + 0.02), color="ink", width=style.CTRL)
        c.label((x, YS + 0.02), txt, pos="above", gap=2)
    axis_mark(c, (xp, YS - T / 2), r=0.009)
    hang(c, MS_XA / 100, 0.055, 0.065, YS - 0.11, r"200\,\mathrm{g}")
    hang(c, MS_XB / 100, 0.045, 0.05, YS - 0.11, r"100\,\mathrm{g}")
    hang(c, XC, 0.045, 0.05, YS - 0.11, r"100\,\mathrm{g}")
    c.path([(XC - 0.1, 0.09), (XC + 0.1, 0.09)], color="ink", width=style.CTRL, arrow="<->")
    c.view(-0.06, 1.1, -0.02, 0.41)
