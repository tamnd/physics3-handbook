"""F2, Chapter 5, fig:bdg-before-after. The budget of the simulated phone pendulum (_f2_05) before and after the
pencil, as horizontal bars of the size of each contribution u_i(g) in m/s^2, on one scale for both panels, with the
combined standard uncertainty u_c as a last bar. The largest contribution is drawn in the accent colour. (a) Before:
the centre of mass from a guess of +-10 mm. (b) After: the centre of mass from the pencil. The values come from the
budgets of _f2_05, which asserts them; the asserts here check the numbers that the caption prints.
"""

from _f2_05 import CH_A, CH_B, LABELS, NAMES, UC_A, UC_B

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert (round(CH_B["d"], 3), round(UC_B, 3)) == (0.070, 0.071)
assert [round(abs(CH_A[k]), 3) for k in ("d", "k2", "ell")] == [0.015, 0.008, 0.006] and round(UC_A, 3) == 0.019

ALT = ("Two horizontal bar charts on one scale from 0 to 0.08 m/s^2, each with seven bars labelled l, d, T, theta_0, "
       "r_g^2, C_b and u_c. (a) The bar of d reaches 0.070 and the bar of u_c 0.071; the other bars are short. "
       "(b) The bar of d reaches 0.015, the bar of r_g^2 0.008, the bar of l 0.006 and the bar of u_c 0.019; the "
       "bars of T, theta_0 and C_b are short.")

XMAX = 0.08


def bars(c, ch, uc):
    f = ph.Frame(c, (0, XMAX), (0, 8), box=(0, 0, 1.75, 2.0))
    f.axes("", "", "", "", xticks=(0, 0.02, 0.04, 0.06, 0.08), yticks=[], grid=False, over=(0.12, 0.0))
    big = max(NAMES, key=lambda k: abs(ch[k]))
    rows = [(LABELS[k], abs(ch[k]), "accent" if k == big else "muted") for k in NAMES]
    rows.append((r"u_\mathrm{c}", uc, "ink"))
    for i, (lab, v, col) in enumerate(rows):
        y = 7.3 - i - (0.35 if i == 6 else 0)
        c.polygon([f(0, y - 0.32), f(v, y - 0.32), f(v, y + 0.32), f(0, y + 0.32)], color=col, width=style.CTRL,
                  fill=col if col == "ink" else ("accent" if col == "accent" else "light"))
        c.label(f(0, y), lab, pos="left", gap=4)
        if v > 0.004 or i == 6:
            c.label(f(v, y), f"{v:.3f}", pos="right", gap=3, size="footnotesize")
    c.label(f(XMAX, 0) + (0.12, 0), r"u_i(g)\ (\mathrm{m/s^2})", pos="below", gap=12)


@figure("f2-05-before-after", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def before_after(a, b):
    bars(a, CH_B, UC_B)
    a.caption = "before the pencil"
    bars(b, CH_A, UC_A)
    b.caption = "after the pencil"
