"""S15, Chapter 9, fig:trq-levers (sec:trq-balance). The three kinds of lever, as three panels side by side: a bar on
a pivot, the load (a push down on the bar, in the colour of a weight) and the effort (in ink). (a) the pivot between
the load and the effort; (b) the load between; (c) the effort between. The lengths of the arrows follow the balance of
torques about the pivot (the axis mark), so the effort is short in (a) and (b) and long in (c).
"""

from _s15_09b import axis_mark, bar, wedge

from phb.figlib import figure
from phb.figlib import physics as ph

L = 1.6            # the bar
YB = 0.42          # the top of the bar
T = 0.07           # its thickness
DX = 2.15          # from one panel to the next

# each panel: the title, the pivot, then (x, length) of the load and of the effort; a positive length points up
PANELS = [
    ("(a)~pivot between", 0.45, (0.1, -0.6), (1.5, -0.2)),
    ("(b)~load between", 0.1, (0.6, -0.6), (1.5, 0.21)),
    ("(c)~effort between", 0.1, (1.5, -0.2), (0.5, 0.7)),
]

ALT = ("Three panels side by side, each a bar on a small triangle pivot, with the pivot marked by a small circle with "
       "a dot. In each, a coloured arrow marked load pushes down on the bar, and a black arrow marked effort acts on "
       "it. Panel (a), pivot between: the load near the left end, the pivot close to it, and a short effort arrow "
       "pushing down at the far right end. Panel (b), load between: the pivot at the left end, a long load arrow near "
       "the middle, and a short effort arrow pulling up at the right end. Panel (c), effort between: the pivot at "
       "the left end, a long effort arrow pulling up near the pivot, and a short load arrow at the right end.")


def arrow(c, x, length, kind, word):
    """A force on the bar at x: a push down that ends on the top of the bar, or a pull up that starts there. The word
    goes above the top end of the arrow."""
    if length < 0:
        top = YB - length
        ph.force(c, (x, top), (0.0, length), kind=kind)
    else:
        top = YB + length
        ph.force(c, (x, YB), (0.0, length), kind=kind)
    c.text((x, top), word, pos="above", gap=3)


@figure("s15-09-levers", size=(5.2, 1.75), alt=ALT)
def levers(c):
    for k, (title, xp, load, effort) in enumerate(PANELS):
        x0 = k * DX
        wedge(c, (x0 + xp, YB - T), w=0.26, h=0.3)
        bar(c, x0, x0 + L, YB, t=T)
        axis_mark(c, (x0 + xp, YB - T / 2), r=0.035)
        arrow(c, x0 + load[0], load[1], "weight", "load")
        arrow(c, x0 + effort[0], effort[1], "push", "effort")
        c.text((x0 + L / 2, YB - T - 0.3), title, pos="below", gap=6)
