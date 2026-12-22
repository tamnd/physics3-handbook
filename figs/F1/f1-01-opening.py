"""F1, Chapter 1, fig:fer-opening. Fermi's estimate at the Trinity test: (a) the site, not to scale, with the fireball,
the blast front, the base camp 16 km away and the 40 s that the front took; (b) the pieces of paper that he dropped
from about 1.8 m, and the 2.5 m that they moved as the front passed.

The numbers are those of Fermi's account (refs/fermi1945.yaml).
"""

from phb.figlib import FULL, figure, style, tint

ALT = ("Two panels. Panel a, not to scale: on the left, a fireball over the ground, marked bomb; three arcs of the "
       "blast front spread from it to the right; on the right, a small figure marked base camp. An arrow along the "
       "ground between them reads 16 km, and the words over the arcs read: the front arrives after 40 s. Panel b: a "
       "standing person, with an arrow marked 1.8 m for the height from which the papers fall. A dashed line shows a "
       "paper that falls straight down, before or after the front. A curved arrow shows a paper that falls while "
       "the front passes and lands further from the bomb; an arrow along the ground between the two papers reads "
       "2.5 m. An arrow at the top points away from the bomb and is marked blast front.")


def person(c, x, h=1.8, color="ink"):
    """A standing figure of height h with its feet at (x, 0)."""
    head = 0.13 * h
    c.circle((x, h - head), head, color=color, width=0.8)
    c.path([(x, h - 2 * head), (x, 0.47 * h)], color=color, width=0.9)
    c.path([(x - 0.18 * h, 0), (x, 0.47 * h), (x + 0.18 * h, 0)], color=color, width=0.9)
    c.path([(x - 0.2 * h, 0.55 * h), (x, 0.75 * h), (x + 0.25 * h, 0.95 * h)], color=color, width=0.9)
    return (x + 0.25 * h, 0.95 * h)            # the hand that drops the paper


@figure("f1-01-opening", size=(FULL, 2.5), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def opening(a, b):
    # (a) the site, in arbitrary units, 10 across
    a.path([(-0.4, 0), (10.4, 0)], color="ink", width=style.AXIS)
    a.circle((0.9, 1.3), 0.75, color="accent", width=0.8, fill=tint("accent", 0.55))
    a.path([(0.9, 0), (0.9, 0.55)], color="accent", width=2.5)
    a.text((0.9, 2.05), "bomb", pos="above")
    for r in (2.6, 4.4, 6.2):
        a.arc((0.9, 0), r, 8, 75, color="accent", width=0.8, dash="dashed")
    a.text((6.0, 6.7), "the front arrives after 40 s", pos="center")
    person(a, 9.3, h=1.3)
    a.text((9.3, 1.35), "base camp", pos="above")
    a.arrow((1.0, -0.45), (9.2, -0.45), both=True, width=0.6)
    a.text((5.1, -0.45), "16 km", pos="below")
    a.caption = "the test site, not to scale"
    # (b) the papers, in metres
    b.path([(-0.6, 0), (4.4, 0)], color="ink", width=style.AXIS)
    hand = person(b, 0.0)
    b.arrow((-0.45, 0), (-0.45, hand[1]), both=True, width=0.6)
    b.text((-0.5, hand[1] / 2), "1.8 m", pos="left")
    hx, hy = hand
    b.path([(hx, hy), (hx, 0.05)], color="muted", width=0.6, dash="dashed")
    b.path([(hx, hy), (hx + 0.6, hy - 0.4), (hx + 1.6, hy - 1.0), (hx + 2.5, 0.05)], color="accent", width=0.9,
           arrow="->", smooth=True)
    for p in ((hx, 0.02), (hx + 2.5, 0.02)):
        b.polygon([(p[0] - 0.1, p[1]), (p[0] + 0.1, p[1]), (p[0] + 0.1, p[1] + 0.04), (p[0] - 0.1, p[1] + 0.04)],
                  fill="ink", color="ink", width=0.3)
    b.arrow((hx, -0.3), (hx + 2.5, -0.3), both=True, width=0.6)
    b.text((hx + 1.25, -0.3), "2.5 m", pos="below")
    b.arrow((1.6, 2.35), (3.6, 2.35), color="accent", width=1.0)
    b.text((2.6, 2.35), "blast front", pos="above", color="accent")
    b.caption = "the papers"
