"""S14, Chapter 13, fig:nla-atwood (03-nla-atwood), the still of the moving figure nla-atwood. The Atwood machine of
ex:nla-atwood-bottles (M1, M2, AT_* of _s14_13a.py): bottles of 0.50 kg and 0.60 kg on a light string over a light
smooth pulley. (a) The scene, with the acceleration of each bottle. (b) The free-body diagram of the lighter bottle:
F_T = 5.351 N up and F_g = 4.905 N down, its axis up. (c) The heavier bottle: F_T = 5.351 N up and F_g = 5.886 N down,
its axis down. The arrows of (b) and (c) are drawn at K inches for each newton; the labels give two digits.
"""

import numpy as np

from _s14_03a import acc_arrow
from _s14_13a import AT_T, AT_W1, AT_W2, M1, M2, bottle, fbd_dot

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (M1, M2) == (0.50, 0.60) and round(AT_T, 1) == 5.4 and round(AT_W1, 1) == 4.9 and round(AT_W2, 1) == 5.9

ALT = ("Three panels. (a) A pulley hangs from a beam, with a string over it. A bottle of water hangs from each end: "
       "on the left the bottle marked m 1 equals 0.50 kg, higher up, with a thin arrow beside it pointing up, marked "
       "a; on the right the bottle marked m 2 equals 0.60 kg, lower down, with a thin arrow beside it pointing down, "
       "marked a. (b) Under the words on bottle 1, a dot with an arrow up, marked F T equals 5.4 N, and a slightly "
       "shorter arrow down, marked F g equals 4.9 N. Beside it an axis arrow up marked plus. (c) Under the words on "
       "bottle 2, a dot with an arrow up, marked F T equals 5.4 N, and a slightly longer arrow down, marked F g "
       "equals 5.9 N. Beside it an axis arrow down marked plus.")

K = 0.15                 # inches for each newton
FILL = "muted!35"        # the water: no accent next to the colours of the forces


def fbd(c, title, w, up_axis):
    m = np.array([0.0, 1.15])
    c.text((0.0, 2.3), title, pos="center")
    ph.force(c, m, (0.0, K * AT_T), kind="tension")
    ph.force(c, m, (0.0, -K * w), kind="weight")
    fbd_dot(c, m)
    c.label(tuple(m + (0.0, K * AT_T)), r"F_T = 5.4\,\mathrm{N}", pos="right", gap=3, color="series4")
    c.label(tuple(m + (0.0, -K * w)), rf"F_g = {w:.1f}\,\mathrm{{N}}", pos="right", gap=3, color="series1")
    x = -0.5
    p, q = ((x, 0.85), (x, 1.45)) if up_axis else ((x, 1.45), (x, 0.85))
    c.path([p, q], color="ink", width=style.AXIS, arrow="->")
    c.label(q, "+", pos="left", gap=3)
    c.view(-0.75, 0.95, -0.1, 2.45)


@figure("s14-13-atwood", size=(5.25, 2.6), panels=3, ratios=(1.85, 1.7, 1.7), share=False, alt=ALT)
def atwood_fig(a, b, c):
    top = 2.4
    r = 0.28
    ph.ceiling(a, -0.4, 0.4, top)
    pul = ph.pulley(a, (0.0, 2.05), r=r, support=(0.0, top))
    t1, t2 = (-r, 1.4), (r, 0.95)
    ph.rope_over(a, pul, t1, t2)
    _, b1 = bottle(a, t1, fill=FILL)
    _, b2 = bottle(a, t2, fill=FILL)
    acc_arrow(a, (-0.62, 0.95), (-0.62, 1.4))
    a.label((-0.62, 1.18), "a", pos="left", gap=3)
    acc_arrow(a, (0.62, 0.95), (0.62, 0.5))
    a.label((0.62, 0.72), "a", pos="right", gap=3)
    a.label(tuple(b1), r"m_1 = 0.50\,\mathrm{kg}", pos="below", gap=4)
    a.label(tuple(b2), r"m_2 = 0.60\,\mathrm{kg}", pos="below", gap=4)
    a.view(-0.95, 0.95, -0.1, 2.45)

    fbd(b, "on bottle 1", AT_W1, True)
    fbd(c, "on bottle 2", AT_W2, False)
