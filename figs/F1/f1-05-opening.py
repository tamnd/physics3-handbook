"""F1, Chapter 5, fig:bpi-opening. Four frames of the Trinity fireball, drawn as discs from Table 1 of Taylor (1950)
(data/F1/taylor-trinity), at 0.10 ms, 1.08 ms, 15.0 ms and 25.0 ms. The four discs share one scale of length, shown
by a bar of 100 m; the time is above each disc and the radius below it.
"""

from phb.figlib import FULL, figure, style, tint

from _f1_05 import TRINITY

SCALE = 0.62 / 130.0             # inches per metre
FRAMES = [(0.10, 11.1), (1.08, 38.9), (15.0, 106.5), (25.0, 130.0)]
assert all((t * 1e-3, r) in TRINITY for t, r in FRAMES)
XS, YC = [0.65, 1.95, 3.25, 4.55], 0.95

ALT = ("Four square frames side by side, each with a disc in the accent at its centre. The disc grows from left to "
       "right: a small dot in the first frame, a disc of about a third of the frame in the second, and discs that "
       "nearly fill the third and the fourth frames. Above the frames are the times t = 0.10 ms, 1.08 ms, 15.0 ms "
       "and 25.0 ms, and below them the radii R = 11.1 m, 38.9 m, 106.5 m and 130.0 m. A bar under the last frame "
       "is marked 100 m.")


@figure("f1-05-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    for x, (t, r) in zip(XS, FRAMES):
        c.rounded_rect(x - 0.64, YC - 0.64, x + 0.64, YC + 0.64, 0.03, color="muted", width=style.CTRL,
                       fill=tint("ink", 0.9))
        c.circle((x, YC), r * SCALE, color="accent", width=0.6, fill=tint("accent", 0.45))
        c.label((x, YC + 0.64), rf"t = {t:.2f}\ \mathrm{{ms}}" if t < 10 else rf"t = {t:.1f}\ \mathrm{{ms}}",
                pos="above", gap=3)
        c.label((x, YC - 0.64), rf"R = {r:.1f}\ \mathrm{{m}}", pos="below", gap=3)
    x0 = XS[-1] - 50 * SCALE
    c.path([(x0, -0.12), (x0 + 100 * SCALE, -0.12)], color="ink", width=1.2)
    c.label((x0 + 50 * SCALE, -0.12), r"100\ \mathrm{m}", pos="below", gap=2)
