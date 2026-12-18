"""M1, Chapter 5, fig:prob-falling-chain. A chain falls onto the pan of a scale."""

from phb.figlib import HALF, figure, style, tint

ALT = ("A chain falls straight down onto the pan of a scale. A length x of it already lies in a heap on the pan, "
       "and the rest of the chain, of length L minus x, falls above it at the speed v.")


@figure("m1-05-prob-falling-chain", size=(HALF, 2.4), alt=ALT)
def chain(c):
    # the scale
    c.polygon([(-1.2, 0.0), (1.2, 0.0), (1.2, 0.5), (-1.2, 0.5)], color="ink", fill=tint("muted", 0.75))
    c.segment((0.0, 0.5), (0.0, 0.8), color="ink", width=style.CURVE)
    c.segment((-1.0, 0.8), (1.0, 0.8), color="ink", width=2.0)
    # the heap on the pan
    for i in range(4):
        y = 0.88 + 0.1 * i
        c.path([(-0.6 + 0.05 * i, y), (0.6 - 0.05 * i, y)], color="muted", width=2.0)
    # the falling part: links as small ovals
    for k in range(12):
        y = 1.4 + 0.24 * k
        c.circle((0.0, y), 0.08, color="ink", width=style.CTRL)
    c.arrow((0.5, 3.6), (0.5, 2.6), color="accent", label="v", pos="right")
    c.brace((-0.35, 1.3), (-0.35, 4.15), label="L - x")
    c.label((0.7, 1.0), "x", pos="right")
