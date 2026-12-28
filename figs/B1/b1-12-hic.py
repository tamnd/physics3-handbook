"""B1, Chapter 12, fig:saf-hic, Section 3 (helmets). (a) The resultant acceleration of the heads of the two dummies in
NHTSA test 10146 (data/B1/nhtsa-occupant, 0.2 ms steps), in units of g, with the worst window of each (_b1_12.hic,
windows of at most 15 ms) shaded under its curve: the passenger from 67.8 to 82.8 ms, mean 54.9 g, HIC15 = 335; the
driver from 77.6 to 92.6 ms, mean 38.7 g, HIC15 = 140. Both are as the report of the test gives (mga2017camry). The
passenger peaks at 58.6 g at 77.2 ms, the driver at 45.8 g at 84.0 ms. (b) The half sine of ex:saf-hic, 100 g for
10 ms: its worst window is the middle 6.7 ms, from 1.65 to 8.35 ms, mean 82.5 g, HIC = 415."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_12 import half_sine, hic, occupant

HEADS = {}
for who in ("passenger", "driver"):
    t, _, _, _, head = occupant(who)
    HEADS[who] = (t, head, hic(t, head))
P, D = HEADS["passenger"][2], HEADS["driver"][2]
assert round(P[0]) == 335 and (round(P[1] * 1000, 1), round(P[2] * 1000, 1), round(P[3], 1)) == (67.8, 82.8, 54.9)
assert round(D[0]) == 140 and (round(D[1] * 1000, 1), round(D[2] * 1000, 1), round(D[3], 1)) == (77.6, 92.6, 38.7)
TS, AS = half_sine(100.0, 0.010, 2000)
S = hic(TS, AS)
assert round(S[0]) == 415 and (round(S[1] * 1000, 2), round(S[2] * 1000, 2), round(S[3], 1)) == (1.65, 8.35, 82.5)

ALT = ("Two graphs of the acceleration in units of g. Left: the heads of the two dummies against the time in "
       "milliseconds, 0 to 150. Both curves are noisy, stay near zero until about 25 ms and rise with wiggles. "
       "The passenger curve, labelled passenger, HIC 335, peaks near 59 at about 77 ms, and the region under it "
       "from about 68 to 83 ms is shaded. The driver curve, labelled driver, HIC 140, peaks near 46 at about "
       "84 ms, and the region under it from about 78 to 93 ms is shaded grey. After 110 ms both curves stay "
       "between about 3 and 15. Right: a half sine hump of peak 100 over 10 ms, with the region under it from "
       "1.65 to 8.35 ms shaded, a dashed line at 82.5 across the shaded part, and the label HIC 415.")


def under(c, t, a, t1, t2, color, k):
    j = (t >= t1 - 1e-9) & (t <= t2 + 1e-9)
    c.region([(t[j][0] * 1000, 0)] + [(x * 1000, y) for x, y in zip(t[j], a[j])] + [(t[j][-1] * 1000, 0)],
             color=color, k=k)


@figure("b1-12-hic", size=(5.3, 2.4), panels=2, cols=2, ratios=(1.5, 1.0), share=False, aspect="auto", alt=ALT)
def hic_fig(a, b):
    ph.plot_frame(a, 0, 150, 0, 65, x="t", y=r"a/g", xunit="ms", xticks=[0, 30, 60, 90, 120, 150],
                  yticks=[0, 20, 40, 60], grid=False)
    t, head, _ = HEADS["passenger"]
    under(a, t, head, P[1], P[2], "accent", 0.7)
    t, head, _ = HEADS["driver"]
    under(a, t, head, D[1], D[2], "muted", 0.6)
    for who, col, w in (("passenger", "accent", 1.1), ("driver", "ink", 0.9)):
        t, head, _ = HEADS[who]
        j = t <= 0.150
        a.curve(np.stack([t[j] * 1000, head[j]], axis=1), color=col, width=w)
    a.text((84, 57), "passenger, HIC 335", pos="right", color="accent", halo=True)
    a.text((100, 38), "driver, HIC 140", pos="right", halo=True)
    a.caption = "the heads of the dummies"
    ph.plot_frame(b, 0, 10, 0, 115, x="t", y=r"a/g", xunit="ms", xticks=[0, 2, 4, 6, 8, 10],
                  yticks=[0, 50, 100], grid=False)
    under(b, TS, AS, S[1], S[2], "accent", 0.7)
    b.curve(np.stack([TS * 1000, AS], axis=1), color="accent", width=1.1)
    b.segment((S[1] * 1000, S[3]), (S[2] * 1000, S[3]), color="ink", width=0.7, dash="dashed")
    b.text((5, 40), "HIC 415", pos="center", halo=True)
    b.caption = "a half sine"
