"""S14, Chapter 7, fig:snd-newton. The definition of the newton (NEWTON_* in _s14_07a.py): a net force of 1 N on a
body of 1 kg on ice with no friction, from rest. Three rows at t = 0, 1 and 2 s: the velocity 0, 1 and 2 m/s (open
arrows, VS inches for each m/s) and the position 0, 0.5 and 2.0 m (S inches for each metre, on a scale below).
"""

from _s14_02a import open_arrow
from _s14_07a import NEWTON_T, NEWTON_V, NEWTON_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

S, VS, X0, ROW = 1.35, 0.32, 0.75, 0.62     # inches for each metre and for each m/s, the place of x = 0, row step
BW, BH = 0.36, 0.3                          # the body
T_LABELS = [r"t = 0", r"t = 1\,\mathrm{s}", r"t = 2\,\mathrm{s}"]
V_LABELS = [r"v = 0", r"v = 1\,\mathrm{m/s}", r"v = 2\,\mathrm{m/s}"]
assert NEWTON_V == [0, 1, 2] and NEWTON_X == [0, 0.5, 2.0]

ALT = ("Three rows, at t = 0, 1 s and 2 s. In each row a block marked 1 kg sits on ice, with a solid arrow from its "
       "right side to the right, the first marked F net = 1 N. The block is further to the right in each row. Above it an open "
       "arrow marked v grows from nothing, at v = 0, to v = 1 m/s and then to v = 2 m/s, twice as long. A scale of x "
       "from 0 to 2.0 m is below.")


@figure("s14-07-newton", size=(5.2, 2.2), alt=ALT)
def newton(c):
    for k, (t, v, x) in enumerate(zip(NEWTON_T, NEWTON_V, NEWTON_X)):
        y = -k * ROW
        c.path([(X0 - BW / 2 - 0.1, y), (X0 + S * 2.0 + BW / 2 + 0.75, y)], color="muted", width=style.CTRL)
        cx = X0 + S * x
        ph.block(c, (cx, y + BH / 2), BW, BH, label=r"1\,\mathrm{kg}", fill="muted")
        ph.force(c, (cx + BW / 2, y + BH / 2), (0.4, 0.0))
        if k == 0:
            c.label((cx + BW / 2 + 0.4, y + BH / 2), r"F_\text{net} = 1\,\mathrm{N}", pos="right", gap=3,
                    color="accent")
        yv = y + BH + 0.12
        if v:
            open_arrow(c, (cx - BW / 2, yv), (cx - BW / 2 + VS * v, yv), color="ink", w=0.03, head=0.11)
            c.label((cx - BW / 2 + VS * v, yv), V_LABELS[k], pos="right", size="footnotesize", gap=3)
        else:
            c.label((cx - BW / 2, yv), V_LABELS[k], pos="right", size="footnotesize", gap=0)
        c.label((X0 - BW / 2 - 0.15, y + BH / 2), T_LABELS[k], pos="left", gap=2)
    yr = -2 * ROW - 0.3
    c.path([(X0, yr), (X0 + S * 2.0, yr)], color="ink", width=style.AXIS)
    for x, lab in zip([0, 0.5, 1.0, 1.5, 2.0], ["0", "0.5", "1.0", "1.5", "2.0"]):
        c.tick((X0 + S * x, yr), (0, 1))
        c.label((X0 + S * x, yr), lab, pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X0 + S * 2.0, yr), r"x\;(\mathrm{m})", pos="right", gap=4)
