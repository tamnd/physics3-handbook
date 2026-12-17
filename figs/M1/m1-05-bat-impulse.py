"""M1, Chapter 5, fig:bat-impulse. The momentum before and after a ball meets a bat, and the impulse that joins
them."""

from phb.figlib import WIDE, figure

from _m1_05 import BAT_J, BAT_P1, BAT_P2, ball

ALT = ("Left: a ball comes in from the right at 40 m/s and leaves up and to the right at 45 m/s, 30 degrees above "
       "the horizontal. Right: the vector triangle. The momentum before points left, the momentum after points "
       "up and right, and the impulse of the bat goes from the tip of the first to the tip of the second.")


@figure("m1-05-bat-impulse", size=(WIDE, 2.2), panels=2, ratios=(1, 1.25), share=False, alt=ALT)
def bat(a, b):
    # (a) the ball and the bat
    a.segment((-0.3, -0.9), (0.25, 0.9), color="ink", width=3.0)
    ball(a, (0.55, 0.0), 0.16, color="series1")
    a.arrow((2.6, -0.35), (1.1, -0.35), color="series1", label="\\mathbf{v}_1", pos="below")
    a.arrow((0.9, 0.3), (2.3, 1.1), color="series2", label="\\mathbf{v}_2", pos="above left")
    a.caption = "the ball and the bat"
    # (b) the vectors, 1 unit of the drawing for 1 kg m/s: p1 + J = p2
    o = (0.0, 0.0)
    b.arrow(o, BAT_P1, color="series1", label="\\mathbf{p}_1", pos="below", at=0.5)
    b.arrow(o, BAT_P2, color="series2", label="\\mathbf{p}_2", pos="below right", at=0.6)
    b.arrow(BAT_P1, BAT_P2, color="ink", width=1.2, label="\\mathbf{J} = \\Delta\\mathbf{p}", pos="above left",
            at=0.5)
    b.point(o, color="ink", r=1.5)
    b.caption = "the vector triangle"
