"""F2, Chapter 13, fig:rpt-tfactor. The coverage factor t_95(nu) for 95 percent against the degrees of freedom nu.

The axis of nu is logarithmic, from 2 to 1000. The curve falls from 4.303 and flattens toward 1.960, the normal
value, written at the right end. A dashed line marks k = 2; the curve crosses it between nu = 60 and 61 (NU_K2).
Three dots mark the mean of five readings (nu = 4), the book of ex:rpt-book (nu = 6) and the milestone (nu = 273).
"""

import math

from _f2_13 import BK_K, BK_NU, K95_N, K95_T4, MS_K95, MS_NU, NU_K2, t_factor

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DOTS = ((4, K95_T4), (math.floor(BK_NU), BK_K), (math.floor(MS_NU), MS_K95))
assert [(n, f"{k:.3f}") for n, k in DOTS] == [(4, "2.776"), (6, "2.447"), (273, "1.969")]
assert NU_K2 == 61 and f"{t_factor(0.95, 2):.3f}" == "4.303" and f"{K95_N:.3f}" == "1.960"

ALT = ("A falling curve of the coverage factor t 95 against nu, on a logarithmic axis marked 2, 10, 100 and 1000, with "
       "the vertical axis marked 2, 3 and 4. The curve starts at 4.30 at nu = 2, drops fast and flattens. A dashed "
       "horizontal line marks k = 2, and the curve crosses it near nu = 60. The value 1.960 is written at the right "
       "end of the curve. Three dots on the curve: 2.776 at nu = 4, 2.447 at nu = 6 and 1.969 at nu = 273.")


@figure("f2-13-tfactor", size=(FULL, 2.4), aspect="auto", alt=ALT)
def tfactor(c):
    lo, hi = math.log10(2), 3.0
    f = ph.Frame(c, (lo, hi), (1.8, 4.5), box=(0, 0, 4.2, 2.0))
    f.axes(r"\nu", r"t_{95}", "", "", xticks=(lo, 1, 2, 3), xticklabels=("2", "10", "100", "1000"),
           yticks=(2, 3, 4), grid=False, over=0.1)
    c.segment(f(lo, 2.0), f(hi, 2.0), color="muted", width=style.CTRL, dash="dashed")
    c.label(f(0.75, 2.0), r"k = 2", pos="above", gap=3)
    f.curve(lambda x: t_factor(0.95, 10 ** x), lo, hi, color="accent", width=style.CURVE, n=300)
    c.label(f(hi, t_factor(0.95, 1000)), r"\to 1.960", pos="above left", gap=3)
    for n, k in DOTS:
        f.point(math.log10(n), k, color="ink", r=1.9)
        c.label(f(math.log10(n), k), f"{k:.3f}", pos="above right", gap=2.5)
