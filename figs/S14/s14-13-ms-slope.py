"""S14, Chapter 13, fig:nla-ms-slope (06-nla-milestone, ex:nla-ms-slope). Problem 1 of the milestone (MS_* of
_s14_13b.py): two books of 2.0 kg in all on the wooden board of lab:frc-tilt-board, L = 1.000 m. (a) The books at
the slip, h/d = 0.35: the weight 19.62 N down, the normal force 18.519 N at right angles to the board, and the static
friction 6.481 N up the board, to one scale, K units for each newton. The board is drawn 1.6 units long. (b) The
check: the prediction from one book, the mean 0.345 with +- 0.02 (hollow), and the two books, the mean 0.350 with
+- 0.02 (filled), on one axis of h/d (simulated readings).
"""

from _s14_10a import ramp
from _s14_13b import MS_FG, MS_DMU, MS_MUS, MS_ONE, MS_PAIR, MS_PAR, MS_PERP, check_rows

from phb.figlib import figure
from phb.figlib import physics as ph

assert MS_MUS == 0.35 and MS_ONE < MS_PAIR

ALT = ("Two panels. (a) A board rises to the right from the floor, with a stack of books on it. A long arrow from "
       "the middle of the books points straight down, m g. An arrow from their bottom face points away from the "
       "board at right angles to it, F N. A short arrow along the bottom face points up the board, F f s. The rise "
       "of the board is marked h and its base d. (b) An axis of h over d from 0.30 to 0.40. A hollow point at "
       "0.345, marked prediction, has an error bar from 0.325 to 0.365. Below it, a filled point at 0.350, marked "
       "two books, has an error bar from 0.330 to 0.370. The two bars overlap over most of their length.")

K = 0.03                 # units of the drawing for each newton
LD = 1.6                 # the length of the board in the drawing


@figure("s14-13-ms-slope", size=(5.0, 2.1), panels=2, ratios=(1.0, 1.05), share=False, alt=ALT)
def ms_slope(a, b):
    a.caption = "at the slip"
    hd = MS_MUS
    h = LD * hd / (1 + hd * hd) ** 0.5
    d = LD / (1 + hd * hd) ** 0.5
    s = ramp(a, 0.0, LD, h)
    bx = ph.block_on(a, s, 1.0, w=0.34, h=0.16)
    tw = ph.force(a, bx.center, (0.0, -K * MS_FG), kind="weight")
    a.point(tuple(bx.center), r=1.6)
    a.label(tuple(tw), "m g", pos="right", gap=3, color="series1")
    tn = ph.force(a, bx.side("bottom") - 0.05 * s.u, K * MS_PERP * s.n, kind="normal")
    a.label(tuple(tn), "F_N", pos="left", gap=3, color="series3")
    tf = ph.force(a, bx.corner("bottom right") + 0.025 * s.n, K * MS_PAR * s.u, kind="friction")
    a.label(tuple(tf), "F_{f,s}", pos="above", gap=3, color="series2")
    a.label((d, h / 2), "h", pos="right", gap=3)
    a.label((0.3 * d, 0.0), "d", pos="below", gap=5)
    a.view(-0.15, LD + 0.1, -0.35, 0.95)

    b.caption = "the check"
    f = ph.Frame(b, (0.30, 0.40), (0.0, 3.0), box=(0.0, 0.0, 2.6, 1.3))
    xt = (0.30, 0.32, 0.34, 0.36, 0.38, 0.40)
    f.axes("h/d", "", "", "", xticks=xt, xticklabels=[f"{t:.2f}" for t in xt], yticks=[], over=(0.05, 0.0))
    check_rows(b, f, [(2.0, MS_ONE, (MS_ONE - MS_DMU, MS_ONE + MS_DMU), "prediction", False, "right"),
                      (1.0, MS_PAIR, (MS_PAIR - MS_DMU, MS_PAIR + MS_DMU), "two books", True, "right")])
