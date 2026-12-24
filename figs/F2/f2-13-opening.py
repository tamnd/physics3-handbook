"""F2, Chapter 13, fig:rpt-opening. Five ways to write the value of g from the lab of Chapter 12.

On the left each statement as it is written; on the right what it says on a line of g from 9.78 to 9.86 m/s^2. A
bare value and a value with every digit are dots. A bar of +- 0.01 whose meaning is not stated and an expanded
uncertainty without its coverage factor are dashed bars. The complete statement, with U, k = 2 and p of about 95
percent, is a solid bar, and below it the same result in the concise notation.
"""

from _f2_13 import LG, LG_U, LG_UX

from phb.figlib import FULL, figure, style

assert f"{LG:.9f}" == "9.822150034" and f"{LG_UX:.3f}" == "0.029" and f"{LG_U:.3f}" == "0.014"

# (text, value, half-width of the bar or None, solid)
ROWS = ((r"\text{(a)}\quad g = 9.8\ \mathrm{m/s^2}", 9.8, None, False),
        (r"\text{(b)}\quad g = 9.822150034\ \mathrm{m/s^2}", LG, None, False),
        (r"\text{(c)}\quad g = 9.82 \pm 0.01\ \mathrm{m/s^2}", 9.82, 0.01, False),
        (r"\text{(d)}\quad g = (9.822 \pm 0.029)\ \mathrm{m/s^2}", 9.822, 0.029, False),
        (r"\text{(e)}\quad g = (9.822 \pm 0.029)\ \mathrm{m/s^2},\ k = 2,\ p \approx 95\ \%", 9.822, 0.029, True))
CONCISE = r"g = 9.822(14)\ \mathrm{m/s^2}"
YS = (2.5, 2.0, 1.5, 1.0, 0.5)
G0, G1, X0, X1 = 9.78, 9.86, 4.1, 6.3

ALT = ("Five lines of text on the left, labelled a to e, each with a mark on a horizontal line of g from 9.78 to 9.86 "
       "metres per second squared on the right. (a) g = 9.8 metres per second squared, a grey dot at 9.80. (b) g = "
       "9.822150034, a grey dot at 9.822. (c) g = 9.82 plus or minus 0.01, a dashed grey bar from 9.81 to 9.83. (d) g "
       "= 9.822 plus or minus 0.029 in brackets, a dashed grey bar from 9.793 to 9.851. (e) The same with k = 2 and p "
       "about 95 percent, a solid coloured bar over the same range. Under line e is written g = 9.822(14) metres per "
       "second squared.")


def X(g):
    return X0 + (g - G0) / (G1 - G0) * (X1 - X0)


@figure("f2-13-opening", size=(FULL, 2.0), aspect="auto", alt=ALT)
def opening(c):
    for (txt, g, w, solid), y in zip(ROWS, YS):
        c.label((0.0, y), txt, pos="right")
        color = "accent" if solid else "muted"
        if w is not None:
            c.segment((X(g - w), y), (X(g + w), y), color=color, width=style.CURVE,
                      dash="solid" if solid else "dashed")
            for e in (g - w, g + w):
                c.segment((X(e), y - 0.08), (X(e), y + 0.08), color=color, width=style.VECTOR)
        c.point((X(g), y), color=color, r=2.0)
    c.label((0.37, YS[-1] - 0.42), CONCISE, pos="right")
    y = 0.0
    c.segment((X0 - 0.1, y), (X1 + 0.1, y), color="ink", width=style.AXIS)
    for g, s in ((9.78, "9.78"), (9.80, "9.80"), (9.82, "9.82"), (9.84, "9.84"), (9.86, "9.86")):
        c.tick((X(g), y))
        c.label((X(g), y), s, pos="below", tick=True)
    c.label((X1 + 0.1, y), r"g\ (\mathrm{m/s^2})", pos="right")
