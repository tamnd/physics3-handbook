"""S14, Chapter 12, fig:spr-loads (01-spr-hooke). The test spring of _s14_12a.py (natural length 0.100 m, k = 25 N/m)
with no load and with one, two and three loads of 100 g, drawn to scale (S inches for each metre) next to a ruler in
centimetres. The extensions are 0, 3.92, 7.85 and 11.77 cm (X_LOADS). A dashed line marks the bottom of the spring with
no load.
"""

from _s14_12a import L0, LOAD_M, X_LOADS, hanger

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert LOAD_M == 0.100

ALT = ("Four equal springs hang side by side from one beam, with a ruler in centimetres from 0 to 25 on the left. The "
       "first spring has no load. The second, third and fourth carry one, two and three slotted masses on a hook, and "
       "each one is longer than the one before by the same step. A dashed line across all four marks the bottom of "
       "the spring with no load. Under each spring stand the words no load, 100 g, 200 g and 300 g.")

S = 7.0                  # inches of drawing for each metre
TOP = 2.2
XS = (0.7, 1.55, 2.4, 3.25)


@figure("s14-12-loads", size=(4.6, 2.6), alt=ALT)
def loads(c):
    ph.ceiling(c, 0.35, 3.6, TOP)
    # the ruler: 0 at the top, down to 25 cm
    rx = 0.0
    c.path([(rx, TOP), (rx + 0.16, TOP), (rx + 0.16, TOP - 0.25 * S), (rx, TOP - 0.25 * S)], color="ink",
           width=style.CTRL, closed=True, fill="muted!10")
    for cm in range(0, 26):
        y = TOP - cm / 100 * S
        big = cm % 5 == 0
        c.path([(rx + 0.16, y), (rx + 0.16 - (0.08 if big else 0.04), y)], color="ink", width=style.CONSTR)
        if cm % 10 == 0:
            c.label((rx, y), f"{cm}", pos="left", gap=2, size="footnotesize")
    c.text((rx + 0.08, TOP - 0.25 * S), "cm", pos="below", gap=3)
    ybot0 = TOP - L0 * S
    c.path([(0.25, ybot0), (3.55, ybot0)], color="muted", dash="dashed")
    words = ("no load", "100 g", "200 g", "300 g")
    for n, (x, w) in enumerate(zip(XS, words)):
        bot = TOP - (L0 + X_LOADS[n]) * S
        ph.spring(c, (x, TOP), (x, bot), coils=8, width=0.16, lead=0.06)
        low = bot
        if n > 0:
            _, low = hanger(c, (x, bot), n=n)
        c.text((x, TOP - 0.29 * S), w, pos="center")
        del low
    c.view(-0.45, 3.65, TOP - 0.31 * S, TOP + 0.15)
