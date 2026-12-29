"""E4, Chapter 1, fig:bnd-exr-spark. The charge on two parallel wires, spread unevenly (exr:bnd-twin-spark).

A wire of radius a with its axis at h from the middle carries +lambda; outside the wire the field is that of +lambda
at c = sqrt(h^2 - a^2) and -lambda at -c (eq:bnd-apollonius). The outer line sits at d = h + c from the axis of the
wire, so the surface charge is sigma/sigma_mean = (d^2 - a^2)/(a^2 + d^2 - 2 a d cos phi), with phi measured round
the wire from the point that faces the other wire, and sigma_mean = lambda/(2 pi a). The surface field is
sigma/eps0, so the same ratio holds for the field. Asserted: the mean of the ratio over phi is 1, and the ratio of
the largest to the smallest value is ((d + a)/(d - a))^2, which is 9 for h/a = 1.25 and 1.0408 for h/a = 50.
(a) Two wires with h/a = 1.25, the charge drawn as a band of width 0.07 sigma/sigma_mean in units of a (accent on the
right wire, ink on the left). (b) The ratio against phi for h/a = 50 (dashed), 2 (ink) and 1.25 (accent).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph


def spread(hoa, phi):
    c = math.sqrt(hoa * hoa - 1)
    d = hoa + c
    return (d * d - 1) / (1 + d * d - 2 * d * math.cos(phi))


for hoa, want in ((1.25, 9.0), (50.0, 1.0408163)):
    ps = np.linspace(0, 2 * math.pi, 4001)[:-1]
    assert abs(np.mean([spread(hoa, p) for p in ps]) - 1) < 1e-9
    assert abs(spread(hoa, 0) / spread(hoa, math.pi) - want) < 1e-6

HA = 1.25
BOX = (-2.75, 2.75, -1.55, 1.55)

ALT = ("(a) Two round wires side by side, close together, the right one marked plus lambda and the left one minus "
       "lambda. Round each wire a band shows the charge: it is thick on the sides that face each other, about "
       "three times its mean width, and thin on the far sides, a third of it. (b) The charge against the angle "
       "round the wire from 0, the side that faces the other wire, to 180 degrees. For wires far apart the curve "
       "stays near 1; for closer wires it starts higher and ends lower; for the closest pair it falls from 3 to a "
       "third.")


@figure("e4-01-exr-spark", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def spark(a, b):
    a.view(*BOX)
    ts = np.linspace(0, 2 * math.pi, 361)
    for s, col in ((1, "accent"), (-1, "ink")):
        cx = s * HA
        rim = [(cx + math.cos(t), math.sin(t)) for t in ts]
        # phi = 0 faces the other wire: the polar angle pi for the right wire, 0 for the left one
        off = math.pi if s == 1 else 0.0
        out = [(cx + (1 + 0.07 * spread(HA, t - off)) * math.cos(t), (1 + 0.07 * spread(HA, t - off)) * math.sin(t))
               for t in ts]
        a.region(out + rim[::-1], color=col, k=0.55)
        a.circle((cx, 0), 1.0, color="ink", width=style.CURVE, fill=tint("muted", 0.85))
    a.label((HA, 0), "+\\lambda", pos="center", color="accent")
    a.label((-HA, 0), "-\\lambda", pos="center", color="ink")
    a.caption = "the charge on two close wires"

    f = ph.Frame(b, (0, 180), (0, 3.2), box=(0, 0, 2.4, 1.7))
    f.axes("\\varphi", "\\sigma/\\sigma_\\mathrm{m}", "°", "", xticks=[0, 45, 90, 135, 180], yticks=[0, 1, 2, 3],
           grid=False)
    f.curve(lambda p: spread(50.0, math.radians(p)), color="ink", dash="dashed")
    f.curve(lambda p: spread(2.0, math.radians(p)), color="ink", width=style.CURVE)
    f.curve(lambda p: spread(HA, math.radians(p)), color="accent")
    b.label(f(180, spread(50.0, math.pi)), "50", pos="above left", size="footnotesize")
    b.label(f(20, spread(2.0, math.radians(20))), "2", pos="above right", size="footnotesize")
    b.label(f(12, spread(HA, math.radians(12))), "1.25", pos="right", size="footnotesize", color="accent")
    b.caption = "against the angle"
