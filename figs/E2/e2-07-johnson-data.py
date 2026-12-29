"""E2, Chapter 7, fig:nse-johnson-data. The 23 values of Boltzmann's constant of Table I of Johnson (1928)
[johnson1928], p. 104, in units of 1e-16 erg/K = 1e-23 J/K, from resistors near 298 K: their mean 1.27 and mean
deviation 13 % (as the paper gives on p. 105), and the exact value of today, 1.380649 (CODATA, exact in the SI since
2019).
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K = (1.27, 1.15, 1.09, 0.99, 1.18, 0.95, 1.18, 1.13, 1.14, 1.30, 1.26, 1.09, 1.14, 1.14, 1.46, 1.47, 1.28, 1.38,
     1.49, 1.13, 1.64, 1.70, 1.63)
MEAN = sum(K) / len(K)
DEV = sum(abs(k - MEAN) for k in K) / len(K) / MEAN
K_SI = 1.380649
assert len(K) == 23 and round(MEAN, 2) == 1.27 and round(DEV, 2) == 0.13
assert abs((K_SI - MEAN) / K_SI - 0.081) < 0.002

ALT = ("A graph of 23 points, the value of Boltzmann's constant from each run of Johnson's Table I, against the "
       "number of the run from 1 to 23, on a scale from 0.8 to 1.8 times 10 to the minus 23 joules per kelvin. The "
       "points scatter between 0.95 and 1.70. A solid line marks their mean, 1.27, and a dashed line higher up "
       "marks the exact value of today, 1.38.")


@figure("e2-07-johnson-data", size=(FULL, 1.9), alt=ALT)
def johnson_data(c):
    f = ph.Frame(c, (0, 24), (0.8, 1.8), box=(0, 0, 4.0, 1.5))
    f.axes("run", r"k_\mathrm{B}", "", r"10^{-23}\ J/K", xticks=[1, 5, 10, 15, 20, 23],
           yticks=[0.8, 1.0, 1.2, 1.4, 1.6, 1.8], yticklabels=["0.8", "1.0", "1.2", "1.4", "1.6", "1.8"],
           grid=False)
    c.path([f(0, MEAN), f(24, MEAN)], color="accent", width=style.VECTOR)
    c.path([f(0, K_SI), f(24, K_SI)], color="ink", dash="dashed", width=style.VECTOR)
    for i, k in enumerate(K):
        f.point(i + 1, k, r=1.6, color="ink")
    c.label(f(24, MEAN), r"\mathrm{mean}\ 1.27", pos="right", size="footnotesize", color="accent", gap=3)
    c.label(f(24, K_SI), r"\mathrm{exact}\ 1.380649", pos="right", size="footnotesize", gap=3)
