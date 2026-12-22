"""B1, Chapter 3, fig:bnc-damper-e, Section 2 (where the energy goes). The coefficient of restitution of the spring and
damper model, e = exp(-pi x / 2) with x = gamma / w_d (eq:bnc-damper-e), for x from 0 to 0.8. The marks are the balls
of Section 1, at x = -2 ln(e) / pi: a ping-pong ball with e = 0.941 (x = 0.039), a tennis ball with e = 0.75 (0.183),
a squash ball at 45 °C with e from 0.500 to 0.548 (x from 0.441 to 0.383), drawn as a shaded band of e and a thick
piece of the curve, and a squash ball at 23 °C at the lowest e of the rules, 0.346 (0.676). The asserts check the
ratios that the text prints, and its two comparisons."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph


def ratio(e):
    return -2 * math.log(e) / math.pi


def e_of(x):
    return math.exp(-math.pi * x / 2)


PP, TEN, SQ_LO, SQ_HI, SQ23 = 0.941, 0.75, 0.500, 0.548, 0.346
assert round(ratio(PP), 3) == 0.039 and round(ratio(TEN), 3) == 0.183 and round(ratio(SQ23), 3) == 0.676
assert round(ratio(SQ_LO), 3) == 0.441 and round(ratio(SQ_HI), 3) == 0.383
assert abs(e_of(ratio(SQ23)) - SQ23) < 1e-12
assert 3.5 < ratio(SQ23) / ratio(TEN) < 4                  # "nearly four times as much"
assert 1 - ratio(SQ_LO) / ratio(SQ23) > 1 / 3               # "cut the ratio by a third or more"

ALT = ("A graph of e, from 0 to 1, against gamma over omega d, from 0 to 0.8. A curve falls from 1 at 0 to about 0.28 "
       "at 0.8. Dots on the curve mark ping-pong near 0.04, tennis near 0.18 and squash at 23 degrees Celsius near "
       "0.68. A grey band runs across from e = 0.50 to 0.55. The piece of the curve inside the band, from about 0.38 "
       "to 0.44, is drawn thicker and is labelled squash at 45 degrees Celsius.")


@figure("b1-03-damper-e", size=(4.1, 2.4), aspect="auto", alt=ALT)
def damper_e(c):
    ph.plot_frame(c, 0, 0.8, 0, 1, x=r"\gamma/\omega_\mathrm{d}", y="e", xticks=[0, 0.2, 0.4, 0.6, 0.8],
                  yticks=[0, 0.25, 0.5, 0.75, 1])
    c.region([(0, SQ_LO), (0.8, SQ_LO), (0.8, SQ_HI), (0, SQ_HI)], color="muted")
    xs = [0.8 * k / 200 for k in range(201)]
    c.curve([(x, e_of(x)) for x in xs], color="accent")
    lo, hi = ratio(SQ_HI), ratio(SQ_LO)
    c.curve([(lo + (hi - lo) * k / 20, e_of(lo + (hi - lo) * k / 20)) for k in range(21)], color="accent", width=3.2)
    c.label((hi, SQ_LO), r"\text{squash, }45\ ^\circ\mathrm{C}", pos="below left")
    for e, name, pos in ((PP, "ping-pong", "right"), (TEN, "tennis", "above right"),
                         (SQ23, r"\text{squash, }23\ ^\circ\mathrm{C}", "above right")):
        c.point((ratio(e), e), color="ink", r=2.2)
        c.label((ratio(e), e), name if name.startswith("\\") else rf"\text{{{name}}}", pos=pos)
