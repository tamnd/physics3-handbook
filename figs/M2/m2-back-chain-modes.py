"""M2, back matter, fig:m2-back-chain-modes. The answer to Question 12 of the test "Are you ready?": the eigenvectors
(1, sqrt 2, 1), (1, 0, -1) and (1, -sqrt 2, 1) of the matrix with 2 on the diagonal and -1 next to it, drawn as the
sideways displacements of three beads at x = 1, 2, 3 on a string fixed at x = 0 and 4. Each lies on the dashed curve
sin(n pi x/4), n = 1, 2, 3, scaled so that the first bead is at 1: these are the sine modes of Chapter 5. The
eigenvalues 2 - sqrt 2, 2 and 2 + sqrt 2 go under the panels.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

M = np.array([[2, -1, 0], [-1, 2, -1], [0, -1, 2]], float)
R2 = math.sqrt(2)
MODES = [((1, R2, 1), 2 - R2, "2 - \\sqrt{2}"), ((1, 0, -1), 2.0, "2"), ((1, -R2, 1), 2 + R2, "2 + \\sqrt{2}")]
for n, (v, lam, _) in enumerate(MODES, start=1):
    v = np.array(v)
    assert np.allclose(M @ v, lam * v)
    s = np.array([math.sin(n * math.pi * j / 4) for j in (1, 2, 3)])
    assert np.allclose(s / s[0], v)
SC = 0.55

ALT = ("Three drawings of a string fixed at both ends with three beads. In the first, all three beads are pushed up, "
       "the middle one most, on one arch of a dashed sine curve. In the second, the first bead is up, the middle one "
       "is on the axis and the third is down, on a full wave. In the third, the outer beads are up and the middle one "
       "is down, on one and a half waves.")


@figure("m2-back-chain-modes", size=(FULL, 1.25), panels=3, share=True, alt=ALT)
def chain_modes(a, b, c):
    xs = np.linspace(0, 4, 201)
    for n, (cv, (v, _, cap)) in enumerate(zip((a, b, c), MODES), start=1):
        amp = SC / math.sin(n * math.pi / 4)
        cv.path([(-0.2, 0), (4.2, 0)], color="light", width=style.CONSTR)
        cv.path(list(zip(xs, amp * np.sin(n * math.pi * xs / 4))), color="muted", width=style.CONSTR, dash="dashed")
        pts = [(0, 0)] + [(j, SC * v[j - 1]) for j in (1, 2, 3)] + [(4, 0)]
        cv.path(pts, color="ink", width=style.VECTOR)
        for p in pts[1:-1]:
            cv.circle(p, 0.13, color="ink", fill="accent")
        for x in (0, 4):
            cv.point((x, 0), r=2.2)
        cv.caption = f"$\\lambda = {cap}$"
        cv.view(-0.3, 4.3, -0.95, 0.95)
