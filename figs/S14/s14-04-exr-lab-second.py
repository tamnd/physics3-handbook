"""S14, Chapter 4, fig:ffa-exr-lab-second (exr:ffa-lab-second). A second run of the acoustic lab (SIMULATED readings,
_s14_04b.py: true g = 9.81 m/s^2, normal scatter 0.003 s, default_rng(523), the delay of the sound already added).
2h against t^2 with horizontal error bars 2 t (0.004 s). No line: the reader draws it.
"""

from _s14_04b import LAB_Y, RUN2_T, RUN2_X

from phb.figlib import figure
from phb.figlib import physics as ph

EX = [2 * t * 0.004 for t in RUN2_T]
assert RUN2_T == [0.251, 0.303, 0.359, 0.401, 0.552], RUN2_T

ALT = ("A graph of 2h in metres, from 0 to 3.2, against t squared in seconds squared, from 0 to 0.34, with a fine "
       "grid. Five points with short horizontal error bars at t squared = 0.063, 0.092, 0.129, 0.161 and 0.305 and "
       "2h = 0.630, 0.904, 1.256, 1.572 and 2.994. No line is drawn.")


@figure("s14-04-exr-lab-second", size=(4.6, 2.4), aspect="auto", alt=ALT)
def lab_second(c):
    f = ph.Frame(c, (0, 0.34), (0, 3.2))
    f.axes("t^2", "2h", "s^2", "m", xticks=[0.02 * k for k in range(18)], yticks=[0.25 * k for k in range(13)],
           xticklabels=[f"{0.02 * k:.1f}" if k % 5 == 0 else "" for k in range(18)],
           yticklabels=[str(k // 4) if k % 4 == 0 else "" for k in range(13)], over=(0.012, 0.1))
    f.errorbars(RUN2_X, LAB_Y, xerr=EX, r=1.8)
