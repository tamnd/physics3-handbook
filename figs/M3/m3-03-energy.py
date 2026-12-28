"""M3, Chapter 3, fig:act-energy. The oscillator of @ex:act-two-rules: 1.0 kg, a period of 2.0 s, let go from rest at
0.10 m, in steps of 0.02 s for 10 s. (a) E/E0 against time for Euler's rule, which grows by 1 + (omega_0 Delta t)^2 at
every step to 7.17, and for the leapfrog, with the speed (x_{k+1} - x_{k-1})/(2 Delta t). (b) The leapfrog for the
first 4 s, magnified: E/E0 between 0.99901 and 1, with two dips in each period."""

import _m3_03b as kb
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TE, EE = kb.euler()
TL, _, EL = kb.leapfrog()
assert EE.max() < 7.5 and EL.min() > 0.9985
ALT = ("Two panels. (a) A graph of the energy over its starting value, from 0 to 8, against the time from 0 to 10 "
       "seconds. A curve for Euler's rule climbs ever faster from 1 to about 7. A flat line for the leapfrog stays "
       "at 1. (b) The leapfrog magnified, from 0.998 to 1.0005, over the first 4 seconds: the energy dips a "
       "little below 1 and comes back, twice in each period, and never goes above 1.")


@figure("m3-03-energy", size=(FULL, 2.4), panels=2, alt=ALT)
def energy(a, b):
    f = ph.Frame(a, (0, 10), (0, 8), box=(0, 0, 3.0, 2.0))
    f.axes("t", r"E/E_0", xunit="s", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 2, 4, 6, 8])
    f.curve((TE, EE), color="series1", width=style.VECTOR)
    f.curve((TL, EL), color="series2", width=style.VECTOR, dash="dashed")
    a.text(f(5.5, EE[275]), "Euler", pos="above left", gap=3, color="series1")
    a.text(f(9, 1), "leapfrog", pos="above", gap=3, color="series2")
    a.caption = "two rules"
    g = ph.Frame(b, (0, 4), (0.998, 1.0005), box=(0, 0, 3.0, 2.0))
    g.axes("t", r"E/E_0", xunit="s", xticks=[0, 1, 2, 3, 4], yticks=[0.998, 0.999, 1.0],
           yticklabels=["0.998", "0.999", "1"])
    m = TL <= 4 + 1e-9
    g.curve((TL[m], EL[m]), color="series2", width=style.VECTOR, dash="dashed")
    b.caption = "the leapfrog, magnified"
