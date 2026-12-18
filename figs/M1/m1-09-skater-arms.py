"""M1, Chapter 9, fig:skater-arms. A skater seen from above with the arms out and in, and omega(t) as she pulls in
from t = 1.0 s to 1.5 s: I goes from 3.5 to 1.2 kg m^2 and I omega = 33.0 kg m^2/s stays the same (ex:skater-spin)."""

from phb.figlib import FULL, figure, style

from _m1_09 import SK_I1, SK_I2, SK_L, Frame, person_top, turn_arrow

assert round(SK_L, 1) == 33.0 and round(SK_L / SK_I2, 1) == 27.5


def inertia(t):
    if t < 1.0:
        return SK_I1
    if t > 1.5:
        return SK_I2
    u = (t - 1.0) / 0.5
    return SK_I1 + (SK_I2 - SK_I1) * (3 * u * u - 2 * u ** 3)


ALT = ("Three panels. Left and middle: a skater seen from above, a round body and head, first with the arms "
       "straight out to the sides and then with the arms folded in; a curved arrow round each shows the turn, "
       "thicker when the arms are in. Right: a graph against time, 0 to 2.5 seconds. The angular velocity is 9.4 "
       "radians per second until 1.0 second, rises during half a second and stays at 27.5 radians per second. A "
       "grey line at 33.0 for I omega stays flat all the time.")


@figure("m1-09-skater-arms", size=(FULL, 2.3), panels=3, ratios=(1, 1, 1.7), share=False, alt=ALT)
def skater(a, b, g):
    for c, arms, fast in ((a, 0.95, False), (b, 0.42, True)):
        person_top(c, (0, 0), 90, arms=arms)
        turn_arrow(c, (0, 0), 1.25, 200, 320, color="accent", width=2.2 if fast else style.VECTOR)
        c.label((0.0, -1.25), r"\omega", pos="below", color="accent")
    a.caption = "arms out"
    b.caption = "arms in"
    f = Frame(g, (0, 2.5), (0, 36), (0, 0, 4.2, 3.0))
    f.axes(xlabel=r"t\ (\mathrm{s})", ylabel="", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[0, 10, 20, 30])
    ts = [2.5 * k / 250 for k in range(251)]
    g.curve(f.pts(ts, [SK_L / inertia(t) for t in ts]), color="accent")
    g.path(f.pts([0, 2.5], [SK_L, SK_L]), color="muted", width=style.CURVE)
    g.label(f(0.15, SK_L / SK_I1), r"\omega\ (\mathrm{rad/s})", pos="above right", color="accent")
    g.label(f(0.15, SK_L), r"I\omega\ (\mathrm{kg\,m^2/s})", pos="above right", color="mutedtext")
    g.caption = "the angular velocity"
