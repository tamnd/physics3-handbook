"""S14, Chapter 4, fig:ffa-tied-stones. Galileo's argument of the two tied stones (Two New Sciences, First Day,
Crew and de Salvio 1914, pp. 62 and 63). Suppose, with Aristotle, that a heavier stone falls faster: a large stone
with the speed 8 and a small stone with the speed 4, in Galileo's own numbers. Tie them together. (b) The slow stone
holds back the fast one, so the pair falls at less than 8. (c) The pair is one stone heavier than the large one, so
it falls at more than 8. The two answers cannot both hold, so the assumption is wrong.

The open arrows are the speeds, with lengths in proportion to 8 and 4; the arrows of (b) and (c) only show "less" and
"more", at 6 and 10. Not to scale.
"""

from _s14_02a import open_arrow
from _s14_04a import stone

from phb.figlib import FULL, figure, style

U = 0.12          # length of arrow per unit of speed
TOP = 2.0

ALT = ("Three panels. (a) Under the word apart, a large stone and a small stone side by side. Under the large stone an open arrow "
       "down is marked speed 8, and under the small stone a half as long arrow is marked speed 4. (b) The two "
       "stones tied together with a short rope. One open arrow down, shorter than the arrow of 8 in panel (a), is "
       "marked less than 8. The words over it say: tied: held back. (c) The same tied stones. One "
       "open arrow down, longer than the arrow of 8, is marked more than 8. The words over it say: tied: one heavier stone.")


def arrow_down(c, x, y, speed, label):
    open_arrow(c, (x, y), (x, y - U * speed), w=0.04, head=0.16)
    c.label((x, y - U * speed / 2), label, pos="right", gap=6, math=False)


def tied(c, x):
    stone(c, (x, TOP), s=0.62)
    c.path([(x, TOP - 0.26), (x, TOP - 0.47)], color="ink", width=style.CURVE)
    stone(c, (x, TOP - 0.6), s=0.38)
    return TOP - 0.78


@figure("s14-04-tied-stones", size=(FULL, 2.5), panels=3, share=True, alt=ALT)
def tied_stones(a, b, cc):
    stone(a, (0.45, TOP), s=0.62)
    arrow_down(a, 0.45, TOP - 0.32, 8, "speed 8")
    stone(a, (1.35, TOP - 0.1), s=0.38)
    arrow_down(a, 1.35, TOP - 0.32, 4, "speed 4")
    y = tied(b, 0.6)
    arrow_down(b, 0.6, y, 6, "less than 8")
    b.text((0.85, 2.55), "tied: held back", pos="center")
    y = tied(cc, 0.6)
    arrow_down(cc, 0.6, y, 10, "more than 8")
    cc.text((0.85, 2.55), "tied: one heavier stone", pos="center")
    a.text((0.85, 2.55), "apart", pos="center")
