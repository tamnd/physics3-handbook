"""S14, Chapter 7, fig:snd-exr-trolley. The velocity of the trolley of exr:snd-trolley (TROL_* of _s14_07c, made up):
from 0 to 1.2 m/s in 2.0 s, steady to 6.0 s, back to 0 at 8.0 s, then at rest to 9.0 s, a broken line in the accent
on a velocity-time graph.
"""

from _s14_07c import TROL_TS, TROL_VS

from phb.figlib import figure
from phb.figlib import physics as ph

assert TROL_TS == [0.0, 2.0, 6.0, 8.0, 9.0] and TROL_VS == [0.0, 1.2, 1.2, 0.0, 0.0]

ALT = ("A graph of the velocity v in metres per second, from 0 to 1.4, against the time t in seconds, from 0 to 9. "
       "The line rises straight from 0 at 0 s to 1.2 at 2 s, stays at 1.2 until 6 s, falls straight to 0 at 8 s, "
       "and stays at 0 until 9 s.")


@figure("s14-07-exr-trolley", size=(4.4, 1.9), aspect="auto", alt=ALT)
def trolley(c):
    f = ph.Frame(c, (0, 9), (0, 1.45))
    f.axes("t", "v", "s", "m/s", xticks=list(range(10)), yticks=[0, 0.4, 0.8, 1.2],
           yticklabels=["0", "0.4", "0.8", "1.2"], over=(0.12, 0.08))
    f.curve((TROL_TS, TROL_VS), color="accent")
