"""F3, Chapter 13, fig:sod-resonance. Resonance curves: the amplitude and the lag against the drive frequency.

With r = omega/omega0, the amplitude of eq:sod-steady-state in units of F0/k is 1/sqrt((1 - r^2)^2 + (r/Q)^2) and the
lag is phi = atan2(r/Q, 1 - r^2). (a) The amplitude for r from 0 to 2.5 and Q = 1 (dotted), 3 (dashed) and 10
(solid), all accent, with dots at the peaks r = sqrt(1 - 1/(2 Q^2)) of height Q/sqrt(1 - 1/(4 Q^2)): (0.7071, 1.1547),
(0.9718, 3.0426) and (0.9975, 10.0125). (b) The lag from 0 to pi for the same three; all pass through pi/2 at r = 1.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

QS = [(1.0, "dotted"), (3.0, "dashed"), (10.0, "solid")]


def amp(q: float):
    return lambda r: 1 / math.sqrt((1 - r * r) ** 2 + (r / q) ** 2)


def lag(q: float):
    return lambda r: math.atan2(r / q, 1 - r * r)


def peak(q: float) -> tuple[float, float]:
    return math.sqrt(1 - 1 / (2 * q * q)), q / math.sqrt(1 - 1 / (4 * q * q))


assert [tuple(round(v, 4) for v in peak(q)) for q, _ in QS] == [(0.7071, 1.1547), (0.9718, 3.0426), (0.9975, 10.0125)]
for _q, _ in QS:
    _r, _x = peak(_q)
    assert abs(amp(_q)(_r) - _x) < 1e-12 and amp(_q)(_r) > max(amp(_q)(_r - 1e-3), amp(_q)(_r + 1e-3))
    assert abs(lag(_q)(1.0) - math.pi / 2) < 1e-12

ALT = ("(a) Three curves of the amplitude, in units of the static stretch, against the drive frequency over the "
       "natural frequency from 0 to 2.5. All start at 1. The dotted one, Q equal to 1, rises a little to 1.15 near "
       "0.71 and falls. The dashed one, Q equal to 3, peaks at about 3 near 0.97. The solid one, Q equal to 10, has a "
       "narrow peak of 10 near 1. All fall toward zero at high frequency. Dots mark the peaks. (b) Three curves of "
       "the lag from 0 to pi against the same frequency ratio. All rise from 0 to pi and cross pi over 2 at 1; the "
       "solid one rises in a narrow step, the dotted one slowly.")


@figure("f3-13-resonance", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def resonance(a, b):
    f = ph.Frame(a, (0, 2.5), (0, 11), box=(0, 0, 2.3, 1.5))
    f.axes("\\omega/\\omega_0", "kX/F_0", "", "", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[0, 1, 3, 5, 10],
           grid=False)
    for q, d in QS:
        f.curve(amp(q), 0, 2.5, color="accent", dash=d, n=1200)
        f.point(*peak(q), r=2.0)
    a.caption = "amplitude"

    g = ph.Frame(b, (0, 2.5), (0, math.pi), box=(0, 0, 2.3, 1.5))
    g.axes("\\omega/\\omega_0", "\\varphi", "", "", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[0, math.pi / 2, math.pi],
           yticklabels=["0", "\\pi/2", "\\pi"], grid=False)
    b.segment(g(0, math.pi / 2), g(2.5, math.pi / 2), color="muted", width=style.CONSTR, dash="dotted")
    for q, d in QS:
        g.curve(lag(q), 0, 2.5, color="accent", dash=d, n=600)
    b.caption = "lag"
