"""Q3, Chapter 1, fig:sym-ex-square. Four equal atoms at the corners of a square and of a rectangle.
"""

from phb.figlib import FULL, figure, style

ALT = ("Picture a: a square with four equal atoms at its corners, numbered 1 at the lower left, 2 at the lower right, 3 at the upper right and 4 at the upper left. "
       "Picture b: a rectangle, wider than high, with four equal atoms numbered in the same order.")


@figure("q3-01-ex-square", size=(0.8 * FULL, 1.8), panels=2, share=True, alt=ALT)
def square(a, b):
    for c, w, h, words in ((a, 1.0, 1.0, "square"), (b, 1.55, 0.85, "rectangle")):
        at = [(-w, -h), (w, -h), (w, h), (-w, h)]
        for p, q in zip(at, at[1:] + at[:1], strict=True):
            c.segment(p, q, color="ink", width=style.CTRL)
        for i, p in enumerate(at):
            c.circle(p, 0.27, color="ink", width=style.CTRL, fill="white")
            c.label(p, str(i + 1), pos="center", size="footnotesize")
        c.view(-1.9, 1.9, -1.35, 1.35)
        c.caption = words
