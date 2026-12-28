"""F5, Chapter 5, fig:qdr-pendulum. The integrand of the period of a pendulum with the amplitude 170 degrees.

(a) 1/sqrt(cos theta - cos theta_0) for theta from 0 to theta_0 = 170 degrees, in radians, cut where it passes 12, with
a dashed line at theta_0, where it grows without bound. (b) After the change of variable sin(theta/2) = k sin(phi),
k = sin(theta_0/2) = 0.996195: 1/sqrt(1 - k^2 sin^2 phi) for phi from 0 to pi/2, smooth, with its largest value
1/cos(theta_0/2) = 11.47 at pi/2. These are the integrands of Example_pendulumSingular and Example_pendulum of
examples/F5/quad.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T0 = math.radians(170)
K = math.sin(T0 / 2)
CUT = 12
assert f"{K:.6f}" == "0.996195" and f"{1 / math.cos(T0 / 2):.2f}" == "11.47"


def singular(t):
    return 1 / math.sqrt(math.cos(t) - math.cos(T0))


def smooth(p):
    return 1 / math.sqrt(1 - (K * math.sin(p)) ** 2)


# where the singular integrand reaches the cut: cos(theta) = cos(theta_0) + 1/CUT^2
T_CUT = math.acos(math.cos(T0) + 1 / CUT ** 2)

ALT = ("Two graphs. Left: the integrand, from 0 to 13, against theta from 0 to theta0, with a tick at pi/2. A black "
       "curve starts at about 0.7, rises slowly, then shoots up near theta0 and leaves the top at 12. A dashed "
       "vertical line stands at theta0. Right: the new integrand, from 0 to 13, against phi from 0 to pi/2. An "
       "accent curve starts at 1, stays low to beyond pi/4, then rises smoothly to about 11.5 at pi/2, where it is "
       "flat.")


@figure("f5-05-pendulum", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def pendulum(a, b):
    g = ph.Frame(a, (0, 3.2), (0, 13.5), box=(0, 0, 2.3, 1.7))
    g.axes("\\theta", "", "", "", xticks=[0, math.pi / 2, T0], xticklabels=["0", "\\pi/2", "\\theta_0"],
           yticks=[0, 4, 8, 12], grid=False)
    a.path([g(T0, 0), g(T0, 13.5)], color="ink", width=style.CTRL, dash="dashed")
    ts = [T_CUT * (1 - (1 - i / 400) ** 3) for i in range(401)]
    g.curve((ts, [singular(t) for t in ts]), color="ink")
    a.label(g(1.2, 6), "\\frac{1}{\\sqrt{\\cos\\theta - \\cos\\theta_0}}", pos="center")
    a.caption = "in the angle"
    h = ph.Frame(b, (0, 1.7), (0, 13.5), box=(0, 0, 2.3, 1.7))
    h.axes("\\varphi", "", "", "", xticks=[0, math.pi / 4, math.pi / 2], xticklabels=["0", "\\pi/4", "\\pi/2"],
           yticks=[0, 4, 8, 12], grid=False)
    h.curve(smooth, 0, math.pi / 2, color="accent", n=400)
    b.label(h(0.65, 7), "\\frac{1}{\\sqrt{1 - k^2\\sin^2\\varphi}}", pos="center")
    b.caption = "in the new variable"
