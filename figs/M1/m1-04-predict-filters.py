"""M1, Chapter 4, fig:predict-filters. The Predict question: one coffee filter and a stack of four, dropped together
from 2 m."""

from _m1_04 import ground

from phb.figlib import HALF, figure, style, tint

ALT = ("One paper coffee filter and a stack of four nested filters are held side by side 2 metres above the floor, "
       "ready to drop. A question mark asks which one lands first, and how much sooner.")


def cup(c, x, y, n, w=0.9, h=0.45):
    """A coffee filter seen from the side: a cup with a flat base, fluted; n nested filters make a thicker wall."""
    for i in range(n):
        d = 0.05 * i
        c.polygon([(x - w / 2 + 0.12, y - d), (x + w / 2 - 0.12, y - d), (x + w / 2, y + h - d), (x - w / 2, y + h - d)],
                  fill=tint("series2", 0.82), color="ink", width=style.CTRL)
    for k in range(-2, 3):
        c.segment((x + 0.14 * k * 0.8, y - 0.05 * (n - 1)), (x + 0.2 * k, y + h - 0.05 * (n - 1)), color="muted",
                  width=style.CONSTR)


@figure("m1-04-predict-filters", size=(HALF, 2.3), alt=ALT)
def predict(c):
    ground(c, -1.6, 1.8, 0)
    cup(c, -0.7, 4.0, 1)
    cup(c, 0.9, 4.0, 4)
    c.text((-0.7, 3.7), "one filter", pos="below", size="footnotesize")
    c.text((0.9, 3.7), "four filters", pos="below", size="footnotesize")
    c.arrow((-1.4, 4.2), (-1.4, 0.05), color="muted", width=style.CTRL, both=True)
    c.label((-1.4, 2.1), "2\\,\\mathrm{m}", pos="left", size="footnotesize")
    c.text((0.1, 1.6), "?", pos="center", size="Large")
