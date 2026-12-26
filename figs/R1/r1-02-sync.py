"""R1, Chapter 2, fig:pst-sync. Einstein's rule step by step (eq:pst-einstein-rule and eq:pst-offset).

Clocks A and B are 3.0 km apart, so light takes 10.0 us each way, and B starts 4.0 us ahead of A (_r1_02).
(a) A sends a flash at t1 = 0, when B reads 4.0 us. (b) The flash reaches B, which reads t2 = 14.0 us; A reads 10.0
us at that moment. (c) The flash is back at A at t4 = 20.0 us. (d) The midpoint (t1 + t4)/2 is 10.0 us, so B is
ahead by delta = 4.0 us and is set back by that much.
"""

from _r1_02 import AHEAD, DELTA, T1, T2, T4

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XA, XB = 0.0, 4.0                 # the two clocks in the drawing
assert round(AHEAD * 1e6, 1) == 4.0 and round((T1 + T4) / 2 * 1e6, 1) == 10.0 and round(DELTA * 1e6, 1) == 4.0
assert round((T4 + AHEAD) * 1e6, 1) == 24.0 and round(T2 * 1e6, 1) == 14.0

ALT = ("Four panels in two rows. Each shows clock A on the left and clock B on the right, 3.0 kilometres apart, with "
       "their readings. In the first, A sends a flash at t1 equal to 0, when B reads 4.0 microseconds. In the "
       "second the flash reaches B, which reads t2 equal to 14.0 microseconds, while A reads 10.0. In the third the "
       "flash is back at A, which reads t4 equal to 20.0 microseconds. In the fourth the midpoint of t1 and t4 is "
       "10.0 microseconds, so B is ahead by delta equal to 4.0 microseconds and is set back by that much.")


def clock(c, p, r=0.24):
    x, y = p
    c.circle(p, r, color="ink", width=ph.PART, fill="white")
    c.segment(p, (x, y + 0.75 * r), color="ink", width=style.VECTOR)
    c.segment(p, (x + 0.55 * r, y + 0.2 * r), color="ink", width=style.VECTOR)


def scene(c, read_a: str, read_b: str, flash=None, going: int = 0):
    ph.ground(c, -0.6, 4.6, 0.0)
    for x, name, read in ((XA, "A", read_a), (XB, "B", read_b)):
        c.segment((x, 0.0), (x, 0.36), color="ink", width=ph.PART)
        clock(c, (x, 0.6))
        c.label((x, 0.6), r"\mathrm{" + name + "}", pos="above", gap=8)
        c.label((x, 0.0), read, pos="below", gap=5)
    if flash is not None:
        c.point((flash, 0.6), color="accent", r=3.2)
        if going:
            c.arrow((flash + going * 0.35, 0.6), (flash + going * 1.4, 0.6), color="accent", width=1.1)


@figure("r1-02-sync", size=(FULL, 3.4), panels=4, cols=2, alt=ALT)
def sync(a, b, cc, d):
    scene(a, r"t_1 = 0", r"4.0\ \mu\mathrm{s}", flash=XA, going=1)
    ph.dimension(a, (XA, 1.35), (XB, 1.35), r"3.0\ \mathrm{km}")
    a.caption = "A sends"
    scene(b, r"10.0\ \mu\mathrm{s}", r"t_2 = 14.0\ \mu\mathrm{s}", flash=XB, going=-1)
    b.caption = "B reflects"
    scene(cc, r"t_4 = 20.0\ \mu\mathrm{s}", r"24.0\ \mu\mathrm{s}", flash=XA)
    cc.caption = "A receives"
    scene(d, r"(t_1 + t_4)/2 = 10.0\ \mu\mathrm{s}", r"\delta = 4.0\ \mu\mathrm{s}")
    d.text((XB, 1.15), "set back", pos="above", color="accent", gap=6)
    d.caption = "B is set"
