"""F2, Chapter 5, fig:bdg-fg5-phone. Two uncertainty budgets of g on one logarithmic scale of the contribution, in
m/s^2, from 1e-9 to 1e-1. (a) The simulated phone pendulum after the pencil (_f2_05): its six contributions as
dots, with u_c as a vertical mark. (b) The FG5 absolute gravimeter: the fifteen terms of its instrumental budget
(Niebauer et al. 1995, as reprinted by Rodriguez Pujol 2005; data/F2/fg5-budget), 1 microgal = 1e-8 m/s^2, as dots
stacked where terms are equal, with u_c as a vertical mark. The asserts check the numbers of the caption.
"""

import math

from _f2_05 import CH_A, NAMES, UC_A

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

# the fifteen terms of the FG5 budget, in microgal, in the order of data/F2/fg5-budget/extract/budget.csv
FG5_UGAL = [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.6, 0.1, 0.3, 0.4, 0.1, 0.6, 0.2, 0.3, 0.2]
FG5 = [v * 1e-8 for v in FG5_UGAL]
FG5_UC = math.sqrt(sum(v * v for v in FG5))
PHONE = sorted(abs(CH_A[k]) for k in NAMES)
assert len(FG5) == 15 and round(math.sqrt(sum(v * v for v in FG5_UGAL)), 3) == 1.105
assert (f"{PHONE[0]:.1e}", f"{PHONE[-1]:.1e}", f"{UC_A:.1e}") == ("1.3e-03", "1.5e-02", "1.9e-02")
assert (f"{min(FG5):.0e}", f"{max(FG5):.0e}", f"{FG5_UC:.1e}") == ("1e-09", "6e-09", "1.1e-08")
assert math.log10(PHONE[0] / max(FG5)) > 5

ALT = ("Two strips on one logarithmic scale from 10^-9 to 10^-1 m/s^2. (a) Six dots lie between about 0.0013 and "
       "0.015, with a vertical mark labelled u_c at 0.019. (b) Fifteen dots lie between 10^-9 and 6 x 10^-9: a "
       "column of eight dots at 10^-9, two at 2 x 10^-9, two at 3 x 10^-9, one at 4 x 10^-9 and two at "
       "6 x 10^-9, with a vertical mark labelled u_c at 1.1 x 10^-8. The space between the two groups is empty.")


def strip(c, values, uc, h):
    f = ph.Frame(c, (-9, -1), (0, h), box=(0, 0, 11.5, h))
    c.path([f(-9.15, 0), f(-1, 0) + (0.2, 0)], color="ink", width=style.AXIS, arrow="->")
    for e in range(-9, 0):
        c.tick(f(e, 0), (0, 1))
        c.label(f(e, 0), f"10^{{{e}}}", pos="below", gap=2.6)
    seen = {}
    for v in values:
        key = round(v, 12)
        n = seen.get(key, 0)
        seen[key] = n + 1
        c.point(f(math.log10(v), 0.13 + 0.11 * n), color="ink", r=1.8)
    x = math.log10(uc)
    c.segment(f(x, 0), f(x, h - 0.1), color="accent", width=style.CURVE)
    c.label(f(x, h - 0.1), r"u_\mathrm{c}", pos="above", color="accent", gap=2)
    c.label(f(-1, 0) + (0.2, 0), r"u_i(g)\ (\mathrm{m/s^2})", pos="below", gap=14)


@figure("f2-05-fg5-phone", size=(FULL, 3.0), panels=2, cols=1, share=True, alt=ALT)
def fg5_phone(a, b):
    strip(a, PHONE, UC_A, 0.5)
    a.caption = "the phone pendulum"
    strip(b, FG5, FG5_UC, 1.15)
    b.caption = "the FG5"
