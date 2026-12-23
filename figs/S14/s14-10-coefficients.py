"""S14, Chapter 10, fig:frc-coefficients (sec:frc-friction). Typical coefficients of static and kinetic friction for
seven pairs of dry surfaces (COEFFS of _s14_10a.py), from Table 6.1 of OpenStax University Physics 1, Section 6.2
[@ling2016]: two bars for each pair, mu_s in the accent and mu_k in a light tint of it. No values are written on the
bars; the table of the text gives them.
"""

from _s14_10a import COEFFS

from phb.figlib import figure, style
from phb.figlib import physics as ph

ROW, BAR = 0.36, 0.12         # the step between pairs, and the height of one bar

ALT = ("A bar chart of the coefficient of friction, from 0 to 1, for seven pairs of surfaces, one below the other: "
       "rubber on dry concrete, shoes on wood, steel on steel dry, wood on wood, shoes on ice, steel on ice, and "
       "Teflon on steel. Each pair has a dark bar for static friction and a light bar under it for kinetic friction. "
       "The bars are long for rubber on dry concrete and shoes on wood, and short for the pairs with ice and "
       "for Teflon on steel.")


def bar(c, f, y, v, fill):
    p0, p1 = f(0, y), f(v, y)
    c.path([(p0[0], y - BAR / 2), (p1[0], y - BAR / 2), (p1[0], y + BAR / 2), (p0[0], y + BAR / 2)],
           color="ink", width=style.CTRL, closed=True, fill=fill)


@figure("s14-10-coefficients", size=(5.3, 2.6), aspect="auto", alt=ALT)
def coefficients(c):
    n = len(COEFFS)
    top = n * ROW
    f = ph.Frame(c, (0, 1.0), (0, top), box=(0, 0, 3.0, top))
    f.axes("", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), yticks=(), grid=True, over=(0.15, 0.0))
    c.text((1.5, -0.32), "coefficient of friction", pos="below")
    for i, (name, ms, mk) in enumerate(COEFFS):
        y = top - (i + 0.5) * ROW
        bar(c, f, y + BAR / 2 + 0.005, ms, "accent")
        bar(c, f, y - BAR / 2 - 0.005, mk, "accent!35")
        c.text((0.0, y), name, pos="left", gap=5)
    kx, ky = 3.15, top - 0.2
    for k, (fill, word) in enumerate((("accent", "static"), ("accent!35", "kinetic"))):
        yy = ky - k * 0.24
        c.path([(kx, yy - 0.06), (kx + 0.2, yy - 0.06), (kx + 0.2, yy + 0.06), (kx, yy + 0.06)], color="ink",
               width=style.CTRL, closed=True, fill=fill)
        c.text((kx + 0.2, yy), word, pos="right", gap=4)
