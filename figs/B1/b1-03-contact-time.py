"""B1, Chapter 3, fig:bnc-contact-time, Section 2 (where the energy goes). The contact time against the speed of the
bounce, as a fraction of the contact time at 1 m/s, on logarithmic axes. The linear spring (eq:bnc-contact-time) gives
t_c independent of v; the Hertz contact (eq:bnc-hertz-time) gives t_c proportional to v^(-1/5). Both are models. The
dot marks ten times the speed, 10^(-1/5) = 0.631."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

L = math.log10
H10 = 10 ** (-1 / 5)
assert abs(H10 - 0.631) < 5e-4

ALT = ("A graph with logarithmic axes: the contact time as a fraction of its value at 1 metre per second, with ticks "
       "at 0.4, 0.6, 0.8 and 1, against the speed v in metres per second, with ticks at 1, 3, 10, 30 and 100. A "
       "level line at 1 is labelled linear spring. A straight line falls from 1 at 1 metre per second to 0.4 at 100 "
       "metres per second and is labelled Hertz. A dot on it marks 0.631 at 10 metres per second.")


@figure("b1-03-contact-time", size=(4.2, 2.3), aspect="auto", alt=ALT)
def contact_time(c):
    yt = [0.4, 0.6, 0.8, 1.0]
    xt = [1, 3, 10, 30, 100]
    ph.plot_frame(c, 0, 2, L(0.35), L(1.25), x="v", xunit="m/s", y=r"t_\mathrm{c}/t_\mathrm{c}(1\ \mathrm{m/s})",
                  xticks=[L(v) for v in xt], xticklabels=[str(v) for v in xt],
                  yticks=[L(y) for y in yt], yticklabels=["0.4", "0.6", "0.8", "1"])
    c.curve([(0, 0), (2, 0)], color="series1")
    c.curve([(0, 0), (2, -2 / 5 * 1)], color="series2")
    c.text((1.5, 0), "linear spring", pos="above", color="series1")
    c.text((0.55, -0.11), "Hertz", pos="below left", color="series2")
    c.point((1, L(H10)), r"0.631", pos="above right", color="series2", r=2.2)
