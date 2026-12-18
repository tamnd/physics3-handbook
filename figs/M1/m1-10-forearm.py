"""M1, Chapter 10, fig:forearm and ex:biceps. The forearm level, the upper arm vertical, a load of 5.0 kg in the hand at
33 cm from the elbow, the biceps pulling straight up at 4.0 cm, and the forearm and hand (1.5 kg) with the centre of
gravity at 17 cm. (a) A sketch of the bones, the muscle and the load. (b) The free-body diagram, with the forces to
scale: F_m = 467 N up, F_e = 403 N down at the elbow, 14.7 N and 49.1 N down."""

from _m1_10 import G, SUPPORT, TENSION, WEIGHT, beam, cg_mark, force, hinge

from phb.figlib import FULL, figure, style, tint

DM, DF, DL = 0.040, 0.17, 0.33          # m from the elbow
MF, ML = 1.5, 5.0                      # kg
FM = (ML * DL + MF * DF) * G / DM
FE = FM - (ML + MF) * G
assert abs(FM - 467.2) < 0.05 and abs(FE - 403.4) < 0.05
assert abs(FE * DM - (ML * G * (DL - DM) + MF * G * (DF - DM))) < 1e-9   # the check about the muscle
assert FM / (ML * G) > 9
S = 6.0       # units of the drawing for each metre
K = 0.0042    # units of the drawing for each newton

ALT = ("(a) A sketch of an arm. The upper arm bone stands vertical, and the forearm bones run level from the elbow to "
       "the hand, which holds a ball. The biceps runs from the shoulder down to the forearm, close to the elbow. (b) "
       "The forearm as a level bar. A long arrow F_m points up 4 centimetres from the elbow. A long arrow F_e points "
       "down at the elbow, nearly as long. A tiny arrow at 17 centimetres is the weight of the forearm, 14.7 "
       "newtons, and a short arrow at 33 centimetres is the weight of the load, 49.1 newtons.")


@figure("m1-10-forearm", size=(FULL, 2.8), alt=ALT)
def forearm(c):
    bone = tint("ink", 0.85)
    e = (0.0, 0.0)
    # (a) the arm
    c.polygon([(-0.09, 0.05), (0.07, 0.05), (0.06, 2.0), (-0.08, 2.0)], fill=bone, color="ink", width=style.VECTOR)
    c.polygon([(-0.06, -0.07), (DL * S, -0.05), (DL * S, 0.05), (-0.06, 0.07)], fill=bone, color="ink",
              width=style.VECTOR)
    hinge(c, e, r=0.07)
    xm = DM * S
    mus = [(0.02, 1.85), (0.2, 1.5), (0.27, 0.9), (0.2, 0.35), (xm, 0.06)]
    back = [(xm, 0.06), (0.1, 0.4), (0.12, 0.9), (0.07, 1.5), (0.02, 1.85)]
    c.path(mus + back[1:], color="ink", width=style.VECTOR, fill=tint(TENSION, 0.6), smooth=True, closed=True)
    c.text((0.32, 0.9), "biceps", pos="right", color="mutedtext")
    c.circle((DL * S, 0.17), 0.13, color="ink", width=style.VECTOR, fill=tint("ink", 0.6))
    c.text((DL * S, 0.38), "5.0 kg", pos="above")
    c.text((-0.1, 1.0), "upper arm", pos="left", color="mutedtext")
    c.text((1.0, -0.12), "forearm", pos="below", color="mutedtext")
    c.text((1.0, -1.0), "(a)", pos="center")
    # (b) the free-body diagram
    x0 = DL * S + 1.0
    y = 0.4
    beam(c, x0, x0 + DL * S, y + 0.05, h=0.1, fill=tint("ink", 0.92))
    hinge(c, (x0, y), r=0.05)
    force(c, (x0 + DM * S, y + 0.05), (0, K * FM), "F_m", color=TENSION, pos="right")
    force(c, (x0, y - 0.05), (0, -K * FE), "F_e", color=SUPPORT, pos="left")
    force(c, (x0 + DF * S, y - 0.05), (0, -K * MF * G), "14.7\\,\\mathrm{N}", color=WEIGHT, pos="below")
    cg_mark(c, (x0 + DF * S, y), r=0.035)
    force(c, (x0 + DL * S, y - 0.05), (0, -K * ML * G), "49.1\\,\\mathrm{N}", color=WEIGHT, pos="below")
    yr = y - 0.75             # a ruler under the bar, in centimetres from the elbow
    c.segment((x0, yr), (x0 + DL * S, yr), color="mutedtext", width=style.CTRL)
    for d, lab in ((DM, "4\\,\\mathrm{cm}"), (DF, "17\\,\\mathrm{cm}"), (DL, "33\\,\\mathrm{cm}")):
        c.tick((x0 + d * S, yr), (0, 1), color="mutedtext")
        c.label((x0 + d * S, yr), lab, pos="below", size="footnotesize", color="mutedtext")
    c.text((x0 + 1.0, -1.0), "(b)", pos="center")
