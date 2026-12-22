"""E1, Chapter 6, fig:cur-drude. The Drude picture of an electron in a metal.

(a) With no field, an electron flies straight between collisions with the ions and leaves each collision in a
random direction: its path wanders and goes nowhere on average. (b) With a field E to the right, the force -eE
bends each free flight to the left, so the path drifts to the left. The drift is drawn far too large: in a real
wire it is about 1e-10 of the random speed (fig:cur-speeds). Both paths use the same random flights, so the only
change is the field. The flights are straight here, with the shift of the field added to each one.
"""

import numpy as np

from _e1_06 import random_walk

from phb.figlib import FULL, figure, style

STEPS, STEP = 26, 0.32
rng = np.random.default_rng(11)
FREE = random_walk(rng, (0, 0), STEPS, STEP)
rng = np.random.default_rng(11)
DRIFT = random_walk(rng, (0, 0), STEPS, STEP, drift=(-0.11, 0.0))
assert np.allclose(DRIFT[-1] - FREE[-1], (-0.11 * STEPS, 0.0))

ALT = ("Two panels with a dot for the start of a path. In the first, with no field, an electron moves in straight "
       "pieces that change direction at random collisions; the path wanders round the start. In the second, with a "
       "field E pointing right, the same random pieces each shift a little to the left, and the path moves steadily "
       "to the left. An arrow marks the drift velocity, to the left, against the field.")


def path(c, pts, x_shift):
    p = pts + (x_shift, 0)
    c.path(p, color="ink", width=style.VECTOR)
    for q in p[1:-1]:
        c.point(q, r=1.1, color="muted")
    c.point(p[0], r=2.4, color="accent")
    c.point(p[-1], r=2.0, color="ink", hollow=True)


@figure("e1-06-drude", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def drude(a, b):
    path(a, FREE, 0.0)
    a.label(FREE[0], r"\text{start}", pos="below", size="footnotesize")
    a.caption = r"no field"
    path(b, DRIFT, 2.4)
    lo = DRIFT[:, 1].min() - 0.35
    b.arrow((0.4, lo), (1.6, lo), color="ink", width=style.VECTOR, label=r"\mathbf{E}", pos="below", at=0.5)
    b.arrow((DRIFT[0][0] + 2.4, lo - 0.45), (DRIFT[-1][0] + 2.4, lo - 0.45), color="accent", width=style.VECTOR,
            label=r"\text{drift}", pos="below", at=0.5)
    b.caption = r"a field to the right"
