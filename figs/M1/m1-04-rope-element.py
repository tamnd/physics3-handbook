"""M1, Chapter 4, fig:rope-element. A rope around a post, and the free-body diagram of a short piece of it.

Left: a rope wraps half a turn around a round post, seen along the axis of the post; the load pulls the upper end with
F_T,1 and the hand holds the lower end with F_T,2. The angle of contact theta is marked by the arc outside the rope, and
the dark short piece at the right is the piece of the right panel. Right: the piece over the angle d theta, enlarged.
The tension F_T at one end and F_T + dF_T at the other point along the rope, turned by d theta from each other. The
post pushes the piece outward with dF_N = F_T d theta, and static friction df = mu_s dF_N points along the post toward
the end with the smaller tension. The arrows show directions; their lengths are not to scale.
"""

from _m1_04 import BODY, FRICTION, NORMAL, TENSION, add, force, mul, polar

from phb.figlib import WIDE, figure, style, tint

ROPE = tint("series2", 0.35)
R = 1.0

ALT = ("Left: a round post seen from above, with a rope around its right half. The upper end of the rope goes to the "
       "left to the load, with the tension F T 1, and the lower end goes to the left to the hand, with the smaller "
       "tension F T 2. An arc outside the rope marks the angle of contact theta, and a short dark piece of the rope "
       "is marked. Right: this piece enlarged, lying on the curved surface of the post, with two dashed radii from "
       "the centre of the post that make the small angle d theta. At the left end the tension F T pulls along the rope "
       "to the left; at the right end the tension F T plus d F T pulls to the right. The normal force d F N of the post "
       "points outward, away from the post, and the friction d f points along the rope toward the left end.")


@figure("m1-04-rope-element", size=(WIDE, 2.1), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def rope_element(a, b):
    a.circle((0, 0), R * 0.94, fill=BODY, color="ink", width=style.VECTOR)
    a.arc((0, 0), R, -90, 90, color=ROPE, width=3.0)
    a.segment((0, R), (-1.9, R), color=ROPE, width=3.0)
    a.segment((0, -R), (-1.9, -R), color=ROPE, width=3.0)
    a.arc((0, 0), R, -7, 7, color="ink", width=3.0)
    force(a, (-1.9, R), (-1.0, 0), "\\mathbf{F}_{T,1}", color=TENSION, pos="above")
    force(a, (-1.9, -R), (-0.6, 0), "\\mathbf{F}_{T,2}", color=TENSION, pos="below")
    a.text((-1.0, R), "to the load", pos="above", size="footnotesize")
    a.text((-1.0, -R), "to the hand", pos="below", size="footnotesize")
    a.arc((0, 0), 1.45 * R, -88, 88, color="ink", width=style.CTRL, arrow="<->")
    a.label((1.45 * R, 0), "\\theta", pos="right")

    R2, d = 2.4, 16.0
    o = (0, 0)
    pts = [o] + [polar(R2 * 0.97, 90 - d - 8 + i * (2 * d + 16) / 30) for i in range(31)]
    b.region(pts, color="ink", k=0.88)
    P, Q = polar(R2, 90 + d), polar(R2, 90 - d)
    b.segment(o, P, color="muted", width=style.CTRL, dash="dashed")
    b.segment(o, Q, color="muted", width=style.CTRL, dash="dashed")
    b.angle(o, Q, P, "\\mathrm{d}\\theta", r=16)
    b.arc(o, R2, 90 - d, 90 + d, color=ROPE, width=3.0)
    force(b, P, mul(1.3, polar(1, 180 + d)), "\\mathbf{F}_T", color=TENSION, pos="below")
    force(b, Q, mul(1.5, polar(1, -d)), "\\mathbf{F}_T + \\mathrm{d}\\mathbf{F}_T", color=TENSION, pos="below")
    top = (0, R2 + 0.05)
    force(b, top, (0, 0.8), "\\mathrm{d}\\mathbf{F}_N", color=NORMAL, pos="right")
    force(b, add(top, (0, 0.06)), (-0.55, 0), "\\mathrm{d}\\mathbf{F}_f", color=FRICTION, pos="above")
