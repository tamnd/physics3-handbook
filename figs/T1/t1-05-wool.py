"""T1, Chapter 5, fig:htr-wool. The loss of a brick wall against the thickness of the glass wool on it.

q = 20 K/(0.13 + 0.22/0.72 + w/0.038 + 0.04) in W/m^2, w from 0 to 25 cm. Dots every 5 cm: 42, 11.2, 6.4, 4.5, 3.5 and
2.8 (asserted).
"""

from _t1_05 import K_BRICK, K_WOOL, R_IN, R_OUT

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph


def loss(cm: float) -> float:
    return 20 / (R_IN + 0.22 / K_BRICK + cm / 100 / K_WOOL + R_OUT)


assert [round(loss(w), 1) for w in range(0, 26, 5)] == [42.1, 11.2, 6.4, 4.5, 3.5, 2.8]
ALT = ("A graph of the heat loss in watts per square metre, from 0 to 45, against the thickness of the glass "
       "wool from 0 to 25 centimetres. The curve falls steeply from 42 with no wool to 11 at 5 centimetres, then "
       "ever more slowly to 6.4, 4.5, 3.5 and 2.8 at 25 centimetres.")


@figure("t1-05-wool", size=(WIDE, 2.4), alt=ALT)
def wool(c):
    f = ph.Frame(c, (0, 25), (0, 45), box=(0, 0, 3.1, 1.75))
    f.axes("d", "q", "cm", r"\mathrm{W}/\mathrm{m}^2", xticks=range(0, 26, 5), yticks=range(0, 41, 10), over=0.15)
    f.curve(loss, 0, 25, n=200)
    for w in range(0, 26, 5):
        f.point(w, loss(w), color="ink", r=2.2)
