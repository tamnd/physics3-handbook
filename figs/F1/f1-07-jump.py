"""F1, Chapter 7, fig:scl-jump. The heights of the jumps of a flea, a locust and a person on one linear scale. The
flea's bar (accent) is the height that it reaches, 35 mm (Bennet-Clark and Lucey 1967). The locust's and the
person's bars are v^2 / 2g from their take-off speeds, 3.2 m/s (Bennet-Clark 1975) and 3.13 m/s (the 0.50 m of a
good standing jump).
"""

from phb.figlib import FULL, figure, tint

from _f1_01 import Frame
from _f1_07 import H_FLEA_SEEN, H_LOCUST, H_PERSON

XR, YR = (0.0, 3.0), (0.0, 0.6)
BARS = [("flea", H_FLEA_SEEN, "accent"), ("locust", H_LOCUST, "ink"), ("person", H_PERSON, "ink")]

ALT = ("A bar chart of the height h of a jump in metres, from 0 to 0.6 up. Three bars stand side by side, marked "
       "flea, locust and person. The bar of the flea, in the accent, is low, at a few hundredths of a metre. "
       "The bars of the locust and the person are grey and reach about 0.5 m, the locust's a little higher.")


@figure("f1-07-jump", size=(FULL, 2.4), alt=ALT)
def jump(c):
    f = Frame(c, XR, YR, (0, 0, 4.2, 1.9))
    f.axes(xlabel="", ylabel=r"$h$ (m)", xticks=[], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
           yticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5"])
    for i, (name, h, col) in enumerate(BARS):
        x0, x1 = 0.3 + i, 0.3 + i + 0.4
        c.path([f(x0, 0), f(x1, 0), f(x1, h), f(x0, h)], color=col, width=0.7, closed=True,
               fill=tint(col, 0.6 if col == "accent" else 0.8))
        c.text(f((x0 + x1) / 2, 0), name, pos="below", gap=4)
