"""S15, Chapter 1, fig:fan-triangle (sec:fan-sine-cosine). (a) A right triangle with the right angle at the lower
right and the sharp angle theta at the lower left: the hypotenuse, the opposite side and the adjacent side named
for theta. (b) The same triangle with theta at the top corner: the opposite and the adjacent sides change places,
and the hypotenuse stays. No numbers.
"""

from _s15_01a import mid

from phb.figlib import figure, style

A, B, C = (0.0, 0.0), (2.2, 0.0), (2.2, 1.35)

ALT = ("Two panels, each with the same right triangle: a long side along the bottom, a short upright side on the "
       "right, and a slanted side from the lower left corner to the top. A small square marks the right angle at "
       "the lower right. (a) The angle theta is marked at the lower left corner. The slanted side is named "
       "hypotenuse, the upright side opposite, and the bottom side adjacent. (b) The angle theta is marked at the top "
       "corner. The slanted side is again named hypotenuse, the bottom side is now opposite, and the upright side "
       "is now adjacent.")


@figure("s15-01-triangle", size=(4.6, 1.9), panels=2, alt=ALT)
def triangle(a, b):
    a.caption = "the angle at the lower left"
    b.caption = "the angle at the top"
    for c in (a, b):
        c.path([A, B, C], color="ink", width=style.VECTOR, closed=True, fill="muted!20")
        c.right_angle(B, A, C, s=6)
        c.text(mid(A, C), "hypotenuse", pos="above left", gap=3)
    a.angle(A, B, C, r"\theta", r=17)
    a.text(mid(B, C), "opposite", pos="right", gap=4)
    a.text(mid(A, B), "adjacent", pos="below", gap=4)
    b.angle(C, A, B, r"\theta", r=17)
    b.text(mid(A, B), "opposite", pos="below", gap=4)
    b.text(mid(B, C), "adjacent", pos="right", gap=4)
