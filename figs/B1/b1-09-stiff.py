"""B1, Chapter 9, fig:mus-stiff, Section 2 (stiff strings). The ratio f_n / (n f_1) = sqrt(1 + B n^2) of
eq:mus-stiff for n = 1 to 10 and two steel strings of 650 mm: the plain high E string of ex:mus-high-e, 0.254 mm at
73.1 N, B = 1.3e-5, and a plain steel wire of 0.995 mm tuned to low E at 70 N, B = 3.2e-3 (_b1_09). The second
climbs to 1.15 at n = 10; the first stays below 1.001."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_09 import B_HIGH, B_LOW, stretch

ALT = ("A graph of the frequency of mode n over n times the fundamental, from 0.98 to 1.18, against n from 0 to 10. "
       "Dots for the high E string lie on a flat line at 1 for all ten modes. Dots for a plain steel wire tuned to "
       "low E start near 1 and climb faster and faster, to about 1.15 at mode 10. The two rows are labelled high "
       "E, 0.254 mm and steel low E, 0.995 mm.")


@figure("b1-09-stiff", size=(3.8, 2.6), aspect="auto", alt=ALT)
def stiff(c):
    ph.plot_frame(c, 0, 10.8, 0.98, 1.18, x="n", y=r"f_n/(n f_1)", xticks=range(0, 11, 2),
                  yticks=[1.00, 1.05, 1.10, 1.15], yticklabels=["1.00", "1.05", "1.10", "1.15"], grid=True)
    c.curve([(n / 4, stretch(n / 4, B_LOW)) for n in range(4, 41)], color="accent", width=1.0)
    c.segment((1.0, stretch(1, B_HIGH)), (10.0, stretch(10, B_HIGH)), color="muted", width=0.8)
    for n in range(1, 11):
        c.point((n, stretch(n, B_LOW)), color="accent", r=1.8)
        c.point((n, stretch(n, B_HIGH)), color="ink", r=1.8)
    c.text((6.0, 1.0), "high E, 0.254 mm", pos="below", halo=True)
    c.text((7.0, stretch(7, B_LOW)), "steel low E, 0.995 mm", pos="above left", halo=True)
