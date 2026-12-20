"""M1, Chapter 10, fig:lever-law. Three levers, each drawn as a bar with its fulcrum, the effort F_1 at the lever arm
d_1 and the load F_2 at the lever arm d_2. (a) A crowbar, d_1 = 1.00 m, d_2 = 0.20 m: the fulcrum is between the forces.
(b) A wheelbarrow, d_1 = 1.30 m, d_2 = 0.40 m, load 60 kg: the load is between the axle and the hands, F_1 = 181 N.
(c) The forearm, d_1 = 4.0 cm, d_2 = 33 cm, load 5.0 kg: the muscle is between the elbow and the load, F_1 = 405 N.
In each panel the lengths are to one scale and the forces to another, and F_1 d_1 = F_2 d_2."""

from _m1_10 import BODY, G, PUSH, TENSION, WEIGHT, add, force, hinge, pin

from phb.figlib import FULL, figure, style

LEVERS = {   # d_1 and d_2 (m), F_2 (N)
    "crowbar": (1.00, 0.20, 1000.0),
    "wheelbarrow": (1.30, 0.40, 60 * G),
    "forearm": (0.040, 0.33, 5.0 * G),
}
F1 = {k: f2 * d2 / d1 for k, (d1, d2, f2) in LEVERS.items()}
assert round(F1["wheelbarrow"]) == 181 and round(F1["forearm"]) == 405 and round(F1["crowbar"]) == 200
BAR = 1.6    # the drawn length of the longer arm of each lever

ALT = ("Three levers side by side. (a) A crowbar: a long bar rests on a small fulcrum near its right end, and the "
       "end lifts a stone. The hand pushes down with F_1 at the distance d_1 to the left of the fulcrum, and the "
       "stone pushes down with the larger F_2 at the short distance d_2 to the right. (b) A wheelbarrow: the axle of "
       "the wheel is the fulcrum at the left, the load F_2 pushes down 0.40 metres from it, and the hands lift up with "
       "F_1 1.30 metres from it. (c) The forearm: the elbow is the fulcrum at the left, the muscle pulls up with a "
       "long arrow F_1 only 4 centimetres from it, and the load in the hand pushes down with a short arrow F_2 33 "
       "centimetres from it.")


def arms(c, f, x1, x2, y, d1, d2):
    """The dimension lines of d_1 and d_2 below the bar, from the fulcrum at f."""
    for x, lab, yy, side in ((x1, "d_1", y - 0.3, "above"), (x2, "d_2", y - 0.5, "below")):
        c.arrow((f, yy), (x, yy), color="mutedtext", width=style.CTRL, both=True)
        c.label(((f + x) / 2, yy), lab, pos=side, color="mutedtext")
        c.segment((x, y - 0.06), (x, yy - 0.04), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((f, y - 0.06), (f, y - 0.54), color="muted", width=style.CONSTR, dash="dotted")


@figure("m1-10-lever-law", size=(FULL, 2.5), alt=ALT)
def levers(c):
    # (a) the crowbar: the fulcrum between the forces
    d1, d2, f2 = LEVERS["crowbar"]
    s, k = BAR / d1, 0.9 / f2
    f = 0.0
    xa, xb = f - d1 * s, f + d2 * s
    c.polygon([(xa, 0.05), (xb, 0.05), (xb, 0.11), (xa, 0.11)], fill=BODY, color="ink", width=style.VECTOR)
    pin(c, (f, 0.05), size=0.16)
    c.polygon([(xb - 0.05, 0.11), (xb + 0.45, 0.11), (xb + 0.5, 0.45), (xb + 0.1, 0.55), (xb - 0.12, 0.35)],
              fill="light", color="ink", width=style.VECTOR)
    force(c, (xa, 0.11 + k * F1["crowbar"]), (0, -k * F1["crowbar"]), "F_1", color=PUSH, pos="left", at=0.0)
    force(c, (xb, 0.11 + k * f2), (0, -k * f2), "F_2", color=WEIGHT, pos="left", at=0.0)
    arms(c, f, xa, xb, 0.05, d1, d2)
    c.text(((xa + xb) / 2, -1.05), "(a) crowbar", pos="center")
    # (b) the wheelbarrow: the load between the axle and the hands
    d1, d2, f2 = LEVERS["wheelbarrow"]
    s, k = BAR / d1, 0.55 / f2
    f = 1.6
    xa, xb = f + d1 * s, f + d2 * s
    c.circle((f, -0.05), 0.12, color="ink", width=style.VECTOR, fill="white")
    hinge(c, (f, -0.05), r=0.025)
    c.polygon([(f, 0.05), (xa, 0.05), (xa, 0.11), (f, 0.11)], fill=BODY, color="ink", width=style.VECTOR)
    c.polygon([(f + 0.1, 0.11), (f + 1.0, 0.11), (f + 1.1, 0.42), (f - 0.05, 0.42)], fill="light", color="ink",
              width=style.VECTOR)
    force(c, (xb, 0.265), (0, -k * f2), "F_2", color=WEIGHT, pos="left")   # the weight of the load, from its centre
    force(c, (xa, 0.11), (0, k * F1["wheelbarrow"]), "F_1", color=PUSH, pos="left")
    arms(c, f, xa, xb, -0.15, d1, d2)
    c.text(((f + xa) / 2, -1.05), "(b) wheelbarrow", pos="center")
    # (c) the forearm: the effort between the elbow and the load
    d1, d2, f2 = LEVERS["forearm"]
    s, k = BAR / d2, 1.1 / F1["forearm"]
    f = 4.15
    xa, xb = f + d1 * s, f + d2 * s
    c.polygon([(f, 0.05), (xb, 0.05), (xb, 0.13), (f, 0.13)], fill=BODY, color="ink", width=style.VECTOR)
    hinge(c, (f, 0.09), r=0.05)
    force(c, (xa, 0.13), (0, k * F1["forearm"]), "F_1", color=TENSION, pos="right")
    force(c, (xb, 0.05), (0, -k * f2), "F_2", color=WEIGHT, pos="right")
    arms(c, f, xa, xb, 0.05, d1, d2)
    c.text(((f + xb) / 2, -1.05), "(c) forearm", pos="center")
    c.text((f - 0.05, 0.03), "elbow", pos="below left", color="mutedtext")
