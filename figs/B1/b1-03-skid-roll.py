"""B1, Chapter 3, fig:bnc-skid-roll, Section 3 (spin and angle). The skid of ex:bnc-skid: a snooker ball starts at
v0 = 2.0 m/s with no spin, and the friction mu m g (mu = 0.2) acts at the contact. The centre slows at mu g and the rim
speed R omega grows at (5/2) mu g (the torque mu m g R over I = (2/5) m R^2), until they meet at t = 2 v0/(7 mu g) =
0.291 s at (5/7) v0 = 1.43 m/s. From then on the ball rolls at that speed (rolling resistance neglected)."""

from phb.figlib import figure
from phb.figlib import physics as ph

G, MU, V0 = 9.81, 0.2, 2.0
A = MU * G
TS = 2 * V0 / (7 * A)
VR = V0 - A * TS
assert abs(A * 2.5 * TS - VR) < 1e-12
assert abs(TS - 0.291) < 5e-4 and abs(VR - 1.43) < 5e-3 and abs(VR - 5 / 7 * V0) < 1e-12
assert abs(TS - 0.2912) < 5e-5 and abs(V0 * TS - 0.5 * A * TS ** 2 - 0.499) < 5e-4

ALT = ("A graph of speed in metres per second, from 0 to 2.5, against the time t in seconds, from 0 to 0.5. A line "
       "labelled v falls from 2.0 at time zero, and a line labelled R omega rises from zero. They meet at a dot at "
       "0.291 seconds and 1.43 metres per second, and from there one level line goes on to 0.5 seconds. A dashed "
       "vertical line from the dot to the time axis marks the end of the skid.")


@figure("b1-03-skid-roll", size=(3.6, 2.2), aspect="auto", alt=ALT)
def skid_roll(c):
    ph.plot_frame(c, 0, 0.5, 0, 2.5, x="t", xunit="s", y=r"\text{speed}", yunit="m/s",
                  xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5])
    c.curve([(0, V0), (TS, VR)], color="series1")
    c.curve([(0, 0), (TS, VR)], color="series2")
    c.curve([(TS, VR), (0.5, VR)], color="ink")
    c.segment((TS, 0), (TS, VR), color="muted", dash="dashed", width=0.6)
    c.point((TS, VR), r"(0.291\ \mathrm{s},\ 1.43\ \mathrm{m/s})", pos="above right")
    c.label((0.06, V0 - A * 0.06), "v", pos="above right", color="series1")
    c.label((0.12, 2.5 * A * 0.12), r"R\omega", pos="below right", color="series2")
