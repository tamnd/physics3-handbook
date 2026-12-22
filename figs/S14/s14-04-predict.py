"""S14, Chapter 4, fig:ffa-predict. The prediction of the chapter: a heavy ball and a light ball of the same size,
held at the same height above the floor, are let go at the same instant. Which lands first? Not to scale.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two balls of the same size side by side, at the same height above a floor, each held from above by a "
       "simple hand of two short lines. The left ball is dark and marked heavy, the right ball is white and marked "
       "light. A dashed line goes down from each "
       "ball to the floor. Between them stands a question: which lands first?")


@figure("s14-04-predict", size=(3.8, 1.9), alt=ALT)
def predict(c):
    ph.ground(c, 0.0, 3.6, 0.0)
    for x, fill, word in ((1.0, "ink!75", "heavy"), (2.6, "white", "light")):
        y = 1.45
        c.circle((x, y), 0.14, color="ink", width=style.VECTOR, fill=fill)
        c.path([(x - 0.11, y + 0.12), (x - 0.04, y + 0.3), (x + 0.04, y + 0.3), (x + 0.11, y + 0.12)],
               color="ink", width=style.CURVE)
        c.path([(x, y - 0.16), (x, 0.03)], color="muted", width=style.CONSTR, dash="dashed")
        c.text((x + 0.2, y), word, pos="right")
    c.text((1.8, 0.75), "which lands first?", pos="center")
