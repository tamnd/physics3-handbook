"""M2, Chapter 1, fig:sho-opening. A phone in a zip bag on a soft spring, and the record of its vertical acceleration.

(a) The set-up of the lab: a spring from a hook, a zip bag with a phone in it. (b) Top: the computed record of
`phone_acc` (the period 0.60 s, 3.0 cm at the start, the amplitude falling as exp(-t/35 s)) for 30 s. Bottom: the
first and the last 1.8 s, three periods each, with light lines at the crests. The crests of the end window fall at
the same places as the crests of the start window, because 28.2 s is 47 periods.
"""

import math

from _m2_01 import PHONE_T, X, phone, phone_acc, zip_bag

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T_END = 30.0
W0 = 28.2
assert abs(W0 / PHONE_T - round(W0 / PHONE_T)) < 1e-9

ALT = ("(a) A spring hangs from a hook under a shelf. A zip bag with a phone in it hangs from the lower end of the "
       "spring. (b) Top: a graph of the vertical acceleration in metres per second squared against time from 0 to 30 "
       "seconds. The trace swings up and down so fast that it looks like a band, about 3.3 high at the start and "
       "about 1.4 at the end. Bottom: two short windows of the same record, the first 1.8 seconds and the last 1.8 "
       "seconds, each with three swings. The crests of the two windows line up with the same light vertical lines, "
       "but the swings at the end are less than half as tall as at the start.")


@figure("m2-01-opening", size=(FULL, 2.9), panels=2, ratios=(0.42, 1.6), share=False, alt=ALT)
def opening(a, b):
    ph.ceiling(a, -0.6, 0.6, 3.0)
    a.segment((0, 3.0), (0, 2.8), color="ink", width=ph.PART)
    ph.spring(a, (0, 2.8), (0, 1.25), coils=9, width=0.22)
    zip_bag(a, (0, 0.75))
    phone(a, (0, 0.7))
    a.caption = "the set-up"

    top = ph.Frame(b, (0, T_END), (-4, 4), box=(0, 2.7, 9.2, 4.7))
    top.axes("t", "a", "s", "m/s^2", xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[-4, 0, 4], grid=False)
    ts = [k * T_END / 6000 for k in range(6001)]
    top.curve((ts, list(phone_acc(ts))), color=X, width=0.5)
    for k, (t0, word) in enumerate(((0.0, "start"), (W0, "end"))):
        f = ph.Frame(b, (t0, t0 + 1.8), (-4, 4), box=(k * 5.3, 0, k * 5.3 + 3.6, 1.6))
        f.axes("t", "", "s" if k else "", "", xticks=[t0, t0 + 0.6, t0 + 1.2, t0 + 1.8],
               xticklabels=[f"{t0 + d:g}" for d in (0, 0.6, 1.2, 1.8)], yticks=[-4, 0, 4], grid=False)
        for j in range(3):
            tc = t0 + j * PHONE_T
            b.segment(f(tc, -4), f(tc, 4), color="light", width=style.GRID)
        tt = [t0 + 1.8 * i / 400 for i in range(401)]
        f.curve((tt, list(phone_acc(tt))), color=X)
        b.text(f(t0 + 0.9, 4), word, pos="above", gap=2)
    b.caption = "the vertical acceleration, computed"
