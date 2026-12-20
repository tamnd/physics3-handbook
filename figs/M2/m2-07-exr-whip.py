"""M2, Chapter 7, fig:trw-exr-whip, for exr:trw-whip.

A whip of length 2.0 m whose mass per length falls from 0.10 kg/m at the handle to 0.0010 kg/m at the tip, with ln mu
linear in the distance s from the handle: mu(s) = 0.10 (0.01)^(s/2.0). (a) The whip, drawn with a thickness
proportional to sqrt(mu) (a cord of one density), and a pulse that moves toward the tip. (b) mu against s on a log
axis: a straight line.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LW = 2.0


def mu(s):
    return 0.10 * 0.01 ** (np.asarray(s, float) / LW)


ALT = ("(a) A whip drawn from a handle on the left to a fine tip on the right, 2 metres long. It is thick at the "
       "handle and thins smoothly toward the tip. A small bump on the whip near the handle has an arrow toward the "
       "tip. (b) A graph of the mass per length, on a log scale from 0.001 to 0.1 kilograms per metre, against the "
       "distance from the handle, from 0 to 2 metres: a straight line that falls from 0.1 at the handle to 0.001 at "
       "the tip.")


@figure("m2-07-exr-whip", size=(FULL, 1.9), panels=2, ratios=(1.2, 1.0), share=False, alt=ALT)
def whip(a, b):
    a.view(-0.45, 2.15, -0.55, 0.6)
    s = np.linspace(0, LW, 300)
    bump = 0.18 * np.exp(-((s - 0.6) / 0.12) ** 2)
    half = 0.05 * np.sqrt(mu(s) / 0.10)
    a.polygon(list(zip(s, bump + half)) + list(zip(s[::-1], (bump - half)[::-1])), color="ink",
              width=style.CONSTR, fill="ink")
    a.rounded_rect(-0.4, -0.06, 0.0, 0.06, r=0.03, color="ink", width=style.CTRL, fill="muted")
    a.arrow((0.75, 0.2), (1.1, 0.2))
    a.text((-0.2, -0.06), "handle", pos="below", gap=2)
    a.text((LW, 0), "tip", pos="below", gap=3)
    a.segment((0, -0.33), (LW, -0.33), color="ink", width=style.CTRL, arrow="<->")
    a.label((LW / 2, -0.33), "2.0\\ \\mathrm{m}", pos="below", gap=2)
    a.caption = "the whip"

    f = ph.Frame(b, (0, 2), (-3, -1), box=(0, 0, 2.6, 1.7))
    f.axes("s", "\\mu", "m", "kg/m", xticks=[0, 0.5, 1, 1.5, 2], yticks=[-3, -2, -1],
           yticklabels=["0.001", "0.01", "0.1"])
    f.curve(lambda x: float(np.log10(mu(x))), 0, 2)
    b.caption = "the mass per length"
