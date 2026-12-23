"""S14, Chapter 13, fig:nla-exr-ramp (exr:nla-ramp). A crate of 4.0 kg on a loading ramp of rise h = 0.50 m, base
d = 1.20 m and length L = 1.30 m (RP_* of _s14_13c.py), tied by a rope parallel to the ramp, over a pulley at the
top, to a bucket of 1.5 kg that hangs beside the steep end. The ramp is drawn to scale; no forces (the reader draws
those).
"""

from _s14_10a import ramp
from _s14_12a import bucket
from _s14_13b import slope_pulley
from _s14_13c import RP_D, RP_H, RP_L

from phb.figlib import figure
from phb.figlib import physics as ph

assert (RP_H, RP_D, RP_L) == (0.50, 1.20, 1.30)

ALT = ("A loading ramp rises to the right, with its rise h on the steep end, its base d on the floor and its length L "
       "along the slope. A crate sits on the slope about halfway up. A rope runs from the crate up along the slope "
       "to a pulley at the top corner, goes over it and hangs down beside the steep end to a bucket.")

S = 2.4                  # units of the drawing for each metre
BW, BH = 0.34, 0.24      # the crate


@figure("s14-13-exr-ramp", size=(4.6, 1.75), alt=ALT)
def ramp_fig(c):
    s = ramp(c, 0.0, S * RP_L, S * RP_H, ground=(0.15, 0.6))
    crate = ph.block_on(c, s, 0.5 * S * RP_L, w=BW, h=BH)
    pul = slope_pulley(c, s, BH / 2, r=0.07, over=0.12)
    hx = pul.center[0] + pul.r
    hook = (hx, 0.75)
    ph.rope_over(c, pul, tuple(crate.side("right")), hook)
    bucket(c, hook)
    d, h = S * RP_D, S * RP_H
    c.label((0.62 * d, 0.0), "d", pos="above", gap=4)
    c.label((d, 0.45 * h), "h", pos="left", gap=4)
    c.label(tuple(s.at(0.25 * s.length, 0.0)), "L", pos="below right", gap=3)
    c.view(-0.2, d + 0.65, -0.2, h + 0.4)
