"""Q2, Chapter 2, fig:sst-lab-setup. Two pipes of 300 mm in a line, cut open along the axis: the earphone in the
washer on the left, the washer with the hole in the middle, the microphone of the phone at the hole on the right. The
lengths are to scale, the widths are drawn twice as large.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L, R, T = 4.2, 0.51, 0.07                                 # 300 mm, 18.2 mm twice as wide, half of a washer
ALT = ("Two tubes lie in one line on a strip of card, cut open from the side. At the left end a washer closes "
       "the first tube, and the tip of an earphone fills its hole. A washer with an open hole stands where the "
       "tubes meet. At the right end a third washer has a small hole, and a phone lies against it with its lower "
       "edge, held up by a book. Clay seals the gaps. Dimension arrows give the length L of each tube.")


def washer(c, x, hole):
    for s in (1, -1):
        c.polygon([(x - T, s * hole), (x + T, s * hole), (x + T, s * (R + 0.12)), (x - T, s * (R + 0.12))],
                  fill="ink!70", color="ink", width=style.AXIS)


@figure("q2-02-lab-setup", size=(FULL, 1.8), alt=ALT)
def lab_setup(c):
    end = 2 * L + 3 * T
    c.polygon([(-1.2, -0.75), (end + 2.4, -0.75), (end + 2.4, -0.63), (-1.2, -0.63)], fill="muted!50", color="muted",
              width=style.AXIS)
    for x in (T, L + 2 * T):
        for s in (1, -1):
            c.polygon([(x, s * R), (x + L - T, s * R), (x + L - T, s * (R + 0.09)), (x, s * (R + 0.09))],
                      fill="accent!50", color="accent", width=style.AXIS)
        ph.dimension(c, (x, R + 0.42), (x + L - T, R + 0.42), "L", offset=0)
    washer(c, 0, 0.12)
    washer(c, L + T, 0.13)
    washer(c, end, 0.09)
    c.polygon([(-0.55, -0.2), (-0.2, -0.2), (-0.07, -0.1), (0.12, -0.1), (0.12, 0.1), (-0.07, 0.1), (-0.2, 0.2),
               (-0.55, 0.2)], fill="white", color="ink", width=style.VECTOR)
    c.path([(-0.55, 0), (-0.8, 0.05), (-0.95, 0.4), (-1.0, 1.0)], color="ink", width=style.VECTOR)
    c.text((-0.75, 0.75), "earphone", pos="right", size="footnotesize", gap=3)
    c.polygon([(end + 0.2, -0.13), (end + 2.2, -0.13), (end + 2.2, 0.13), (end + 0.2, 0.13)], fill="ink!80",
              color="ink", width=style.AXIS)
    c.polygon([(end + 0.5, -0.63), (end + 2.0, -0.63), (end + 2.0, -0.13), (end + 0.5, -0.13)], fill="muted!50",
              color="muted", width=style.AXIS)
    c.text((end + 1.25, -0.38), "book", pos="center", size="footnotesize")
    c.text((end + 1.2, 0.13), "phone", pos="above", size="footnotesize", gap=3)
    for s in (1, -1):
        c.polygon([(end + T, s * 0.11), (end + 0.2, s * 0.11), (end + 0.2, s * 0.24), (end + T, s * 0.3)], fill="muted",
                  color="muted", width=style.AXIS)
    c.text((L + T, -0.75), "washer with a hole", pos="below", size="footnotesize", gap=3)
