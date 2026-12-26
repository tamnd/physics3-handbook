"""B1, Chapter 12, fig:saf-exr-pulse, the exercises (exr:saf-triangle). A model crash pulse: the deceleration of the
cabin rises at a steady rate from zero at contact to 40 g at 50 ms and falls at a steady rate to zero at 80 ms."""

from phb.figlib import figure
from phb.figlib import physics as ph

PULSE = [(0, 0), (50, 40), (80, 0)]
assert PULSE[1] == (50, 40) and PULSE[2][0] == 80

ALT = ("A graph of the deceleration in units of g, 0 to 45, against the time in milliseconds, 0 to 100. The "
       "deceleration rises in a straight line from zero at 0 ms to 40 at 50 ms, then falls in a straight line to "
       "zero at 80 ms. Dashed lines mark 40 on the deceleration axis and 50 ms on the time axis.")


@figure("b1-12-exr-pulse", size=(4.25, 2.1), aspect="auto", alt=ALT)
def exr_pulse(c):
    ph.plot_frame(c, 0, 100, 0, 46, x="t", y=r"a/g", xunit="ms", xticks=[0, 20, 40, 50, 60, 80, 100],
                  yticks=[0, 10, 20, 30, 40], grid=False)
    c.path([(0, 40), (50, 40), (50, 0)], color="muted", width=0.5, dash="dashed")
    c.path(PULSE, color="accent", width=1.2)
