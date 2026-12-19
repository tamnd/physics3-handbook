"""M1, Chapter 8, fig:rolling-a-vs-shape. The acceleration a/(g sin theta) = 1/(1 + beta) of a body that rolls down a
slope without slipping, against beta = I_cm/MR^2 (eq:rolling-acceleration), with the four racers of the opening on the
curve and a block that slides without friction at beta = 0."""

from _m1_08 import BETA, RACERS, Frame

from phb.figlib import WIDE, figure

ALT = ("A graph of the acceleration as a fraction of g sin theta against the ratio I cm over M R squared, from 0 to "
       "1.1. The curve falls from 1 at zero to one half at 1. An open dot at the top left, at 1, is a block that "
       "slides without friction. Four dots lie on the curve: the full can at 0.10 and 0.91, the solid ball at 0.4 "
       "and 0.71, the empty can at 0.87 and 0.53, and the ring at 1 and 0.5.")

A = {k: 1 / (1 + BETA[k]) for k in RACERS}
assert abs(A["solid ball"] - 5 / 7) < 1e-12 and abs(A["ring"] - 0.5) < 1e-12 and abs(A["full can"] - 0.912) < 1e-3

POS = {"full can": "above right", "solid ball": "above right", "empty can": "below left", "ring": "above"}


@figure("m1-08-rolling-a-vs-shape", size=(WIDE, 2.2), alt=ALT)
def a_vs_shape(c):
    f = Frame(c, (0, 1.1), (0, 1.1), (0, 0, 5.6, 2.9))
    f.axes(xlabel=r"I_\mathrm{cm}/MR^2", ylabel=r"a/(g\sin\theta)", xticks=(0.2, 0.4, 0.6, 0.8, 1.0),
           yticks=(0.5, 1.0))
    c.curve(f.fn(lambda b: 1 / (1 + b), 0, 1.1), color="accent")
    c.point(f(0, 1), hollow=True)
    c.text(f(0, 1), "block", pos="above right")
    for k in RACERS:
        c.point(f(BETA[k], A[k]), color="ink")
        c.text(f(BETA[k], A[k]), k, pos=POS[k])
