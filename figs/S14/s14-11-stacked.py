"""S14, Chapter 11, fig:drg-stacked (03-drg-raindrops, ex:drg-stacked, the answer to the Predict of index.md). One
paper case and a stack of four (the cases of _s14_11a.py and _s14_11b.py: 0.50 g each, b = 0.0050 kg/m) at their
terminal speeds, 0.990 m/s and 1.98 m/s. On each body the weight (from the middle, down) and the drag of the air (from
the top rim, up) are equal; the forces of the stack are four times as long as those of one case, to one scale. The
velocity is an open arrow on the left, its length in proportion to v_t, so the stack's is twice as long.
"""

from _s14_02a import open_arrow
from _s14_11a import CASE_VT, case

from phb.figlib import figure
from phb.figlib import physics as ph

KF = 0.24                # units of the drawing for the weight of one case
KV = 0.3                 # units of the drawing for each m/s
H = 0.16                 # the height of a case

ALT = ("Two panels. (a) One paper case falls bottom first. A blue arrow marked weight points down from its middle, "
       "and a red arrow of the same length, marked drag of the air, points up from its rim. An open arrow on the left, "
       "marked velocity, points down. (b) A stack of four nested cases with the same outline. Its two arrows are also "
       "equal, and each is four times as long as in (a). Its open arrow is twice as long as in (a).")


@figure("s14-11-stacked", size=(4.7, 2.6), panels=2, share=True, alt=ALT)
def stacked(a, b):
    for p, n, cap in ((a, 1, "one case"), (b, 4, "four cases")):
        p.caption = cap
        top = case(p, (0.0, 0.0), w=0.5, h=H, n=n)
        mid = (0.0, 0.5 * top[1])
        ph.force(p, mid, (0.0, -KF * n), kind="weight")
        ph.force(p, top, (0.0, KF * n), kind="drag")
        p.text((0.0, mid[1] - KF * n), "weight", pos="below", gap=3, color=ph.FORCES["weight"])
        p.text((0.0, top[1] + KF * n), "drag of the air", pos="above", gap=3, color=ph.FORCES["drag"])
        v = CASE_VT[n - 1]
        open_arrow(p, (-0.55, 0.15), (-0.55, 0.15 - KV * v), color="ink", w=0.03, head=0.12)
        p.text((-0.55, 0.15 - KV * v), "velocity", pos="below", gap=3)
        p.view(-1.1, 1.1, -1.3, 1.5)
