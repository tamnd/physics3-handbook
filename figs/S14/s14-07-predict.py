"""S14, Chapter 7, fig:snd-predict. The prediction of the chapter opening: (a) one rubber band pulls one cart; (b) two
equal bands, each at the same stretch as in (a), pull the same cart; (c) one band pulls two equal carts, one on top of
the other. On the right, empty axes of the velocity against the time with the line of case (a) drawn, for the reader
to add (b) and (c). No numbers.
"""

from _s14_07a import band

from phb.figlib import figure, style
from phb.figlib import physics as ph

CW, CH = 0.8, 0.22          # a cart
ROW = 0.78                  # the distance between the rows
L = 1.0                     # the length of a band at the stretch of (a)

ALT = ("Three rows on the left, (a) to (c). (a) A cart on a track, pulled to the right by one stretched rubber band "
       "held by a hand. (b) The same cart pulled by two bands side by side, each as long as the band in (a). (c) Two "
       "carts, one on top of the other, pulled by one band as long as the band in (a). On the right, axes of v "
       "against t with one straight line from the origin, marked (a).")


def row(c, y, letter, bands=1, carts=1):
    c.text((-0.35, y + 0.2), letter)
    ph.ground(c, -0.1, 2.5, y)
    body = ph.cart(c, (0.5, y), w=CW, h=CH, color="muted")
    if carts == 2:
        top = body.side("top")
        ph.cart(c, (top[0], top[1]), w=CW, h=CH, color="muted")
    hook = body.side("right")
    x0 = hook[0] + 0.06
    c.path([tuple(hook), (x0, hook[1])], color="ink", width=style.VECTOR)
    for dy in ([0.0] if bands == 1 else [-0.045, 0.045]):
        band(c, (x0, hook[1] + dy), (x0 + L, hook[1] + dy), w=0.022)
    c.circle((x0 + L + 0.08, hook[1]), 0.08, color="ink", width=style.CTRL, fill="muted!30")


@figure("s14-07-predict", size=(4.7, 2.5), alt=ALT)
def predict(c):
    row(c, 0.0, "(a)")
    row(c, -ROW, "(b)", bands=2)
    row(c, -2 * ROW - 0.1, "(c)", carts=2)
    f = ph.Frame(c, (0, 1), (0, 1), box=(3.0, -1.55, 4.3, 0.45))
    c.path([f(0, 0), f(1, 0) + (0.12, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([f(0, 0), f(0, 1) + (0, 0.1)], color="ink", width=style.AXIS, arrow="->")
    c.label(f(1, 0) + (0.12, 0), "t", pos="right", gap=2)
    c.label(f(0, 1) + (0, 0.1), "v", pos="right", gap=3)
    c.label(f(0, 0), "0", pos="below left", size="footnotesize", gap=2)
    c.path([f(0, 0), f(0.9, 0.5)], color="accent", width=style.CURVE)
    c.text(f(0.9, 0.5), "(a)", pos="right", gap=3, color="accent")
