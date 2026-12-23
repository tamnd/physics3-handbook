"""F2, Chapter 11, fig:mcp-settle. The adaptive procedure of JCGM 101, 7.9.4, for the simulated tower (sec:mcp-method).

The heights of tower_y(80) taken in consecutive batches of 10^4 (adaptive()). (a) The running estimate, the mean of
the batch means so far, against the number of batches n_b, with a band of +-delta about the final value. (b) Twice
the standard deviation s_b of eq:mcp-adaptive for the four results (the estimate, the standard uncertainty and the two
ends of the symmetric interval) against n_b on a logarithmic scale, with a dashed line at delta. The asserts check
the batches named in the text and the caption.
"""

import math

from _f2_11 import adaptive, logticks, tower_y

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

AD = adaptive(tower_y(80))
NB, DELTA = AD["h"], AD["delta"]
MEANS = [float(v) for v in AD["stats"][:, 0]]
RUN = [sum(MEANS[:k]) / k for k in range(1, NB + 1)]
FINAL = RUN[-1]
H = [t[0] for t in AD["hist"]]
TWO_S = [t[2] for t in AD["hist"]]          # per n_b from 2: [estimate, u, lower end, upper end]
assert NB == 56 and AD["M"] == 560000 and DELTA == 0.05 and H == list(range(2, 57))
assert all(abs(t[1] - r) < 1e-9 for t, r in zip(AD["hist"], RUN[1:]))
assert f"{FINAL:.2f}" == "57.30" and [k + 1 for k, r in enumerate(RUN) if abs(r - FINAL) > DELTA] == [1]


def settled(j):
    """The first n_b from which the 2 s_b of result j stays at or below delta."""
    k = max(i for i, v in enumerate(TWO_S) if v[j] > DELTA) + 1
    return H[k]


assert (settled(1), settled(0), settled(2), settled(3)) == (5, 13, 24, 56)
assert TWO_S[H.index(55)][3] > DELTA >= TWO_S[-1][3]
assert all(v[3] == max(v) for h, v in zip(H, TWO_S) if h >= 3) and TWO_S[0][3] < TWO_S[0][0]
LO2, HI2 = 0.006, 0.3
assert all(LO2 < x < HI2 for v in TWO_S for x in v)
NAMES = (r"\tilde{y}", r"u(\tilde{y})", r"\text{lower end}", r"\text{upper end}")
DASH = ("solid", "dashed", "dotted", "solid")
COLOR = ("ink", "ink", "ink", "accent")

ALT = ("Two panels. (a) A plot of the running estimate y tilde in m, from 57.15 to 57.45, against the number of "
       "batches n_b from 0 to 60: 56 dots joined by a line, with a shaded band from 57.25 to 57.35 about a line at "
       "57.30. The first dot lies at 57.24, below the band; the others wander inside it and settle toward 57.30. (b) A"
       " plot of 2 s_b on a logarithmic scale marked from 0.01 to 0.3 against n_b from 0 to 60, with a dashed "
       "horizontal line at 0.05. Four falling curves, labelled at their right ends: y tilde, u(y tilde), lower end, "
       "and upper end. The upper end curve lies highest from n_b = 3 on and meets the dashed line at the right end, at"
       " n_b = 56.")


@figure("f2-11-settle", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1), alt=ALT)
def settle(a, b):
    f = ph.Frame(a, (0, 60), (57.15, 57.45), box=(0, 0, 1.9, 1.7))
    f.axes("n_\\mathrm{b}", r"\tilde{y}", "", "m", xticks=(0, 20, 40, 60), yticks=(57.2, 57.3, 57.4), grid=False,
           over=0.1)
    a.polygon([f(0, FINAL - DELTA), f(60, FINAL - DELTA), f(60, FINAL + DELTA), f(0, FINAL + DELTA)],
              color="muted", width=style.CONSTR, fill=tint("muted", 0.7))
    a.segment(f(0, FINAL), f(60, FINAL), color="muted", width=style.CONSTR)
    f.curve((list(range(1, NB + 1)), RUN), color="accent", width=style.VECTOR)
    for k, r in enumerate(RUN, start=1):
        f.point(k, r, color="accent", r=1.2)

    g = ph.Frame(b, (0, 60), (math.log10(LO2), math.log10(HI2)), box=(0, 0, 1.9, 1.7))
    g.axes("n_\\mathrm{b}", r"2s_\mathrm{b}", "", "m", xticks=(0, 20, 40, 60), yticks=[], grid=False, over=0.1)
    logticks(b, g, (0.01, 0.03, 0.1, 0.3), "y")
    b.segment(g(0, math.log10(DELTA)), g(NB, math.log10(DELTA)), color="muted", width=style.CONSTR, dash="dashed")
    b.label(g(0, math.log10(DELTA)), r"\delta", pos="left", gap=3)
    for j in range(4):
        g.curve((H, [math.log10(v[j]) for v in TWO_S]), color=COLOR[j], width=style.VECTOR, dash=DASH[j])
        b.label(g(NB, math.log10(TWO_S[-1][j])), NAMES[j], pos="right", gap=3)
