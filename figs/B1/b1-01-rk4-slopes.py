"""B1, Chapter 1, fig:kck-rk4-slopes. One RK4 step of h = 0.5 s for a football on a level path, dv/dt = -v^2/L_D with
v0 = 25 m/s and L_D = 75.4 m, the numbers of ex:kck-rk4-steps. The curve is the exact speed v0/(1 + v0 t/L_D). Each
short line is one of the four slopes a_1 to a_4, drawn through the point where it is computed. The asserts check the
slopes and the result of the example."""

from phb.figlib import figure
from phb.figlib import physics as ph

L, V0, H = 75.4, 25.0, 0.5


def a(v):
    return -v * v / L


A1 = a(V0)
P2 = V0 + H / 2 * A1
A2 = a(P2)
P3 = V0 + H / 2 * A2
A3 = a(P3)
P4 = V0 + H * A3
A4 = a(P4)
V1 = V0 + H / 6 * (A1 + 2 * A2 + 2 * A3 + A4)
EXACT = V0 / (1 + V0 * H / L)
assert abs(A1 + 8.289) < 5e-4 and abs(A2 + 6.972) < 5e-4 and abs(A3 + 7.174) < 5e-4 and abs(A4 + 6.081) < 5e-4
assert abs(P2 - 22.928) < 5e-4 and abs(P3 - 23.257) < 5e-4 and abs(P4 - 21.413) < 5e-4
assert abs(V1 - 21.4449) < 5e-5 and abs(EXACT - 21.4448) < 5e-5

ALT = ("A graph of the speed in metres per second, from 21 to 25.5, against the time in seconds, from 0 to 0.5. A "
       "curve falls from 25 at time 0 to about 21.4 at 0.5. Four short straight lines show the slopes: a1 at the "
       "start on the curve, a2 and a3 at the middle of the step, a2 lower than a3, and a4 at the end, a little below "
       "the curve. A dot at 0.5 seconds marks the result of the step, on the curve.")


@figure("b1-01-rk4-slopes", size=(4.4, 2.5), aspect="auto", alt=ALT)
def rk4_slopes(c):
    ph.plot_frame(c, 0, 0.55, 21, 25.5, x="t", xunit="s", y="v", yunit="m/s", xticks=[0, 0.25, 0.5],
                  yticks=[21, 22, 23, 24, 25])
    c.curve([(t, V0 / (1 + V0 * t / L)) for t in [0.55 * k / 100 for k in range(101)]], color="muted")
    half = 0.07
    for (t, v, s, name, lo, hi, end, pos) in (
            (0, V0, A1, "a_1", 0, 2 * half, 1, "above right"),
            (H / 2, P2, A2, "a_2", -half, half, 0, "below left"),
            (H / 2, P3, A3, "a_3", -half, half, 1, "above right"),
            (H, P4, A4, "a_4", -2 * half, 0, 0, "below left")):
        c.segment((t + lo, v + lo * s), (t + hi, v + hi * s), color="accent", width=1.2)
        c.point((t, v), color="accent")
        d = hi if end else lo
        c.label((t + d, v + d * s), name, pos=pos, color="accent")
    c.point((H, V1), color="ink", r=2.2)
    c.label((H, V1), "v_1", pos="above right")
