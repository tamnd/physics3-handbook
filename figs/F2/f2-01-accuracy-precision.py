"""F2, Chapter 1, fig:msr-accuracy-precision. Four sets of ten readings as shots at a target.

The shots are drawn from a fixed seed. A tight group has a spread (the root mean square distance from its own centre)
of about 0.07 of the radius of the target, a wide group about 0.3; the group is then shifted so that its mean is
exactly where the case wants it: at the centre for (a) and (c), at (0.4, 0.25) for (b) and (d). The program asserts
the means and that the wide groups are at least three times as spread as the tight ones.
"""

import numpy as np

from phb.figlib import FULL, figure, style

R = 1.0                                 # the radius of the target
CASES = {"a": (0.07, (0.0, 0.0), "precise, true"), "b": (0.07, (0.4, 0.25), "precise, not true"),
         "c": (0.3, (0.0, 0.0), "true, not precise"), "d": (0.3, (0.4, 0.25), "neither")}


def shots(key):
    s, centre, _ = CASES[key]
    rng = np.random.default_rng({"a": 11, "b": 12, "c": 13, "d": 14}[key])
    p = rng.normal(0.0, 1.0, (10, 2))
    p -= p.mean(axis=0)
    p *= s / np.sqrt((p ** 2).sum(axis=1).mean())
    return p + np.array(centre)


SHOTS = {k: shots(k) for k in CASES}
for k, (s, centre, _) in CASES.items():
    assert np.allclose(SHOTS[k].mean(axis=0), centre)
    assert np.all(np.hypot(*SHOTS[k].T) < 0.95 * R)
SPREAD = {k: float(np.sqrt(((p - p.mean(axis=0)) ** 2).sum(axis=1).mean())) for k, p in SHOTS.items()}
assert min(SPREAD["c"], SPREAD["d"]) >= 3 * max(SPREAD["a"], SPREAD["b"])

ALT = ("Four targets, each of three rings with a cross at the centre, and ten dots on each. (a) The ten dots form a "
       "tight group at the centre. (b) They form a tight group up and to the right of the centre. (c) They are spread "
       "widely over the target, around the centre. (d) They are spread widely around a point up and to the right of "
       "the centre.")


@figure("f2-01-accuracy-precision", size=(FULL, 1.6), panels=4, alt=ALT)
def accuracy_precision(a, b, c, d):
    for cv, key in zip((a, b, c, d), "abcd", strict=True):
        for r in (R / 3, 2 * R / 3, R):
            cv.circle((0, 0), r, color="muted", width=style.CONSTR)
        cv.segment((-0.12, 0), (0.12, 0), color="muted", width=style.AXIS)
        cv.segment((0, -0.12), (0, 0.12), color="muted", width=style.AXIS)
        for x, y in SHOTS[key]:
            cv.point((x, y), color="ink", r=1.8)
        cv.caption = CASES[key][2]
