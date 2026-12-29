"""M3, Chapter 6, fig:sml-cart. The cart and pendulum of ex:sml-cart (cart 0.50 kg, bob 0.20 kg, rod 0.50 m), drawn
as a trolley that runs under a rail. (a) The two modes: cart and bob slide together at omega = 0; the bob swings
against the cart at omega = sqrt((g/l)(1 + m/M)) = 5.24 rad/s, the cart moving 0.4 times as far as the bob, the
other way. (b) The speed of the cart for 3 s after a flick of 0.20 m/s with the bob at rest: 0.143 + 0.057 cos(5.24 t)
m/s, between 0.086 and 0.200 m/s, about the steady 0.143 m/s of the centre of mass (dashed)."""

import math

import numpy as np

import _m3_06b as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ROD, RB, ARR = 1.15, 0.12, 0.5
assert round(-k.MB / k.MC, 2) == -0.40 and round(k.V_SWING, 3) == 0.057
ALT = ("Two panels. (a) Two trolleys hang under a rail, each with a bob on a rod below it. On the left the trolley "
       "and the bob carry equal arrows to the right, marked omega equals 0. On the right the rod is tilted, the bob "
       "has an arrow to the right and the trolley a shorter arrow to the left, marked 5.24 radians per second. "
       "(b) A graph of the speed of the cart in metres per second against time from 0 to 3 seconds. The curve "
       "swings between about 0.09 and 0.20 about a dashed flat line at 0.143, and never reaches zero.")


def trolley(c, x0, tilt, cart_arrow, bob_arrow, rate):
    ph.ceiling(c, x0 - 0.75, x0 + 0.75, 0.0)
    ph.cart(c, (x0, 0.0), w=0.9, h=0.3, angle=180, color="muted")
    piv = np.array([x0, -0.45])
    bob = piv + ROD * np.array([math.sin(tilt), -math.cos(tilt)])
    c.segment((x0, -0.45), (x0, -0.45 - ROD - 0.2), color="muted", width=style.CTRL, dash="dashed")
    c.segment(tuple(piv), tuple(bob), color="ink", width=ph.PART)
    ph.ball(c, tuple(bob), r=RB, fill="muted", k=0.7)
    c.arrow((x0 - cart_arrow / 2, -0.3), (x0 + cart_arrow / 2, -0.3), color="ink", width=style.CURVE)
    q = bob + (0.0, -RB - 0.14)
    c.arrow(tuple(q - (bob_arrow / 2, 0)), tuple(q + (bob_arrow / 2, 0)), color="ink", width=style.CURVE)
    c.label((x0, -0.45 - ROD - 0.45), rate, pos="below", gap=2)


@figure("m3-06-cart", size=(FULL, 2.4), panels=2, share=False, ratios=(1.1, 1.0), alt=ALT)
def cart(a, b):
    trolley(a, -1.0, 0.0, ARR, ARR, r"\omega = 0")
    trolley(a, 1.0, 0.22, -ARR * k.MB / k.MC, ARR, rf"{k.W_CART:.2f}\,\mathrm{{rad/s}}")
    a.view(-1.9, 1.9, -2.2, 0.25)
    a.caption = "the two modes"
    f = ph.Frame(b, (0, 3.1), (0, 0.25), box=(0, 0, 2.8, 2.0))
    f.axes("t", "v", "s", "m/s", xticks=[0, 1, 2, 3], yticks=[0, 0.05, 0.1, 0.15, 0.2, 0.25])
    t = np.linspace(0, 3, 900)
    f.curve((t, k.cart_speed(t)), color="series1", width=style.CURVE)
    f.curve(lambda x: k.V_DRIFT + 0 * x, 0, 3, color="muted", width=style.CTRL, dash="dashed")
    b.label(f(3.0, k.V_DRIFT), rf"{k.V_DRIFT:.3f}\,\mathrm{{m/s}}", pos="right", gap=3)
    b.caption = "the speed of the cart"
