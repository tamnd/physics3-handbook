"""S14, Chapter 11, fig:drg-lab-balance (sec:drg-cases-lab). One case at its terminal speed. (a) The case, open side
up, with an open arrow down from it: its steady velocity v_t. (b) Its free-body diagram on a dot: the weight down
and the drag of the air up, drawn with the same length (they balance; scale K units of the drawing for each
millinewton, the weight m g = 4.905 mN of _s14_11b). No numbers.
"""

from _s14_02a import open_arrow
from _s14_11b import G, M_CASE, case

from phb.figlib import figure
from phb.figlib import physics as ph

W_MN = M_CASE * G * 1e3
K = 0.13                 # units of the drawing for each millinewton

ALT = ("Two drawings. (a) A paper case, open side up, with an open arrow pointing down from it, marked v t. "
       "(b) A dot with two arrows of the same length: one pointing down, marked weight, and one pointing up, "
       "marked drag of the air.")


@figure("s14-11-lab-balance", size=(3.8, 2.0), panels=2, ratios=(1, 1.3), aspect="equal", share=False, alt=ALT)
def lab_balance(a, b):
    case(a, 0.0, 0.0, w=0.5, h=0.24)
    open_arrow(a, (0.0, -0.06), (0.0, -0.06 - 0.62), color="ink", w=0.03, head=0.16)
    a.label((0.03, -0.3), "v_t", pos="right", gap=5)
    p = (0.0, 0.0)
    ph.force(b, p, (0.0, -K * W_MN), kind="weight")
    ph.force(b, p, (0.0, K * W_MN), kind="drag")
    b.point(p, color="ink", r=2.4)
    b.text((0.0, -0.5 * K * W_MN), "weight", pos="right", gap=4, color=ph.FORCES["weight"])
    b.text((0.0, 0.5 * K * W_MN), "drag of the air", pos="right", gap=4, color=ph.FORCES["drag"])
