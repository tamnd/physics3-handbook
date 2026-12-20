"""M1, Chapter 9, fig:exr-rod-hit-end (exr:rod-hit-end). A free rod of 1.0 kg and 1.0 m lies on ice; a puck of 0.10
kg at 5.0 m/s, at right angles to the rod, hits one end and sticks."""

from phb.figlib import WIDE, figure, style, tint

ALT = ("Seen from above: a rod lies across the page on ice, from left to right, with its centre marked. A small "
       "puck below the right end moves up toward it at right angles, with an arrow of 5.0 metres per second.")


@figure("m1-09-exr-rod-hit-end", size=(WIDE, 1.35), alt=ALT)
def rod(c):
    c.rounded_rect(-1.5, -0.05, 1.5, 0.05, 0.04, color="ink", width=style.VECTOR, fill=tint("accent", 0.55))
    c.point((0, 0), r=2.0)
    c.label((0, 0.05), r"1.0\ \mathrm{kg},\ 1.0\ \mathrm{m}", pos="above", size="footnotesize")
    c.circle((1.45, -1.0), 0.11, color="ink", width=style.VECTOR, fill=tint("muted", 0.4))
    c.arrow((1.45, -0.85), (1.45, -0.25), color="accent", width=style.CURVE, label=r"5.0\ \mathrm{m/s}",
            pos="right")
    c.label((1.30, -1.0), r"0.10\ \mathrm{kg}", pos="left", size="footnotesize")
