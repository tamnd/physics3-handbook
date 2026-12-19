"""M1, Chapter 3, fig:misconception-motion-needs-force, fig:fci-items. The figures of section 3.8, the misconceptions."""

from __future__ import annotations

from _m1_03 import G, block, fbd, ground

from phb.figlib import FULL, figure, tint

ALT_MOTION = ("Left: a crate that slides to the right after a push, drawn with a wrong forward arrow for the push "
              "that it carries. Right: the same crate with its true forces, weight down, normal force up and "
              "friction back, and its velocity arrows that get shorter.")
ALT_FCI = ("Four small pictures: a truck and a car that collide with equal and opposite forces; a book on a table "
           "with its weight and the normal force, which are not a pair; a person in a lift that speeds up, with "
           "the normal force longer than the weight; a ball at the top of its flight with its weight only.")

LIFT_M, LIFT_UP = 60.0, 2.0    # kg and m/s^2: the person in the lift of panel (c)


@figure("m1-03-misconception-motion-needs-force", size=(FULL, 2.0), panels=2, share=False, alt=ALT_MOTION)
def motion_needs_force(a, b):
    """M1, Chapter 3, fig:misconception-motion-needs-force. (a) the impetus picture; (b) the forces on the crate after the push,
    with v = 3, 2 and 1 m/s drawn at 0.3 drawing units per m/s."""
    ground(a, -0.3, 4.4, 0.0)
    block(a, 1.2, 0.0, 0.9, 0.6, fill="muted", k=0.7)
    a.arrow((2.1, 0.3), (3.9, 0.3), color="muted", width=1.0, dash="dashed", label=r"\text{force of the push}",
            pos="above", at=0.55)
    a.arrow((1.2, 0.95), (2.1, 0.95), color="accent", width=1.0, label=r"\mathbf{v}", pos="above", at=0.5)
    a.text((1.65, -0.5), "wrong", pos="center", color="muted")
    a.view(-0.3, 4.4, -0.7, 1.8)
    a.caption = "the belief"
    ground(b, -0.3, 4.6, 0.0)
    for k, (x, v) in enumerate(zip((0.0, 1.5, 3.0), (3.0, 2.0, 1.0))):
        last = k == 2
        block(b, x, 0.0, 0.9, 0.6, fill="muted", k=0.7 if last else 0.9)
        b.arrow((x, 1.4), (x + 0.3 * v, 1.4), color="accent", width=1.0,
                label=rf"{v:.0f}\ \mathrm{{m/s}}", pos="above", at=0.5)
    c = (3.45, 0.3)
    fbd(b, c, [((0, -0.75), r"\mathbf{F}_g", "right"), ((0, 0.75), r"\mathbf{F}_N", "left"),
               ((-0.6, 0), r"\mathbf{F}_f", "below")])
    b.view(-0.3, 4.6, -0.7, 1.8)
    b.caption = "the forces after the push"


@figure("m1-03-fci-items", size=(FULL, 2.3), panels=4, ratios=(1.5, 1, 1, 1), share=False, alt=ALT_FCI)
def fci_items(a, b, c, d):
    """M1, Chapter 3, fig:fci-items. (c) is drawn for a 60 kg person and an upward acceleration of 2 m/s^2:
    F_N = m (g + a) = 709 N against F_g = 589 N, at 1 drawing unit per 600 N."""
    # (a) the truck and the car at the moment of contact
    ground(a, -0.2, 3.4, 0.0)
    block(a, 0.0, 0.0, 1.6, 1.0, fill="muted", k=0.7)
    block(a, 1.6, 0.0, 1.0, 0.5, fill="muted", k=0.85)
    a.text((0.8, 0.5), "truck", pos="center")
    a.text((2.1, 0.25), "car", pos="center")
    a.arrow((1.6, 1.25), (0.9, 1.25), width=1.0, label=r"\mathbf{F}", pos="above")
    a.arrow((1.6, 0.75), (2.3, 0.75), width=1.0, label=r"-\mathbf{F}", pos="above")
    a.view(-0.2, 3.4, -0.5, 1.7)
    a.caption = "a collision"
    # (b) the book on the table: two forces on one body, equal here, but not a pair
    block(b, -0.6, -0.12, 1.2, 0.12, fill="muted", k=0.7)
    block(b, -0.3, 0.0, 0.6, 0.2, fill="muted", k=0.85)
    fbd(b, (0, 0.1), [((0, -0.8), r"\mathbf{F}_g", "right"), ((0, 0.8), r"\mathbf{F}_N", "right")])
    b.text((0, -1.05), "not a pair", pos="center", color="muted")
    b.view(-0.8, 0.8, -1.3, 1.1)
    b.caption = "a book at rest"
    # (c) the person in a lift that speeds up upward
    fn, fg = LIFT_M * (G + LIFT_UP), LIFT_M * G
    assert abs(fn - 708.6) < 0.05 and abs(fg - 588.6) < 0.05
    s = 1 / 600
    b2 = [(-0.6, -1.0), (0.6, -1.0), (0.6, 1.0), (-0.6, 1.0)]
    c.polygon(b2, color="ink", width=0.8)
    block(c, -0.15, -1.0, 0.3, 0.7, fill="muted", k=0.7)
    fbd(c, (0, -0.65), [((0, s * fn), r"\mathbf{F}_N", "right"), ((0, -s * fg), r"\mathbf{F}_g", "right")])
    c.arrow((-0.9, -0.3), (-0.9, 0.3), color="accent", width=1.0, label=r"\mathbf{a}", pos="left")
    c.view(-1.3, 0.9, -1.9, 1.1)
    c.caption = r"a lift speeds up"
    # (d) the ball at the top of a vertical throw: v = 0 there, and the only force is its weight
    d.segment((0, -1.0), (0, 0.55), color="muted", width=0.5, dash="dashed")
    d.circle((0, 0.7), 0.15, color="ink", width=0.8, fill=tint("muted", 0.7))
    fbd(d, (0, 0.7), [((0, -0.8), r"\mathbf{F}_g", "right")], dot=0.0)
    d.label((0.25, 0.85), r"v = 0", pos="right")
    d.view(-0.8, 1.0, -1.3, 1.1)
    d.caption = "top of a throw"
