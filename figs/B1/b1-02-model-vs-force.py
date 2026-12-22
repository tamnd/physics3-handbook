"""B1, Chapter 2, fig:jmp-model-vs-force. The force of a linear spring leg with gravity against the half sine of the
same contact time and the same impulse, a model and not a measurement: a person of 70 kg hops on a leg of stiffness
k = 20 kN/m and lands at 1.5 m/s (example ex:jmp-contact-time). In contact the compression is s = mg/k + A sin(wt - p0),
w = sqrt(k/m), with sin p0 = mg/(kA), so the force F = k s rises from zero, peaks at F_max = mg + kA and falls to zero
after t_c = (pi + 2 p0)/w. The half sine has the same t_c and the same impulse J = 2 m v + m g t_c, so its peak is
pi J/(2 t_c). The dotted line marks the half period pi/w of the spring. The asserts check the numbers of the text."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G, M, K, V = 9.81, 70.0, 20000.0, 1.5
W = math.sqrt(K / M)
SE = M * G / K
AMP = math.hypot(SE, V / W)
P0 = math.asin(SE / AMP)
TC = (math.pi + 2 * P0) / W
FMAX = K * (SE + AMP) / (M * G)
J = 2 * M * V + M * G * TC
PEAK = math.pi * J / (2 * TC) / (M * G)
assert abs(math.pi / W - 0.186) < 0.0005 and abs(TC - 0.2295) < 0.0005
assert abs(FMAX - 3.77) < 0.005 and abs(PEAK - 3.66) < 0.005 and abs(TC * W / math.pi - 1.235) < 0.001
assert abs(P0 - math.asin(1 / (FMAX - 1))) < 1e-12            # the two forms of the exact contact time agree

TS = [TC * k / 100 for k in range(101)]
SPRING = [(1000 * t, K * (SE + AMP * math.sin(W * t - P0)) / (M * G)) for t in TS]
SINE = [(1000 * t, PEAK * math.sin(math.pi * t / TC)) for t in TS]

ALT = ("A graph of the ground force divided by the weight, from 0 to 4, against the time in milliseconds, from 0 to "
       "250. A solid hump, the spring with gravity, starts at zero, peaks near 3.8 at the middle and ends at zero "
       "near 230 milliseconds. A dashed hump, the half sine, starts and ends at the same times and peaks a little "
       "lower, near 3.7. A dotted vertical line marks 186 milliseconds, the half period of the spring. A dashed "
       "level line marks 1, the weight.")


@figure("b1-02-model-vs-force", size=(4.4, 2.4), aspect="auto", alt=ALT)
def model_vs_force(c):
    ph.plot_frame(c, 0, 250, 0, 4, x="t", xunit="ms", y="F_\\mathrm{N}/W", xticks=[0, 50, 100, 150, 200, 250],
                  yticks=[0, 1, 2, 3, 4])
    c.segment((0, 1), (250, 1), color="muted", dash="dashed")
    c.segment((1000 * math.pi / W, 0), (1000 * math.pi / W, 4), color="muted", dash="dotted")
    c.label((1000 * math.pi / W, 3.6), r"\pi\sqrt{m/k}", pos="right")
    c.curve(SPRING, color="series1")
    c.curve(SINE, color="series2", dash="dashed")
    c.text(SPRING[30], "spring", pos="left", color="series1")
    c.text(SINE[62], "half sine", pos="above right", color="series2")
