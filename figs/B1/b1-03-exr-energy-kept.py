"""B1, Chapter 3, fig:bnc-exr-energy-kept, exr:bnc-energy-kept. The height h_n after the bounce n as a fraction of
the drop height h_0, h_n/h_0 = e^(2n), for a constant e and no air, against n from 0 to 40, on a logarithmic axis
from 1 down to 1e-4. Four balls in the series colours: ping-pong e = 0.94, tennis 0.745, basketball 0.767 and a
cold squash ball 0.35. Each ball is drawn while h_n/h_0 >= 1e-4. The dashed line is 1 percent of the drop height. The
asserts check the first n below 1 percent: 38, 8, 9 and 3."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

BALLS = [(r"\text{ping-pong, }e = 0.94", 0.94, "series1"), (r"\text{basketball, }e = 0.767", 0.767, "series2"),
         (r"\text{tennis, }e = 0.745", 0.745, "series3"), (r"\text{squash, }e = 0.35", 0.35, "series4")]
FLOOR = -4.0                     # log10 of the lowest height drawn


def first_below(e, f=0.01):
    n = 0
    while e ** (2 * n) >= f:
        n += 1
    return n


assert [first_below(e) for _, e, _ in BALLS] == [38, 9, 8, 3]
assert all(n == math.floor(math.log(0.01) / (2 * math.log(e))) + 1 for (_, e, _), n in zip(BALLS, [38, 9, 8, 3]))

ALT = ("A graph of h n over h 0 on a logarithmic axis, from 1 down to 10 to the minus 4, against the bounce number n, "
       "from 0 to 40. Four rows of dots joined by lines, each in its own colour, fall from 1 at n = 0 as straight "
       "lines on this axis. The ping-pong ball, e = 0.94, falls slowest and reaches about 0.007 at n = 40. The "
       "basketball, e = 0.767, and the tennis ball, e = 0.745, fall close together and come near 10 to the minus 4 at "
       "n = 17 and n = 15. The squash ball, e = 0.35, falls fastest and reaches about 2 times 10 to the minus 4 at n = "
       "4. A dashed horizontal line marks 10 to the minus 2. A legend at the lower right names the balls in their "
       "colours.")


@figure("b1-03-exr-energy-kept", size=(3.8, 2.4), aspect="auto", alt=ALT)
def energy_kept(c):
    ph.plot_frame(c, 0, 40, FLOOR, 0, x="n", y=r"h_n/h_0", xticks=[0, 10, 20, 30, 40], yticks=[-4, -3, -2, -1, 0],
                  yticklabels=[r"10^{-4}", r"10^{-3}", r"10^{-2}", r"10^{-1}", "1"])
    c.segment((0, -2), (40, -2), color="ink", width=0.6, dash="dashed")
    for k, (name, e, col) in enumerate(BALLS):
        pts = [(n, 2 * n * math.log10(e)) for n in range(41) if 2 * n * math.log10(e) >= FLOOR]
        c.path(pts, color=col, width=0.5)
        for p in pts:
            c.point(p, color=col, r=1.2)
        c.label((25, -2.6 - 0.42 * k), name, pos="right", color=col)
