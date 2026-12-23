"""T1, Chapter 11, fig:mxr-predict. The question of the chapter: a band holds a bottle, and a hair dryer warms it.

A drawing, not to scale, made of the pieces of _t1_11: a beam with a hook, a band hanging as a loop, a bottle of
water of 1 kg hanging from it, a hair dryer that blows warm air on the band from the left, and a ruler beside the
bottle with a tick each centimetre. No numbers to assert.
"""

from _t1_11 import bottle, dryer, hook, loop, rect, warm_air

from phb.figlib import figure, style

ALT = ("A drawing. A rubber band hangs as a loop from a hook under a beam and holds a bottle of water by its neck. "
       "The bottle is marked 1 kilogram. On the left a hair dryer blows wavy arrows of warm air on the band. A "
       "ruler stands on the right, beside the bottle.")


@figure("t1-11-predict", size=(3.0, 2.6), alt=ALT)
def predict(c):
    top = hook(c, 0.0, 2.6, w=1.2)
    neck = (0.0, 0.95)
    loop(c, top, neck)
    bottle(c, 0.0, neck[1], up=False)
    c.label((0.0, 0.3), r"1\,\mathrm{kg}", pos="center")
    mouth = dryer(c, -1.3, 1.7, s=1.0)
    warm_air(c, (mouth[0] + 0.05, mouth[1]), (-0.12, 1.7))
    c.text((-1.3, 1.28), "hair dryer", pos="below", gap=2)
    rect(c, 0.55, -0.05, 0.75, 2.0, fill="white", width=style.CTRL)
    for k in range(21):
        y = k * 0.1
        if y < 1.95:
            c.path([(0.55, y), (0.55 + (0.09 if k % 5 == 0 else 0.05), y)], color="ink", width=style.CONSTR)
    c.text((0.75, 1.0), "ruler", pos="right", gap=3)
