"""S14, Chapter 4, fig:ffa-exr-video (exr:ffa-video). A ball dropped from rest beside a vertical metre rule, at every
third frame of a film at 30 frames per second (made-up readings: VIDEO_Y in _s14_04b.py, a fall at g = 9.81 m/s^2
read to 0.005 m). The rule reads the distance below the release, downward from 0 to 0.9 m.
"""

from _s14_04b import VIDEO_DT, VIDEO_Y

from phb.figlib import figure, style
from phb.figlib import physics as ph

R = 0.018

ALT = ("A vertical metre rule with marks every 0.1 m, numbered from 0 at the top to 0.9 at the bottom. Beside it, a "
       "ball at five places, labelled 0 s, 0.1 s, 0.2 s, 0.3 s and 0.4 s: at 0, 0.050, 0.195, 0.440 and 0.785 m "
       "below the top. The gaps between the places grow.")


@figure("s14-04-exr-video", size=(4.6, 2.8), alt=ALT)
def video(c):
    c.rounded_rect(-0.07, -0.93, 0.0, 0.03, 0.005, color="ink", width=style.CTRL, fill="muted!20")
    for k in range(0, 91):
        d = k / 100
        long = k % 10 == 0
        c.path([(0.0, -d), (-0.025 if not long else -0.05, -d)], color="ink",
               width=style.AXIS if not long else style.CTRL)
        if long:
            c.label((-0.07, -d), "0" if k == 0 else f"{d:.1f}", pos="left", gap=2, tick=True)
    c.label((-0.07, 0.03), r"\mathrm{m}", pos="above left", gap=2, tick=True)
    for k, d in enumerate(VIDEO_Y):
        p = (0.05, -d - R)
        ph.ball(c, p, r=R, fill="accent", k=0.5)
        c.path([(0.0, -d), (0.025, -d)], color="accent", width=style.CTRL)
        c.label((0.05 + R, -d - R), rf"{k * VIDEO_DT:.1f}\,\mathrm{{s}}" if k else r"0\,\mathrm{s}", pos="right",
                gap=3)
    ph.ground(c, -0.2, 0.35, y=-0.96)
