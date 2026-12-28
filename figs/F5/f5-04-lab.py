"""F5, Chapter 4, fig:drv-lab. The simulated record of a phone pushed across a table, and its jerk at three steps.

The readings are simulated, from data/F5/phone-push (fetch.py, seed 2026), one every 0.01 s. The offset, the mean of
the readings at rest (before 0.95 s and from 1.70 s), is subtracted, as in Example_phonePush of examples/F5/diff.
(a) The acceleration from 0.8 s to 2 s, with the push, the slide and the stop marked. (b) The central differences
(a[j+k] - a[j-k])/(2h), h = k 0.01 s, for k = 1 (hollow dots), 4 (ink curve) and 16 (accent curve).
"""

import csv
import pathlib

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DT = 0.01
_ROOT = pathlib.Path(__file__).resolve().parents[2]
with open(_ROOT / "data/F5/phone-push/extract/push.csv", newline="") as _fh:
    RAW = [float(r["a_mps2"]) for r in csv.DictReader(_fh)]
_REST = [v for i, v in enumerate(RAW) if i < 95 or i >= 170]
OFFSET = sum(_REST) / len(_REST)
A = [v - OFFSET for v in RAW]
assert f"{OFFSET:.4f}" == "0.0163" and len(A) == 400


def jerk(j, k):
    return (A[j + k] - A[j - k]) / (2 * k * DT)


ALT = ("Two graphs against time in seconds, from 0.8 to 2. Left: acceleration in metres per second squared, from -5 "
       "to 20. The dots lie near 0 until about 1.02 s, rise to about 17.5 near 1.08 s, fall below 0, and stay near "
       "-2.5 until 1.62 s, then return to 0. The labels push, slide and stop mark the three parts. Right: jerk in "
       "metres per second cubed, from -400 to 400. Hollow dots lie near 0, swing up to about 400 and down to "
       "about -400 during the push, and show a narrow spike of about 125 at the stop. A black curve follows the "
       "same pattern, lower and wider, with a spike of about 30 at the stop. An accent curve is lower and wider "
       "still, with small bumps.")


@figure("f5-04-lab", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def lab(a, b):
    g = ph.Frame(a, (0.8, 2.04), (-5, 20), box=(0, 0, 2.3, 1.7))
    g.axes("t", "a", "s", "m/s^2", xticks=[1, 2], yticks=[0, 10, 20], grid=False, xat=-5)
    for j in range(80, 201):
        g.point(j * DT, A[j], r=1.1)
    a.text(g(1.09, 17.5), "push", pos="right")
    a.text(g(1.4, -2.45), "slide", pos="above")
    a.text(g(1.63, 0), "stop", pos="above")
    a.caption = "the acceleration"
    h = ph.Frame(b, (0.8, 2.04), (-460, 460), box=(0, 0, 2.3, 1.7))
    h.axes("t", "\\dot a", "s", "m/s^3", xticks=[1, 2], yticks=[-400, 0, 400], grid=False, xat=-460)
    for j in range(80, 201):
        h.point(j * DT, jerk(j, 1), r=1.1, hollow=True)
    h.curve(([j * DT for j in range(80, 201)], [jerk(j, 4) for j in range(80, 201)]), color="ink", width=style.CTRL)
    h.curve(([j * DT for j in range(80, 201)], [jerk(j, 16) for j in range(80, 201)]), color="accent")
    b.text(h(1.63, 125), "stop", pos="right")
    b.caption = "the jerk"
