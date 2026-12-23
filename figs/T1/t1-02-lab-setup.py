"""T1, Chapter 2, fig:gas-lab-setup. The syringe of lab:gas-syringe-count, not to scale.

A syringe of 60 mL lies along the bottom left: the barrel with its scale, the air in it (series1 tint, V_s), the
plunger with its black seal and its rod to the left. Its tip on the right joins a short tube that rises and goes
down into a small bottle through its lid. Inside the bottle a BMP280 board hangs from its cable, which leaves
through the lid, sealed with epoxy, to an Arduino. The air of the bottle and the tube (the same tint) is V_d.
"""

from phb.figlib import WIDE, figure, style, tint

AIR = tint("series1", 0.8)
Y0, Y1 = 0.3, 0.8                    # the walls of the barrel
B0, B1, SEAL = 0.7, 2.1, 1.5         # the open end and the tip end of the barrel, and the face of the seal
Q0, Q1, QT, LID = 2.55, 3.55, 1.25, 0.1   # the bottle: its sides, its top and its lid
TUBE = [(2.1, 0.55), (2.4, 0.55), (2.4, 1.6), (2.8, 1.6), (2.8, QT)]
CX = 3.2                             # the cable of the sensor
ARD = (3.6, 1.6, 4.2, 2.1)           # the Arduino

ALT = ("A sketch. A plastic syringe lies on its side, with its plunger pulled part way out on the left. Its tip on "
       "the right is joined by a short tube to the lid of a small bottle. Inside the bottle a small pressure sensor "
       "board hangs from a cable, which passes through the sealed lid to an Arduino board. The air in the syringe is "
       "marked V s, and the air in the tube and the bottle V d.")


@figure("t1-02-lab-setup", size=(WIDE, 2.3), alt=ALT)
def lab_setup(c):
    # the tube, drawn as a wide dark line with the air inside
    c.path(TUBE, color="ink", width=7.0)
    c.path(TUBE, color=AIR, width=4.5)
    # the air in the syringe, the barrel and its scale
    c.polygon([(SEAL, Y0), (B1, Y0), (B1, Y1), (SEAL, Y1)], fill=AIR, color=AIR, width=style.CTRL)
    c.path([(B0, Y1), (B1, Y1), (B1, 0.6)], color="ink", width=style.VECTOR)
    c.path([(B1, 0.5), (B1, Y0), (B0, Y0)], color="ink", width=style.VECTOR)
    c.path([(B0, Y0 - 0.12), (B0, Y1 + 0.12)], color="ink", width=style.VECTOR)
    for i in range(7):
        x = 0.85 + 0.2 * i
        c.path([(x, Y1), (x, Y1 - 0.08)], color="ink", width=style.CTRL)
    # the plunger: the seal and the rod
    c.polygon([(SEAL - 0.1, Y0), (SEAL, Y0), (SEAL, Y1), (SEAL - 0.1, Y1)], fill="ink", color="ink",
              width=style.CTRL)
    c.polygon([(0.1, 0.5), (SEAL - 0.1, 0.5), (SEAL - 0.1, 0.6), (0.1, 0.6)], fill=tint("muted", 0.7),
              color="ink", width=style.CTRL)
    c.path([(0.1, Y0 - 0.02), (0.1, Y1 + 0.02)], color="ink", width=style.VECTOR)
    c.label(((SEAL + B1) / 2, (Y0 + Y1) / 2), r"V_\mathrm{s}")
    c.text(((B0 + B1) / 2, Y0), "syringe", pos="below", gap=4)
    # the bottle with its air, the lid and the sensor
    c.rounded_rect(Q0, 0.0, Q1, QT, 0.08, color="ink", width=style.VECTOR, fill=AIR)
    c.polygon([(Q0 - 0.03, QT), (Q1 + 0.03, QT), (Q1 + 0.03, QT + LID), (Q0 - 0.03, QT + LID)],
              fill=tint("muted", 0.5), color="ink", width=style.CTRL)
    c.path([(CX, QT + LID), (CX, 0.75)], color="ink", width=style.CTRL)
    c.polygon([(CX - 0.12, 0.5), (CX + 0.12, 0.5), (CX + 0.12, 0.75), (CX - 0.12, 0.75)], fill="white",
              color="ink", width=style.VECTOR)
    c.text((CX, 0.5), "BMP280", pos="below", gap=3)
    c.label((2.8, 0.6), r"V_\mathrm{d}")
    c.text(((Q0 + Q1) / 2, 0.0), "bottle", pos="below", gap=3)
    # the cable to the Arduino
    c.path([(CX, QT + LID), (CX, 1.85), (ARD[0], 1.85)], color="ink", width=style.CTRL)
    c.rounded_rect(*ARD, 0.05, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    c.text(((ARD[0] + ARD[2]) / 2, (ARD[1] + ARD[3]) / 2), "Arduino")
