"""B1, Chapter 4, fig:bdy-lab-recovery, Section 6 (the step lab). A SIMULATED record of the heart rate after the
three minutes of stepping, read every 30 s for two minutes and then every minute, with error bars of 2 per minute
(a model value for a camera app). The dashed line is the resting rate of 68 per minute. The drop in the first
minute is 124 - 102 = 22 per minute."""

from phb.figlib import figure
from phb.figlib import physics as ph

T = [0, 30, 60, 90, 120, 180, 240, 300]
F = [124, 112, 102, 95, 90, 83, 79, 76]
REST = 68
assert F[0] - F[2] == 22 and F[-1] == 76

ALT = ("A graph of the heart rate per minute, from 60 to 130, against the time after the stepping in seconds, from "
       "0 to 300. Eight dots with short error bars fall fast and then more slowly: 124 at 0, 112 at 30, 102 at 60, "
       "95 at 90, 90 at 120, 83 at 180, 79 at 240 and 76 at 300 seconds. A dashed level line at 68 marks the rest. "
       "The record is simulated.")


@figure("b1-04-lab-recovery", size=(4.2, 2.5), aspect="auto", alt=ALT)
def lab_recovery(c):
    ph.plot_frame(c, 0, 320, 60, 130, x="t", xunit="s", y=r"f_\mathrm{H}", yunit="1/min",
                  xticks=[0, 60, 120, 180, 240, 300], yticks=[60, 80, 100, 120])
    c.segment((0, REST), (320, REST), color="muted", width=0.6, dash="dashed")
    c.text((250, REST), "rest, 68", pos="below")
    c.curve(list(zip(T, F)), color="accent", width=0.6, dash="dotted")
    ph.errorbars(c, T, F, yerr=2, color="accent")
    c.text((200, 120), "simulated", pos="center")
