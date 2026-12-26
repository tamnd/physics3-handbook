"""S15, Chapter 6, fig:imp-exr-push (exr:imp-push). The push of the hands of a student on a trolley of 12 kg against
time: the force rises in a straight line from zero to 60 N in 0.40 s, stays at 60 N until 1.0 s, and drops to zero
when the student lets go (PU_* of _s15_06c.py). The area under the graph is shaded, and a dashed line at 0.40 s
splits it into a triangle and a rectangle. A dashed line from the F axis marks 60 N. No numbers of the answer.
"""

from _s15_06c import PU_F, PU_T1, PU_T2

from phb.figlib import figure, style
from phb.figlib import physics as ph

T1, T = PU_T1, PU_T1 + PU_T2
assert (PU_F, T1, round(T, 9)) == (60.0, 0.40, 1.0)

ALT = ("A graph of force F in newtons, from 0 to 80, against time t in seconds, from 0 to 1.2. The force rises in a "
       "straight line from 0 at 0 s to 60 N at 0.4 s, stays at 60 N until 1.0 s, and then drops straight down to 0. "
       "The area under the graph is shaded. A dashed vertical line at 0.4 s splits it into a triangle on the left "
       "and a rectangle on the right, and a dashed line from the F axis marks 60 N.")


@figure("s15-06-exr-push", size=(3.3, 1.75), alt=ALT)
def push(c):
    f = ph.Frame(c, (0, 1.2), (0, 80), box=(0, 0, 2.7, 1.35))
    f.axes("t", "F", xunit="s", yunit="N", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], yticks=[0, 20, 40, 60, 80],
           grid=False)
    shape = [f(0, 0), f(T1, PU_F), f(T, PU_F), f(T, 0)]
    c.region(shape, color="accent", k=0.8)
    c.path(shape, color="accent", width=style.CURVE)
    c.path([f(0, PU_F), f(T1, PU_F)], color="muted", width=style.CTRL, dash="dashed")
    c.path([f(T1, 0), f(T1, PU_F)], color="muted", width=style.CTRL, dash="dashed")
