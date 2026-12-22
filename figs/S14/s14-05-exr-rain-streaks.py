"""S14, Chapter 5, fig:tdm-exr-rain-streaks (exr:tdm-rain-streaks). A side window of a car that moves to the right at
9.0 m/s, with a grid of squares on it, and rain streaks; each streak goes 2 squares down for 3 squares back (STREAK of
_s14_05a). With no wind and rain that falls straight down, the rain falls at 9.0 x 2/3 = 6.0 m/s, 10.82 m/s relative to
the car; neither number is drawn. Made up.
"""

from _s14_05a import STREAK_BACK, STREAK_CAR, STREAK_DOWN, open_arrow

from phb.figlib import figure, style

Q = 0.2                    # the side of a square on the window, in
STARTS = [(1.0, 1.0), (1.8, 1.2), (2.2, 0.6), (0.8, 0.4)]

ALT = ("A car window, a rounded rectangle with a grid of small squares on it. Four straight streaks go down and to "
       "the left; each one covers 3 squares across and 2 squares down. Above the window an open arrow points to the "
       "right, marked 9.0 m/s.")


@figure("s14-05-exr-rain-streaks", size=(4.6, 2.0), alt=ALT)
def rain_streaks(c):
    c.rounded_rect(0.0, 0.0, 2.6, 1.4, 0.12, color="ink", width=style.VECTOR, fill="white")
    c.grid(0.2, 2.4, 0.2, 1.2, step=Q)
    for x, y in STARTS:
        c.path([(x, y), (x - STREAK_BACK * Q, y - STREAK_DOWN * Q)], color="accent", width=style.CURVE)
    open_arrow(c, (0.6, 1.65), (0.6 + 0.12 * STREAK_CAR, 1.65), color="ink", w=0.03, head=0.12)
    c.label((0.6 + 0.12 * STREAK_CAR, 1.65), r"9.0\,\mathrm{m/s}", pos="right", gap=3)
