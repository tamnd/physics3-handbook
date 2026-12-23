"""S14, Chapter 11, fig:drg-fall-fbd (02-drg-terminal, moving figure drg-fall). The shuttlecock of _s14_11a.py
(SH_M = 5.0 g, SH_B = 1.0e-3 kg/m, v_t = 7.00 m/s) at three moments of its fall: (a) at the release, v = 0, no drag;
(b) midway, v = v_t / sqrt(2) = 4.95 m/s, drag half the weight; (c) at the terminal speed, drag equal to the weight.
The weight is drawn from the middle of the cork, down; the drag of the air from the top of the skirt, up; both to one
scale (K units of the drawing for each mN). The velocity is an open arrow on the left, its length in proportion to v.
"""

from _s14_02a import open_arrow
from _s14_11a import SH_B, SH_VMID, SH_VT, SH_W, shuttle

from phb.figlib import figure
from phb.figlib import physics as ph

K = 0.9 / (SH_W * 1e3)   # units of the drawing for each mN: the weight is 0.9 long
KV = 0.09                # units of the drawing for each m/s
S = 0.7                  # the size of the shuttlecock

ALT = ("Three panels, each with a shuttlecock that falls cork first. A blue arrow marked weight points down from the "
       "cork, with the same length in all panels. (a) No other arrow; the speed is zero, and the acceleration is g. "
       "(b) A red arrow marked drag of the air points up from the top of the feathers, half as long as the weight; "
       "an open arrow on the left points down, marked velocity; the acceleration is g over 2. (c) The red arrow is as "
       "long as the weight, and the open arrow is longer; the acceleration is zero.")


@figure("s14-11-fall-fbd", size=(5.1, 2.6), panels=3, share=True, alt=ALT)
def fall_fbd(a, b, c):
    for p, v, cap, acc in ((a, 0.0, "release", "a = g"), (b, SH_VMID, "midway", "a = g/2"),
                           (c, SH_VT, "terminal speed", "a = 0")):
        p.caption = cap
        top = shuttle(p, (0.0, 0.0), s=S)
        dn = ph.force(p, (0.0, 0.0), (0.0, -K * SH_W * 1e3), kind="weight")
        p.text((0.0, -0.6 * K * SH_W * 1e3), "weight", pos="right", gap=4, color=ph.FORCES["weight"])
        drag = SH_B * v * v * 1e3
        if drag > 0:
            ph.force(p, top, (0.0, K * drag), kind="drag")
            p.text((0.0, top[1] + 0.5 * K * drag), "drag of the air", pos="right", gap=4,
                   color=ph.FORCES["drag"])
            open_arrow(p, (-0.5, 0.45), (-0.5, 0.45 - KV * v), color="ink", w=0.03, head=0.12)
            p.text((-0.5, 0.45 - 0.5 * KV * v), "velocity", pos="left", gap=5)
        else:
            p.label((-0.2, 0.25), "v = 0", pos="left", gap=3)
        p.label((0.0, -1.2), acc, pos="below", gap=3)
        p.view(-1.15, 1.25, -1.45, 1.6)
