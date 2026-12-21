"""F3, Chapter 3, fig:itg-predict. Three force laws that end at 20 N after a stretch of 0.10 m.

The laws of exr:itg-predict-check, with F1 = 20 N and x1 = 0.10 m: (A) F1 [1 - (1 - x/x1)^2], (B) F1 x/x1 and
(C) F1 (x/x1)^2. All three start at zero and end at F1 (asserted). Their works, 4/3, 1 and 2/3 J, are left for the
exercise, so the figure shows no areas.
"""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

F1, X1 = 20.0, 0.10
LAWS = (lambda x: F1 * (1 - (1 - x / X1) ** 2), lambda x: F1 * x / X1, lambda x: F1 * (x / X1) ** 2)
for law in LAWS:
    assert abs(law(0.0)) < 1e-12 and abs(law(X1) - F1) < 1e-12

ALT = ("A graph of the force F in newtons, from 0 to 20, against the stretch x in metres, from 0 to 0.10. Three "
       "curves start at the origin and end at the same point, 20 newtons at 0.10 metres. Curve A rises fast at first "
       "and then levels off, and lies highest. Line B is straight. Curve C rises slowly at first and then fast, and "
       "lies lowest.")


@figure("f3-03-predict", size=(WIDE, 2.4), alt=ALT)
def predict(c):
    f = ph.Frame(c, (0, 0.10), (0, 20), box=(0, 0, 3.0, 2.0))
    f.axes("x", "F", "m", "N", xticks=[0, 0.025, 0.05, 0.075, 0.10], yticks=[0, 5, 10, 15, 20],
           xticklabels=["0", "", "0.05", "", "0.10"])
    for k, (law, name, at) in enumerate(zip(LAWS, "ABC", (0.35, 0.55, 0.62), strict=True)):
        f.curve(law, 0, X1, color=f"series{k + 1}", label=f"\\mathrm{{{name}}}", at=at,
                pos=("above left", "above left", "below right")[k])
