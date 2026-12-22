"""S14, Chapter 7, fig:snd-cart, the still of the moving figure snd-cart (no scatter). (a) The class cart under a
steady pull of 0.40 N on 0.50 kg (0.80 m/s^2) from rest, drawn at t = 0, 0.5, 1.0, 1.5 and 2.0 s: x = a t^2 / 2 =
0, 0.10, 0.40, 0.90 and 1.60 m, on a scale of x below. (b) The velocity against the time for the three CART_CASES:
0.40 N on 0.50 kg (0.80 m/s^2), 0.80 N on 0.50 kg (1.6 m/s^2) and 0.40 N on 1.00 kg (0.40 m/s^2), in the series
colours.
"""

from _s14_07a import CART_ACC, CART_CASES

from phb.figlib import figure, style
from phb.figlib import physics as ph

A1 = CART_ACC[0]
TS = [0, 0.5, 1.0, 1.5, 2.0]
XS = [0.5 * A1 * t * t for t in TS]
assert [round(x, 2) for x in XS] == [0, 0.1, 0.4, 0.9, 1.6]
S, X0, ROW = 1.1, 0.75, 0.34      # inches for each metre, the place of x = 0, the distance between the rows
T_LABELS = ["0", "0.5", "1.0", "1.5", "2.0"]
CASE_LABELS = [r"0.40\,\mathrm{N},\ 0.50\,\mathrm{kg}", r"0.80\,\mathrm{N},\ 0.50\,\mathrm{kg}",
               r"0.40\,\mathrm{N},\ 1.00\,\mathrm{kg}"]
COLORS = ["series1", "series2", "series3"]

ALT = ("Two panels. (a) Under the label 0.40 N, 0.50 kg, five rows, at t = 0, 0.5, 1.0, 1.5 and 2.0 s, each with the same cart on a track, further "
       "to the right in each row, by gaps that grow; a scale of x from 0 to 1.5 m is below. (b) A graph of v in "
       "metres per second, from 0 to 3, against t in seconds, from 0 to 2, with three straight lines from the "
       "origin. The steepest is marked 0.80 N, 0.50 kg, the middle one 0.40 N, 0.50 kg, and the least steep "
       "0.40 N, 1.00 kg.")


@figure("s14-07-cart", size=(5.2, 2.5), alt=ALT)
def cart(c):
    c.text((-0.2, 0.55), "(a)")
    c.label((X0 + S * 0.8, 0.45), CASE_LABELS[0], size="footnotesize", color=COLORS[0])
    for k, (t, x) in enumerate(zip(TS, XS)):
        y = -k * ROW
        c.path([(X0 - 0.2, y), (X0 + S * 1.6 + 0.25, y)], color="muted", width=style.CTRL)
        ph.cart(c, (X0 + S * x, y), w=0.3, h=0.1, color="muted")
        c.label((X0 - 0.2, y + 0.08), f"t = {T_LABELS[k]}" + (r"\,\mathrm{s}" if k else ""), pos="left",
                size="footnotesize", gap=2)
    yr = -4 * ROW - 0.25
    c.path([(X0, yr), (X0 + S * 1.6, yr)], color="ink", width=style.AXIS)
    for x, lab in zip([0, 0.5, 1.0, 1.5], ["0", "0.5", "1.0", "1.5"]):
        c.tick((X0 + S * x, yr), (0, 1))
        c.label((X0 + S * x, yr), lab, pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X0 + S * 1.6, yr), r"x\;(\mathrm{m})", pos="right", gap=4)

    c.text((2.95, 0.55), "(b)")
    f = ph.Frame(c, (0, 2.0), (0, 3.2), box=(3.25, -1.45, 4.2, 0.4))
    f.axes("t", "v", "s", "m/s", xticks=[0, 1, 2], yticks=[0, 1, 2, 3], over=(0.12, 0.1))
    for acc, lab, col in zip(CART_ACC, CASE_LABELS, COLORS):
        p = f.curve(lambda t, acc=acc: acc * t, 0, min(2.0, 3.1 / acc), color=col)
        c.label(p[-1], lab, pos="right", size="footnotesize", color=col, gap=3)
