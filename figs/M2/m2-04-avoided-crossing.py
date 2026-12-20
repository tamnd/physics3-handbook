"""M2, Chapter 4, fig:cpl-avoided-crossing. The normal frequencies omega_+ and omega_- of eq:cpl-avoided, in units of
Omega_a, against the tuning Omega_b/Omega_a from 0.6 to 1.4, for Omega_c^2 = 0.02 Omega_a^2. The dashed lines are
the frequencies with no coupling, omega = Omega_a and omega = Omega_b, which cross at 1. The small drawings are the
shapes (a1, a2) of each mode at the tunings 0.7, 1.0 and 1.3: two stems for oscillator a (left) and oscillator b
(right), from a2/a1 = (Omega_a^2 - omega^2)/Omega_c^2, scaled so that the longer stem has one length."""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("A graph of the two normal frequencies against the tuning of oscillator b, from 0.6 to 1.4 times the "
       "frequency of oscillator a. A dashed horizontal line at 1 and a dashed diagonal line cross at 1, 1. The upper "
       "curve, omega plus, follows the horizontal line on the left and the diagonal on the right; the lower curve, "
       "omega minus, follows the diagonal on the left and the horizontal line on the right. At the crossing the two "
       "curves stay apart by a small gap. Small pairs of stems beside the curves show the shape of each mode: far "
       "from the crossing one stem is long and the other short, and at the crossing the two stems are equal, in "
       "the same direction on the lower curve and opposite on the upper curve.")

C2 = 0.02


def w(r, sign):
    a2, b2 = 1.0, r * r
    return math.sqrt((a2 + b2) / 2 + sign * math.sqrt(((a2 - b2) / 2) ** 2 + C2 * C2))


def stems(c, p, r, sign):
    om2 = w(r, sign) ** 2
    a1, a2 = 1.0, (1.0 - om2) / C2
    s = max(abs(a1), abs(a2))
    a1, a2 = a1 / s, a2 / s
    h = 0.42
    for dx, a in ((-0.12, a1), (0.12, a2)):
        q = (p[0] + dx, p[1] + h * a)
        c.path([(p[0] + dx, p[1]), q], color="ink", width=0.9)
        c.point(q, r=1.5)
    c.path([(p[0] - 0.25, p[1]), (p[0] + 0.25, p[1])], color="muted", width=0.4)


@figure("m2-04-avoided-crossing", size=(FULL, 3.2), alt=ALT)
def avoided_crossing(c):
    c.view(0, 10.6, 0, 6.4)
    f = ph.Frame(c, (0.6, 1.4), (0.55, 1.45), box=(1.3, 0.5, 8.3, 6.0))
    f.axes(r"\Omega_\mathrm{b}/\Omega_\mathrm{a}", r"\omega/\Omega_\mathrm{a}", xticks=[0.6, 0.8, 1, 1.2, 1.4],
           yticks=[0.6, 0.8, 1, 1.2, 1.4], grid=False,
           xticklabels=["0.6", "0.8", "1", "1.2", "1.4"], yticklabels=["0.6", "0.8", "1", "1.2", "1.4"])
    c.path([f(0.6, 1), f(1.4, 1)], color="muted", width=0.6, dash="dashed")
    c.path([f(0.6, 0.6), f(1.4, 1.4)], color="muted", width=0.6, dash="dashed")
    f.curve(lambda r: w(r, 1), 0.6, 1.4, color="ink", width=1.2)
    f.curve(lambda r: w(r, -1), 0.6, 1.4, color="ink", width=1.2)
    c.label(f(1.4, w(1.4, 1)), r"\omega_+", pos="right")
    c.label(f(1.4, w(1.4, -1)), r"\omega_-", pos="right")
    c.label(f(0.6, 1.0), r"\Omega_\mathrm{a}", pos="above right", color="mutedtext")
    c.label(f(0.8, 0.8), r"\Omega_\mathrm{b}", pos="above left", color="mutedtext")
    places = {(0.7, 1): (0.7, 1.12), (1.0, 1): (1.0, 1.12), (1.3, 1): (1.18, 1.36),
              (0.7, -1): (0.78, 0.66), (1.0, -1): (1.0, 0.88), (1.3, -1): (1.3, 0.88)}
    for (r, sign), at in places.items():
        stems(c, f(*at), r, sign)
    c.text(f(0.62, 1.4), "stems: left a, right b", pos="right")
