"""Q2, Chapter 10, fig:idp-two-ways. Two atoms from A and B land at 1 and 2, in two ways.
"""

from phb.figlib import FULL, figure, style

ALT = ("Two pictures with the places A and B on the left, A above B, and a detector with the points 1 and 2 on the right, 1 "
       "above 2. Picture a: straight arrows from A to 1 and from B to 2. Picture b: the arrows cross, from A to 2 and from B to 1.")


@figure("q2-10-two-ways", size=(FULL, 1.9), panels=2, share=True, alt=ALT)
def ways(a, b):
    for c, ends in ((a, (1, -1)), (b, (-1, 1))):
        c.segment((4.6, -1.35), (4.6, 1.35), color="ink", width=style.CURVE)
        for y, n, to, color in ((0.7, "A", ends[0], "accent"), (-0.7, "B", ends[1], "ink")):
            c.arrow((0.12, y + 0.02 * (to - y)), (4.5, 0.85 * to), color=color, width=style.VECTOR)
            c.point((0, y), color=color, r=2.8)
            c.label((0, y), rf"\mathrm{{{n}}}", pos="left", gap=5)
        for y, n in ((0.85, "1"), (-0.85, "2")):
            c.label((4.6, y), n, pos="right", gap=5)
        c.view(-0.6, 5.2, -1.5, 1.5)
    a.caption, b.caption = "one way", "the other way"
