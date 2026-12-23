"""S15, Chapter 3, fig:kpe-exr-foam (exr:kpe-foam). The simulated heights of the foam ball (FO_T and FO_Y of
_s15_03c.py), 13 marks from t = 0 to 0.60 s, as dots against the time, with the dashed grey curve of a fall from
2.000 m with no drag, h = 2.000 m - g t^2 / 2. The dots fall behind the curve more and more. The error bars of 5 mm
would be smaller than the dots and are left out. The reader draws the sum K + U_g.
"""

from _s15_03c import FO_T, FO_Y, FO_Y0, G

from phb.figlib import figure
from phb.figlib import physics as ph

assert len(FO_T) == 13 and abs(FO_T[-1] - 0.60) < 1e-9 and FO_Y[-1] > FO_Y0 - 0.5 * G * 0.36

ALT = ("A graph of the height h in metres, from 0 to 2.2, against the time t in seconds, from 0 to 0.65. Thirteen "
       "dots start at 2.0 metres and fall along a curve to about 0.3 metres at 0.6 seconds. A dashed grey curve "
       "for a fall with no drag starts at the same point and falls a little faster, so that the dots lie above it "
       "by more and more, by about 0.1 metres at 0.6 seconds.")


@figure("s15-03-exr-foam", size=(4.2, 2.6), aspect="auto", alt=ALT)
def foam(c):
    f = ph.Frame(c, (0, 0.65), (0, 2.2))
    f.axes("t", "h", "s", "m", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], yticks=[0, 0.5, 1.0, 1.5, 2.0],
           grid=False, over=(0.03, 0.12))
    f.curve(lambda t: FO_Y0 - 0.5 * G * t * t, 0, 0.62, color="muted", dash="dashed")
    for t, y in zip(FO_T, FO_Y, strict=True):
        f.point(t, y, color="ink", r=2.0)
    c.text(f(0.43, 0.55), "no drag", pos="left")
    c.text(f(0.5, 1.15), "readings", pos="right")
