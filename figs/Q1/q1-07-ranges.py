"""Q1, Chapter 7, fig:dcy-ranges. What stops the three kinds of rays, a scheme not to scale: a source on the left and
three rays to the right through a sheet of paper, a plate of aluminium and a block of lead. The alpha ray ends at the
paper, the beta ray in the aluminium; the gamma ray grows weaker in the lead and a weaker ray leaves it."""

from phb.figlib import WIDE, figure, style

ALT = ("A scheme with a small source on the left and three horizontal arrows going right, labelled alpha, beta and "
       "gamma from top to bottom. Three vertical slabs stand side by side: a thin sheet labelled paper, a thicker "
       "plate labelled aluminium, a few mm, and a thick block labelled lead, a few cm. The alpha arrow ends at the "
       "paper. The beta arrow passes the paper and ends in the aluminium. The gamma arrow passes the paper and the "
       "aluminium and enters the lead, where it becomes thinner and fainter, and a weaker arrow leaves the lead on the"
       " right.")

Y = {"alpha": 1.0, "beta": 0.0, "gamma": -1.0}
PAPER, AL, PB = (2.0, 2.07), (3.2, 3.6), (4.8, 6.0)      # the x ranges of the three slabs, drawing units


def slab(c, x0, x1, k):
    c.region([(x0, -1.5), (x1, -1.5), (x1, 1.5), (x0, 1.5)], color="ink", k=k, edge="ink")


@figure("q1-07-ranges", size=(WIDE, 2.2), alt=ALT)
def ranges(c):
    c.region([(-0.35, -1.3), (0.0, -1.3), (0.0, 1.3), (-0.35, 1.3)], color="ink", k=0.7, edge="ink")
    c.text((-0.175, -1.3), "source", pos="below")
    slab(c, *PAPER, 0.9)
    slab(c, *AL, 0.75)
    slab(c, *PB, 0.55)
    c.text((sum(PAPER) / 2, 1.5), "paper", pos="above")
    c.text((sum(AL) / 2, -1.5), "aluminium, a few mm", pos="below")
    c.text((sum(PB) / 2, 1.5), "lead, a few cm", pos="above")
    c.arrow((0.05, Y["alpha"]), (PAPER[0], Y["alpha"]), color="series1", width=style.CURVE)
    c.label((0.5, Y["alpha"]), r"\alpha", pos="above", color="series1")
    c.arrow((0.05, Y["beta"]), (sum(AL) / 2, Y["beta"]), color="series2", width=style.CURVE)
    c.label((0.5, Y["beta"]), r"\beta", pos="above", color="series2")
    y = Y["gamma"]
    c.segment((0.05, y), (PB[0], y), color="series3", width=style.CURVE)
    c.label((0.5, y), r"\gamma", pos="above", color="series3")
    steps = 6
    for i in range(steps):
        x0 = PB[0] + (PB[1] - PB[0]) * i / steps
        x1 = PB[0] + (PB[1] - PB[0]) * (i + 1) / steps
        c.segment((x0, y), (x1, y), color="series3", width=style.CURVE * (1 - 0.12 * i),
                  opacity=1 - 0.1 * i)
    c.arrow((PB[1], y), (PB[1] + 1.0, y), color="series3", width=0.45, opacity=0.45)
