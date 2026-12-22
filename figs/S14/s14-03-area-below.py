"""S14, Chapter 3, fig:acc-area-below. A trip back: a cart pushed up a slope with v0 = +3 m/s and a = -1 m/s^2
(_s14_03a.BACK), for 5 s. The area above the time axis (0 to 3 s) is +4.5 m, the cart going up; the area below
(3 s to 5 s) is -2 m, the cart coming back. The displacement is 2.5 m and the distance travelled is 6.5 m.
"""

from _s14_03a import BACK_A, BACK_DOWN, BACK_T, BACK_TURN, BACK_UP, BACK_V0

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert BACK_UP + BACK_DOWN == 2.5 and BACK_UP - BACK_DOWN == 6.5

ALT = ("A graph of velocity v from -3 to 3 m/s against time t from 0 to 5 s, with the time axis across the middle. "
       "A straight line falls from 3 m/s at 0 s, crosses the time axis at 3 s and reaches -2 m/s at 5 s. The "
       "triangle above the axis is shaded and marked +4.5 m; the triangle below the axis is shaded grey and "
       "marked -2 m.")


def v_of(t):
    return BACK_V0 + BACK_A * t


@figure("s14-03-area-below", size=(4.6, 2.2), aspect="auto", alt=ALT)
def below(c):
    f = ph.Frame(c, (0, 5.5), (-3, 3.5))
    f.axes("t", "v", "s", "m/s", xticks=range(1, 6), yticks=range(-3, 4), xat=0, over=(0.25, 0.4))
    c.region([f(0, 0), f(BACK_TURN, 0), f(0, BACK_V0)], k=0.7)
    c.region([f(BACK_TURN, 0), f(BACK_T, 0), f(BACK_T, v_of(BACK_T))], color="muted", k=0.7)
    f.curve(v_of, 0, BACK_T)
    c.helper(f(BACK_T, 0), f(BACK_T, v_of(BACK_T)))
    c.label(f(1.0, 1.0), r"+4.5\,\mathrm{m}", pos="center")
    c.label(f(4.35, -0.6), r"-2\,\mathrm{m}", pos="center")
