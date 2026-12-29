"""F6, Chapter 6, fig:mce-jack-values. The jackknife means of the 15 periods, as the readings reflected and shrunk.

The 15 periods of the long pendulum on a top scale from 1.904 to 2.144 s, and their jackknife means, the mean of the
other 14, on a bottom scale 14 times finer, from 2.0154 to 2.0326 s, from sims/F6/bootstrap/out/jack-values.csv.
Both scales are centred on the mean 2.024 s, and the bottom one runs the same way as the top one. A jackknife mean is
2.024 - (T - 2.024)/14, so each line from a reading to its jackknife mean passes through one point midway between
the scales. The longest period, 2.10 s, and its jackknife mean, 2.0186 s, are in the accent colour.
"""
from _f6_06 import LONG, table

from phb.figlib import FULL, figure, style

J = table("jack-values.csv")
M = sum(LONG) / 15
assert list(J["period"]) == LONG and round(M, 4) == 2.024
assert all(abs(j - (15 * M - t) / 14) < 6e-6 for t, j in zip(J["period"], J["jackknife_mean"]))
assert (round(min(J["jackknife_mean"]), 4), round(max(J["jackknife_mean"]), 4)) == (2.0186, 2.0314)
assert J["jackknife_mean"][list(J["period"]).index(2.10)] == min(J["jackknife_mean"])

X0, K = 2.2, 2.0 / 0.12      # the middle of the scales in cm, and cm per second on the top scale
TOP, BOT = 1.5, 0.3


def xt(t):
    """The place of a period on the top scale."""
    return X0 + K * (t - M)


def xb(t):
    """The place of a jackknife mean on the bottom scale, 14 times finer."""
    return X0 + 14 * K * (t - M)


ALT = ("Two horizontal scales, one above the other, both centred on 2.024 seconds. The top scale runs from 1.92 to "
       "2.12 seconds and carries 15 dots, the periods, from 1.92 to 2.10. The bottom scale runs from 2.016 to "
       "2.032 seconds, 14 times finer, and carries the 15 jackknife means. A line joins each period to its "
       "jackknife mean. All lines cross at one point midway between the scales, so the order flips: the longest "
       "period, 2.10 on the far right above, joins the smallest jackknife mean, 2.0186 on the left below.")


@figure("f6-06-jack-values", size=(FULL, 2.0), aspect="auto", alt=ALT)
def jack_values(c):
    for y, lo, hi in ((TOP, xt(1.904), xt(2.144)), (BOT, xb(2.0154), xb(2.0326))):
        c.segment((lo, y), (hi, y), color="ink", width=style.AXIS)
    for t in (1.92, 1.96, 2.00, 2.04, 2.08, 2.12):
        c.tick((xt(t), TOP), direction=(0, 1))
        c.label((xt(t), TOP), f"{t:.2f}", pos="above", size="footnotesize", tick=True)
    for t in (2.016, 2.020, 2.024, 2.028, 2.032):
        c.tick((xb(t), BOT), direction=(0, 1))
        c.label((xb(t), BOT), f"{t:.3f}", pos="below", size="footnotesize", tick=True)
    c.label((xt(2.144), TOP), "T\\ (\\mathrm{s})", pos="right")
    c.label((xb(2.0326), BOT), "\\bar T_{(i)}\\ (\\mathrm{s})", pos="right")
    for t, j in sorted(set(zip(J["period"], J["jackknife_mean"]))):
        col = "accent" if t == 2.10 else "ink"
        c.segment((xt(t), TOP), (xb(j), BOT), color=col if t == 2.10 else "muted", width=style.CTRL)
        c.point((xt(t), TOP), color=col, r=1.5)
        c.point((xb(j), BOT), color=col, r=1.5)
