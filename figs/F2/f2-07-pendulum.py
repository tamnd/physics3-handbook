"""F2, Chapter 7, fig:cov-pendulum. The budget of the pendulum of Chapter 5 with the covariance of its two lengths,
which are read with one tape (ex:cov-pendulum, _f2_07 and _f2_05).

The six terms c_i^2 u^2(x_i) and the cross term 2 c_ell c_d u(ell, d) as horizontal bars, in units of 1e-5 m^2/s^4,
from the largest down: d 23.42, r_g^2 6.31, ell 3.70, the cross term 2.46, C_b 0.88, theta_0 0.29 and T 0.18. The
cross term is shaded apart and is 6.6 percent of the total, 37.25. The asserts check the numbers.
"""

from _f2_07 import P5_CROSS, P5_CROSS_SHARE, P5_TERMS, UC5_COV, _p5

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K = 1e5
ROWS = sorted([(_p5.LABELS[k], K * v, False) for k, v in P5_TERMS.items()] +
              [(r"2c_\ell c_d\,u(\ell, d)", K * P5_CROSS, True)], key=lambda r: -r[1])
VALS = [f"{v:.2f}" for _, v, _ in ROWS]
assert VALS == ["23.42", "6.31", "3.70", "2.46", "0.88", "0.29", "0.18"]
assert f"{K * UC5_COV ** 2:.2f}" == "37.25" and round(100 * P5_CROSS_SHARE) == 7
assert abs(sum(v for _, v, _ in ROWS) / (K * UC5_COV ** 2) - 1) < 1e-3     # u_c of Chapter 5 comes from its steps

ALT = ("Seven horizontal bars on an axis in units of 10^-5 m^2/s^4 from 0 to 25, from the longest at the top: d, "
       "23.42; r_g squared, 6.31; ell, 3.70; the cross term 2 c_ell c_d u(ell, d), 2.46, shaded differently; C_b, "
       "0.88; theta_0, 0.29; and T, 0.18. Beside the cross term, the words 7 percent of the total.")


@figure("f2-07-pendulum", size=(FULL, 2.3), alt=ALT)
def pendulum(c):
    xmax = 25
    n = len(ROWS)
    f = ph.Frame(c, (0, xmax), (0, n + 0.2), box=(0, 0, 3.6, 2.2))
    f.axes(r"c_i^2u^2", "", r"10^{-5}\ \mathrm{m^2/s^4}", "", xticks=(0, 5, 10, 15, 20, 25), yticks=[], grid=False,
           over=(0.15, 0.0))
    for i, ((lab, v, cross), txt) in enumerate(zip(ROWS, VALS, strict=True)):
        y = n - 0.4 - i
        col = "accent" if cross else "muted"
        c.polygon([f(0, y - 0.32), f(v, y - 0.32), f(v, y + 0.32), f(0, y + 0.32)], color=col, width=style.CTRL,
                  fill=col if cross else "light")
        c.label(f(0, y), lab, pos="left", gap=4)
        c.label(f(v, y), txt, pos="right", gap=3, size="footnotesize")
        if cross:
            c.label(f(v, y) + (0.75, 0), rf"\text{{{100 * P5_CROSS_SHARE:.0f}\% of the total}}", pos="right",
                    gap=3, color="accent", size="footnotesize")
