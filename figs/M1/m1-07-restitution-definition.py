"""M1, Chapter 7, fig:restitution-definition. The two speeds of the definition of e: before, the gap between body 1 and
body 2 closes at |v2i - v1i|; after, it opens at |v2f - v1f|. Drawn for the carts of fig:collision-1d-cases with
e = 0.5: 2.0 and 0 m/s before, 0.5 and 1.5 m/s after."""

from _m1_07 import ball, collide, ground, vel

from phb.figlib import FULL, figure, style, tint

A, B = collide(1.0, 1.0, 2.0, 0.0, 0.5)
assert (A, B) == (0.5, 1.5) and (B - A) / 2.0 == 0.5

ALT = ("Two rows of two balls on a line. Top row, before: ball 1 on the left moves right toward ball 2, and a "
       "double arrow between them is labelled closing speed, the absolute value of v2i minus v1i. Bottom row, after: "
       "both balls move right, ball 2 faster, and a double arrow between them is labelled opening speed, the absolute "
       "value of v2f minus v1f. The coefficient e is the opening speed over the closing speed.")

K = 0.7


@figure("m1-07-restitution-definition", size=(FULL, 2.2), alt=ALT)
def definition(c):
    for y, (x1, x2), (u1, u2), (n1, n2), lab, word in (
            (2.2, (0.6, 3.4), (2.0, 0.0), (r"\mathbf{v}_{1\mathrm{i}}", None),
             r"|v_{2\mathrm{i}} - v_{1\mathrm{i}}|", "before: the gap closes"),
            (0.0, (1.6, 4.4), (A, B), (r"\mathbf{v}_{1\mathrm{f}}", r"\mathbf{v}_{2\mathrm{f}}"),
             r"|v_{2\mathrm{f}} - v_{1\mathrm{f}}|", "after: the gap opens")):
        ground(c, -0.4, 6.4, y)
        r = 0.3
        ball(c, (x1, y + r), r, label="1", fill=tint("accent", 0.8))
        ball(c, (x2, y + r), r, label="2")
        vel(c, (x1, y + 2 * r + 0.5), u1, K, label=n1, pos="above")
        vel(c, (x2, y + 2 * r + 0.5), u2, K, label=n2, pos="above")
        c.arrow((x1 + r + 0.08, y + r), (x2 - r - 0.08, y + r), color="ink", width=style.CTRL, both=True)
        c.label(((x1 + x2) / 2, y + r), lab, pos="above", gap=3)
        c.text((6.6, y + r), word, pos="right")
    c.label((8.2, 1.4), r"e = \frac{|v_{2\mathrm{f}} - v_{1\mathrm{f}}|}{|v_{2\mathrm{i}} - v_{1\mathrm{i}}|}", pos="center")
