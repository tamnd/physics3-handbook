"""S15, Chapter 7, fig:mom-bounce (ex:mom-tennis-e), the still of the moving figure mom-bounce. The height of a
simulated tennis ball against time: let go from rest at h_0 = 1.00 m, e = 0.75 at each bounce and no air drag, five
bounces (the clicks, dots on the time axis). Dashed lines mark the tops h_1 = e^2 h_0 and h_2 = e^4 h_0 of the first
two arches, and double arrows mark the times t_1 and t_2 between the first three clicks.
"""

from _s15_07b import BN_CLICKS, BN_E, BN_FLIGHTS, BN_H0, BN_T0, G

from phb.figlib import figure, style
from phb.figlib import physics as ph

PEAKS = [BN_E ** (2 * n) * BN_H0 for n in range(3)]
TOPS = [0.0] + [BN_CLICKS[n - 1] + BN_FLIGHTS[n - 1] / 2 for n in (1, 2)]
assert f"{PEAKS[1]:.4f}" == "0.5625" and f"{PEAKS[2]:.4f}" == "0.3164"
assert abs(G * BN_FLIGHTS[0] ** 2 / 8 - PEAKS[1]) < 1e-12           # h = g t^2 / 8
LIFT = 0.12                                                          # the double arrows above the tops

ALT = ("A graph of the height h up against the time t across, from 0 to 2.5 s. The curve starts at h 0 on the "
       "height axis, falls to the time axis, and then makes five arches, each lower and narrower than the one "
       "before. A dot on the time axis marks each bounce. Dashed lines mark the tops of the first two arches, h 1 "
       "and h 2. Double arrows above the first two arches mark the times between the first three bounces, t 1 and "
       "t 2.")


def arc(n):
    """The height during flight n: n = 0 is the drop from rest, n >= 1 the flight after bounce n."""
    if n == 0:
        return (lambda t: BN_H0 - G * t * t / 2), 0.0, BN_T0
    t0, u = BN_CLICKS[n - 1], G * BN_FLIGHTS[n - 1] / 2
    return (lambda t: max(0.0, u * (t - t0) - G * (t - t0) ** 2 / 2)), t0, BN_CLICKS[n]


@figure("s15-07-bounce", size=(4.6, 2.0), aspect="auto", alt=ALT)
def fig(c):
    f = ph.Frame(c, (0, 2.7), (0, 1.2))
    f.axes("t", "h", xunit="s", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=PEAKS[::-1],
           yticklabels=["h_2", "h_1", "h_0"], grid=False, over=(0.12, 0.12))
    for n in range(6):
        h, t0, t1 = arc(n)
        f.curve(h, t0, t1, color="accent")
    for t in BN_CLICKS:
        f.point(t, 0.0, color="ink", r=1.8)
    for n in (1, 2):
        c.path([f(0, PEAKS[n]), f(TOPS[n], PEAKS[n])], color="muted", width=style.CONSTR, dash="dashed")
        p, q = f(BN_CLICKS[n - 1], 0.0), f(BN_CLICKS[n], 0.0)
        ph.dimension(c, p, q, f"t_{n}", offset=f(0, PEAKS[n] + LIFT)[1] - f(0, 0)[1])
