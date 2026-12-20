"""M1, Chapter 10, fig:cantilever and ex:diving-board. (a) A uniform diving board (4.0 m, 30 kg) with a bolt at its back
end and a support 1.2 m in front of it, and a diver of 60 kg at the front end. The forces to scale: the bolt pulls down
with 1.57 kN, the support pushes up with 2.45 kN, the weights are 0.29 kN and 0.59 kN. (b) A light beam built into a
wall, 1.8 m out and 0.6 m in, with a load W at its end: the wall pushes up with 4W at its face and down with 3W at the
inner end, from the torques about the face and the sum of the forces."""

from _m1_10 import BODY, G, NORMAL, SUPPORT, WEIGHT, beam, cg_mark, dim, force, ground, person

from phb.figlib import FULL, figure, style, tint

LB, MB, MD, XS = 4.0, 30.0, 60.0, 1.2
FBOLT = (MD * (LB - XS) + MB * (LB / 2 - XS)) * G / XS
FSUP = FBOLT + (MB + MD) * G
assert abs(FBOLT - 1569.6) < 0.05 and abs(FSUP - 2452.5) < 0.05
OUT, IN = 1.8, 0.6
DOWN = OUT / IN            # the push at the inner end, in units of W
UP = DOWN + 1.0            # the push at the face
assert abs(DOWN - 3.0) < 1e-12 and abs(UP - 4.0) < 1e-12
S = 0.62      # units of the drawing for each metre in (a)
K = 0.00042   # units of the drawing for each newton in (a)

ALT = ("(a) A diving board on a low platform, held by a bolt at its back end and resting on a support 1.2 metres in "
       "front of the bolt. A diver stands at the front end. A long arrow points up at the support, a shorter arrow "
       "points down at the bolt, and two short arrows down show the weight of the board at its middle and the weight "
       "of the diver. (b) A beam sticks out of a wall, with a load W hanging from its end. Inside the wall, an arrow "
       "4W points up on the beam at the face of the wall, and an arrow 3W points down on the inner end of the beam.")


@figure("m1-10-cantilever", size=(FULL, 2.4), alt=ALT)
def cantilever(c):
    x1, xs = LB * S, XS * S
    y = 0.55
    c.polygon([(-0.3, 0.0), (xs + 0.15, 0.0), (xs + 0.15, y - 0.18), (-0.3, y - 0.18)], fill=tint("ink", 0.9),
              color="ink", width=style.VECTOR)
    ground(c, -0.4, x1 + 0.2, 0.0, step=0.2, depth=0.06)
    c.polygon([(xs - 0.07, y - 0.18), (xs + 0.07, y - 0.18), (xs, y - 0.07)], fill=tint("ink", 0.6), color="ink",
              width=style.VECTOR)
    c.segment((0.05, y - 0.18), (0.05, y - 0.07), color="ink", width=style.CURVE)
    beam(c, 0.0, x1, y, h=0.07, fill=BODY)
    person(c, (x1 - 0.1, y), h=0.6)
    force(c, (0.05, y - 0.07), (0, -K * FBOLT), "1.57\\,\\mathrm{kN}", color=SUPPORT, pos="left")
    force(c, (xs, y), (0, K * FSUP), "2.45\\,\\mathrm{kN}", color=NORMAL, pos="right")
    force(c, (x1 / 2, y - 0.035), (0, -K * MB * G), "0.29\\,\\mathrm{kN}", color=WEIGHT, pos="right")
    force(c, (x1 - 0.1, y - 0.07), (0, -K * MD * G), "0.59\\,\\mathrm{kN}", color=WEIGHT, pos="right")
    cg_mark(c, (x1 / 2, y - 0.035), r=0.035)
    dim(c, (0.05, -0.0), (xs, 0.0), "1.2\\,\\mathrm{m}", off=(0, -0.55), pos="below")
    c.text((x1 / 2, -1.05), "(a)", pos="center")
    # (b) the beam built into the wall
    k, s = 0.11, 0.75          # units of the drawing for each W, and for each metre
    xw = x1 + 1.5              # the face of the wall
    yb = 0.45
    c.polygon([(xw - IN * s - 0.25, -0.5), (xw, -0.5), (xw, 1.4), (xw - IN * s - 0.25, 1.4)],
              fill=tint("ink", 0.9), color="ink", width=style.VECTOR)
    beam(c, xw - IN * s, xw + OUT * s, yb, h=0.1, fill=BODY)
    force(c, (xw - 0.02, yb - 0.1 - k * UP), (0, k * UP), "4W", color=NORMAL, pos="left", at=0.0)
    force(c, (xw - IN * s + 0.02, yb + k * DOWN), (0, -k * DOWN), "3W", color=NORMAL, pos="right", at=0.0)
    xe = xw + OUT * s - 0.05
    c.segment((xe, yb - 0.1), (xe, yb - 0.3), color="ink", width=style.CTRL)
    c.polygon([(xe - 0.1, yb - 0.3), (xe + 0.1, yb - 0.3), (xe + 0.1, yb - 0.5), (xe - 0.1, yb - 0.5)],
              fill=tint("ink", 0.7), color="ink", width=style.VECTOR)
    force(c, (xe, yb - 0.5), (0, -k), "W", color=WEIGHT, pos="right")
    c.text((xw + 0.3, -1.05), "(b)", pos="center")
