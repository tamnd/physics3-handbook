"""B1, Chapter 12, fig:saf-exr-helmet, the exercises (exr:saf-helmet-curve). A model of a liner in a drop test: the
force on the headform against the crush. As the liner crushes, the force rises in a straight line to 5.92 kN at
23.4 mm (the upper line); as the headform bounces back, it falls in a straight line to zero at 21.0 mm (the lower
line). The shaded triangle between the lines is the energy that the liner keeps."""

from phb.figlib import figure
from phb.figlib import physics as ph

PEAK, S_MAX, S_END = 5.92, 23.4, 21.0
assert S_END < S_MAX

ALT = ("A graph of the force in kilonewtons, 0 to 7, against the crush in millimetres, 0 to 25. A straight line "
       "with an arrow rises from the origin to 5.92 kN at 23.4 mm. A second straight line with an arrow falls "
       "steeply from that point back to zero at 21.0 mm. The triangle between the two lines and the crush axis, "
       "from the origin to 21.0 mm, is shaded. Dashed lines mark 5.92 on the force axis and 23.4 mm on the crush axis.")


@figure("b1-12-exr-helmet", size=(4.25, 2.3), aspect="auto", alt=ALT)
def exr_helmet(c):
    ph.plot_frame(c, 0, 27, 0, 7, x="s", y="F", xunit="mm", yunit="kN", xticks=[0, 5, 10, 15, 21.0, 23.4],
                  xticklabels=["0", "5", "10", "15", "21.0", "23.4"], yticks=[0, 2, 4, 5.92],
                  yticklabels=["0", "2", "4", "5.92"], grid=False)
    c.region([(0, 0), (S_MAX, PEAK), (S_END, 0)], color="accent", k=0.65)
    c.path([(0, PEAK), (S_MAX, PEAK), (S_MAX, 0)], color="muted", width=0.5, dash="dashed")
    c.path([(0, 0), (S_MAX * 0.55, PEAK * 0.55)], color="accent", width=1.2, arrow="->")
    c.path([(S_MAX * 0.55, PEAK * 0.55), (S_MAX, PEAK)], color="accent", width=1.2)
    c.path([(S_MAX, PEAK), (S_MAX - 0.5 * (S_MAX - S_END), 0.5 * PEAK)], color="ink", width=1.0, arrow="->")
    c.path([(S_MAX - 0.5 * (S_MAX - S_END), 0.5 * PEAK), (S_END, 0)], color="ink", width=1.0)
    c.text((9, 3.2), "crushing", pos="left", color="accent", halo=True)
    c.text((20.6, 1.0), "bouncing back", pos="left")
