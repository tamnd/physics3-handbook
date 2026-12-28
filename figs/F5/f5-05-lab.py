"""F5, Chapter 5, fig:qdr-lab. The simulated record of a phone pushed across a table, integrated twice.

The readings are simulated, from data/F5/phone-push (fetch.py, seed 2026), one every 0.01 s. OFFSET of _f5_05 is the
mean of the quiet readings, before 0.95 s and from 1.70 s, as in Example_phonePush of examples/F5/quad. (a) The
acceleration less OFFSET. (b) The velocity, running of _f5_05 applied to the readings as they are (grey) and less
OFFSET (ink). (c) The position, running applied once more, the same way, and from the window 0.95 s to 1.70 s only
(accent). The bar at the right, with caps, runs from 0 to the ruler reading 0.363 m.
"""

from _f5_05 import OFFSET, RAW, running

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DT = 0.01
TS = [i * DT for i in range(len(RAW))]
A = [v - OFFSET for v in RAW]
V_RAW, V = running(RAW, DT), running(A, DT)
X_RAW, X = running(V_RAW, DT), running(V, DT)
XW = running(running(A[95:171], DT), DT)
RULER = 0.363
assert f"{X_RAW[399]:.4f}" == "0.4860" and f"{X[399]:.4f}" == "0.3565" and f"{XW[-1]:.4f}" == "0.3627"

ALT = ("Three graphs against time in seconds, from 0 to 4. Left: acceleration in metres per second squared, from -5 "
       "to 20. The dots lie near 0, rise to about 17.5 near 1.08 s, stay near -2.5 until about 1.62 s, then return "
       "to 0. Middle: velocity in metres per second, from 0 to about 1.2. A black curve rises to about 1.18 near "
       "1.14 s, falls back to 0 at about 1.62 s and stays there. A grey curve follows it, ends the push a little "
       "higher and then climbs slowly to about 0.07 at 4 s. Right: position in metres, from 0 to 0.5. A black curve "
       "rises from 0 between 1 and 1.7 s and then stays flat near 0.36. A grey curve rises the same way and then "
       "keeps climbing to about 0.49 at 4 s. A short accent curve, from 0.95 to 1.7 s, lies on the black one and "
       "ends near 0.36. A vertical bar with caps at the right, labelled ruler, runs from 0 to 0.363.")


@figure("f5-05-lab", size=(FULL, 2.3), panels=3, share=False, alt=ALT)
def lab(a, b, c):
    g = ph.Frame(a, (0, 4.1), (-5, 20), box=(0, 0, 1.35, 1.6))
    g.axes("t", "a", "s", "m/s^2", xticks=[0, 2, 4], yticks=[0, 10, 20], grid=False, xat=-5)
    for t, v in zip(TS, A):
        g.point(t, v, r=0.8)
    a.caption = "the acceleration"
    h = ph.Frame(b, (0, 4.1), (-0.1, 1.3), box=(0, 0, 1.35, 1.6))
    h.axes("t", "v", "s", "m/s", xticks=[0, 2, 4], yticks=[0, 1], grid=False, xat=-0.1)
    h.curve((TS, V_RAW), color="muted", width=style.VECTOR)
    h.curve((TS, V), color="ink")
    b.caption = "the velocity"
    k = ph.Frame(c, (0, 4.4), (0, 0.55), box=(0, 0, 1.35, 1.6))
    k.axes("t", "x", "s", "m", xticks=[0, 2, 4], yticks=[0, 0.25, 0.5], yticklabels=["0", "1/4", "1/2"], grid=False)
    k.curve((TS, X_RAW), color="muted", width=style.VECTOR)
    k.curve((TS, X), color="ink")
    k.curve(([0.95 + i * DT for i in range(len(XW))], XW), color="accent")
    c.path([k(4.3, 0), k(4.3, RULER)], color="ink", width=style.VECTOR)
    for y in (0, RULER):
        c.path([k(4.22, y), k(4.38, y)], color="ink", width=style.VECTOR)
    c.text(k(4.3, 0.18), "ruler", pos="left")
    c.caption = "the position"
