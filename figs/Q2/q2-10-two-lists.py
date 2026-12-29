"""Q2, Chapter 10, fig:idp-two-lists. The states of two particles that share two states a and b.
"""

from phb.figlib import FULL, figure, style

ALT = ("Each state of the pair is a box with two lines, a below and b above. Picture a: four boxes with the particles 1 and 2 as "
       "numbered circles. Both are in a, both in b, 1 in a and 2 in b, and the other way round. Picture b: three boxes with "
       "red dots without numbers: both in a, both in b, one in each. Picture c: one box with one black dot in a and one in b.")
W, H = 1.25, 1.35


def box(c, k, low, high, color):
    x, y = (k % 2) * (W + 0.25), -(k // 2) * (H + 0.25)
    c.path([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], color="muted", width=style.CTRL, closed=True)
    for v, who in ((0.33, low), (1.0, high)):
        c.segment((x + 0.14, y + v), (x + W - 0.14, y + v), color="ink", width=style.VECTOR)
        for i, n in enumerate(who):
            p = (x + W / 2 + 0.42 * (i - (len(who) - 1) / 2), y + v + (0.17 if n else 0.0))
            if n:
                c.circle(p, 0.15, color="ink", width=style.AXIS, fill="white")
                c.label(p, n, pos="center", size="footnotesize")
            else:
                c.point(p, color=color, r=3.0)


@figure("q2-10-two-lists", size=(FULL, 2.3), panels=3, share=True, alt=ALT)
def lists(a, b, c):
    none = ("", "")
    many = ((a, "ink", ((("1", "2"), ()), ((), ("1", "2")), (("1",), ("2",)), (("2",), ("1",)))),
            (b, "accent", ((none, ()), ((), none), (("",), ("",)))),
            (c, "ink", ((("",), ("",)),)))
    for p, color, states in many:
        for k, (low, high) in enumerate(states):
            box(p, k, low, high, color)
        for r in range((len(states) + 1) // 2):
            for v, n in ((0.33, "a"), (1.0, "b")):
                p.label((-0.06, v - r * (H + 0.25)), n, pos="left", gap=3)
        p.view(-0.5, 2 * W + 0.4, -H - 0.35, H + 0.1)
    a.caption, b.caption, c.caption = "two that differ", "two bosons", "two fermions"
