"""B2, Chapter 1, fig:enu-ex-cooker, exr:enu-rice-cooker. The power of a model rice cooker against time: 600 W for
0.5 h to cook, then 40 W for 3 h to keep warm. Model values of the exercise."""

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

COOK, T_COOK, WARM, T_WARM = 600, 0.5, 40, 3.0
assert COOK * T_COOK / 1000 == 0.30 and round(WARM * T_WARM / 1000, 2) == 0.12

ALT = ("A graph of power in watts against time in hours, from 0 to 4 hours. A tall shaded block of 600 W from 0 to "
       "0.5 h is labelled cook. A low shaded block of 40 W from 0.5 to 3.5 h is labelled keep warm. The power is 0 "
       "after 3.5 h.")


@figure("b2-01-ex-cooker", size=(4.2, 2.3), aspect="auto", alt=ALT)
def ex_cooker(c):
    ph.plot_frame(c, 0, 4, 0, 700, x="t", y="P", xunit="h", yunit="W", xticks=[0, 0.5, 1, 2, 3, 3.5, 4],
                  yticks=[0, 200, 400, 600], grid=False)
    end = T_COOK + T_WARM
    c.region([(0, 0), (T_COOK, 0), (T_COOK, COOK), (0, COOK)], color="series4", k=0.55, edge="series4", width=0.5)
    c.region([(T_COOK, 0), (end, 0), (end, WARM), (T_COOK, WARM)], color="series4", k=0.55, edge="series4",
             width=0.5)
    c.text((T_COOK + 0.1, 560), "cook, 600 W for 30 min", pos="right")
    c.text((2.0, WARM + 25), "keep warm, 40 W for 3 h", pos="above")
