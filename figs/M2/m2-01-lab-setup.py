"""M2, Chapter 1, fig:sho-lab-setup. The set-up of lab:sho-phone-spring, and the idea of der:sho-spring-mass.

(a) To scale, in decimetres: the spring hangs from a hook under a shelf; with no load its lower end is 1.0 dm below
the shelf. The phone (0.75 dm by 1.5 dm) is in a zip bag on a clip at the lower end, and a bag of water hangs from
the zip bag. With the phone, the bag and the clip (0.205 kg) the spring is stretched by Delta = 8.4 cm, the first
row of the table in the lab. A tape measure hangs beside it with its zero at the shelf. (b) The spring of length ell
at the instant when its lower end moves down at the speed v: a small piece at the distance s from the top moves at
(s/ell) v, so the bars of speed (drawn across, to the right) grow in a straight line from zero at the top to v at the end.
"""

from _m2_01 import V, phone, zip_bag
from _m2_01_lab import X

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

END0 = -1.0                 # dm, the lower end with no load
DELTA = X[0] / 10           # dm, the stretch with no water
END = END0 - DELTA
BAG_TOP = END - 0.12
BAG_C = BAG_TOP - 0.95
BAG_BOT = BAG_C - 0.95
assert abs(DELTA - 0.84) < 1e-12

ALT = ("(a) A side view, to scale. A spring hangs from a hook under a shelf. A dashed line marks where its lower end "
       "is with no load, and a second dashed line marks where it is now, lower by Delta. A clip on the lower end holds "
       "a zip bag with a phone in it, and a small round bag of water hangs under the zip bag. A tape measure hangs "
       "from the shelf beside the spring, marked every centimetre. (b) A spring of length l hangs from a fixed top "
       "with a block m at its lower end. Beside it, horizontal bars show the speed of each part of the spring at one "
       "instant: zero at the top, growing in a straight line to v at the lower end. A small piece of the spring at "
       "the distance s from the top has the speed s over l times v.")


@figure("m2-01-lab-setup", size=(FULL, 3.0), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def setup(a, b):
    a.view(-1.9, 1.6, -4.55, 0.35)
    ph.ceiling(a, -1.7, 1.3, 0.0)
    a.segment((0, 0), (0, -0.1), color="ink", width=ph.PART)
    ph.spring(a, (0, -0.1), (0, END), coils=12, width=0.22)
    a.segment((0, END), (0, BAG_TOP), color="ink", width=ph.PART)
    zip_bag(a, (0, BAG_C), w=0.95, h=1.9)
    phone(a, (0, BAG_C - 0.05), w=0.75, h=1.5)
    a.segment((0, BAG_BOT), (0, BAG_BOT - 0.15), color="ink", width=style.CTRL)
    a.circle((0, BAG_BOT - 0.5), 0.36, color="muted", width=style.CTRL, fill=tint("muted", 0.7))
    a.text((0.36, BAG_BOT - 0.5), "water", pos="right", size="small", gap=3)
    a.text((0.48, BAG_C + 0.6), "phone in a zip bag", pos="right", size="small", gap=3)
    a.text((0.11, -0.55), "spring", pos="right", size="small", gap=3)
    for y in (END0, END):
        a.segment((-1.05, y), (0.25, y), color="muted", width=style.CONSTR, dash="dashed")
    a.segment((-0.95, END0), (-0.95, END), color="ink", width=style.CTRL, arrow="<->")
    a.label((-0.95, (END0 + END) / 2), "\\Delta", pos="right", gap=2)
    x0, x1 = -1.5, -1.3
    a.path([(x0, 0), (x1, 0), (x1, -3.0), (x0, -3.0)], color="ink", width=style.CTRL, closed=True, fill="white")
    for k in range(31):
        y = -k / 10
        a.segment((x1, y), (x1 - (0.1 if k % 10 == 0 else 0.05 if k % 5 == 0 else 0.03), y), color="ink",
                  width=style.CONSTR)
    for k in (10, 20):
        a.label((x0, -k / 10), f"{k}\\ \\mathrm{{cm}}", pos="left", size="footnotesize", gap=2)
    a.text((x0 + 0.1, -3.0), "tape measure", pos="below", size="small", gap=3)
    a.caption = "the set-up"

    b.view(-1.6, 2.4, -4.55, 0.35)
    ph.ceiling(b, -0.6, 0.6, 0.0)
    L = 3.0
    ph.spring(b, (0, 0), (0, -L), coils=12, width=0.22)
    ph.block(b, (0, -L - 0.3), 0.7, 0.6, label="m", fill="ink")
    b.segment((0.45, 0.15), (0.45, -L - 0.1), color="ink", width=style.AXIS)
    for s in (0.6, 1.2, 1.8, 2.4, 3.0):
        b.segment((0.45, -s), (0.45 + 0.4 * s, -s), color=V, width=2.4)
    b.segment((0.45, 0), (0.45 + 0.4 * L, -L), color="muted", width=style.CONSTR, dash="dashed")
    b.text((0.45, 0.15), "speed", pos="above right", size="small", gap=2)
    b.label((0.45 + 0.4 * L, -L), "v", pos="right", color=V, gap=3)
    b.label((0.45 + 0.4 * 1.8, -1.8), "\\frac{s}{\\ell}\\,v", pos="right", color=V, gap=3)
    b.segment((-0.45, 0), (-0.45, -1.8), color="ink", width=style.CTRL, arrow="<->")
    b.label((-0.45, -0.9), "s", pos="left", gap=2)
    b.segment((-1.0, 0), (-1.0, -L), color="ink", width=style.CTRL, arrow="<->")
    b.label((-1.0, -L / 2), "\\ell", pos="left", gap=2)
    b.region([(-0.25, -1.75), (0.25, -1.75), (0.25, -1.85), (-0.25, -1.85)], "series2", k=0.4, edge="series2")
    b.caption = "the speed along the spring"
