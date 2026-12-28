"""S15, Chapter 9, fig:trq-spanner (ex:trq-spanner). A spanner on a nut seen from the front, the handle 0.25 m long
to the left of the axis. (a) A push of 40 N down on the end, at right angles to the handle: the nut turns
counterclockwise, tau = +10 N m. (b) The same push up: clockwise, tau = -10 N m (_s15_09a.SP_*). The push arrows end
on the handle (a push), and are not to scale.
"""

from _s15_09a import SP_R, SP_TAU, axis_mark, spanner, turn_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 0.13                       # the length of the push arrow in the drawing

ALT = ("Two panels, each with a spanner seen from the front: a ring round a six-sided nut, whose centre is marked "
       "as the axis by a small circle with a dot, and a handle that points to the left. (a) An arrow marked F "
       "equals 40 N pushes down on the end of the handle. Below the handle, the distance from the axis to the end "
       "is marked 0.25 m. A curved arrow beside the nut turns counterclockwise, marked tau equals plus 10 N m. (b) "
       "The same arrow pushes up on the end of the handle, and the same distance is marked above the handle. "
       "A curved arrow beside the nut turns clockwise, marked "
       "tau equals minus 10 N m.")


@figure("s15-09-spanner", size=(4.6, 1.5), panels=2, alt=ALT)
def spanner_fig(a, b):
    a.caption = "counterclockwise"
    b.caption = "clockwise"
    for c, s in ((a, -1), (b, 1)):
        end = spanner(c, (0.0, 0.0), SP_R)
        axis_mark(c, (0.0, 0.0), 0.011)
        y0 = -s * 0.012
        c.arrow((end[0], y0 - s * L), (end[0], y0), color="accent", width=style.CURVE,
                label=r"F = 40\,\mathrm{N}", pos="right", at=0.35)
        ph.dimension(c, (end[0], s * 0.05), (0.0, s * 0.05), rf"{SP_R:.2f}\,\mathrm{{m}}", offset=0.0, ext=False)
        if s < 0:
            turn_arrow(c, (0.0, 0.0), 0.055, -60, 60, ccw=True)
            c.label((0.06, 0.0), rf"\tau = +{SP_TAU:.0f}\,\mathrm{{N\,m}}", pos="right", gap=3)
        else:
            turn_arrow(c, (0.0, 0.0), 0.055, -60, 60, ccw=False)
            c.label((0.06, 0.0), rf"\tau = -{SP_TAU:.0f}\,\mathrm{{N\,m}}", pos="right", gap=3)
