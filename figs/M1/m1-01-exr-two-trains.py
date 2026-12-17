"""M1, Chapter 1, fig:exr-two-trains. Two stations 10.0 km apart and two trains for Problem exr:two-trains.

A sketch, not to scale in time: the axis x runs from P to Q; train A at P with its velocity to the right, train B at Q
with its velocity to the left. B leaves 60 s after A.
"""

from phb.figlib import FULL, figure, style

L = 10.0
assert L == 10.0

ALT = ("A straight track with station P on the left and station Q on the right, 10.0 kilometres apart. Train A at P "
       "has an arrow to the right marked 25 metres per second. Train B at Q has an arrow to the left marked 15 metres "
       "per second. An x axis below the track starts at P.")


def train(c, x, name):
    c.polygon([(x - 0.7, 0.15), (x + 0.7, 0.15), (x + 0.7, 0.75), (x - 0.7, 0.75)], fill="light", color="ink",
              width=style.CTRL)
    c.label((x, 0.45), f"\\mathrm{{{name}}}", pos="center", size="footnotesize")


@figure("m1-01-exr-two-trains", size=(FULL * 0.85, 1.4), alt=ALT)
def trains(c):
    c.segment((-0.5, 0), (L + 0.5, 0), color="ink", width=style.VECTOR)
    for x, s in ((0, "P"), (L, "Q")):
        c.point((x, 0), color="ink", r=2.2)
        c.label((x, 0), f"\\mathrm{{{s}}}", pos="below", gap=3)
    train(c, 0.9, "A")
    train(c, L - 0.9, "B")
    c.arrow((1.7, 0.45), (3.3, 0.45), label="25\\,\\mathrm{m/s}", pos="above")
    c.arrow((L - 1.7, 0.45), (L - 3.3, 0.45), label="15\\,\\mathrm{m/s}", pos="above")
    c.path([(0, -1.1), (L + 0.8, -1.1)], color="ink", width=style.AXIS, arrow="->")
    c.label((L + 0.8, -1.1), "x", pos="right")
    c.tick((0, -1.1), (0, 1))
    c.brace((L, -1.45), (0, -1.45), "10.0\\,\\mathrm{km}")
