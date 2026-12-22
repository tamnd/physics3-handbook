"""B1, Chapter 3, fig:bnc-exr-bat, exr:bnc-model-bat. A model bat of length 0.84 m: a uniform rod of 0.60 kg with a
point mass of 0.30 kg at 0.70 m from the knob (the dot), held by a hand at 0.15 m from the knob. Drawn to scale in
metres along the bat; the thickness is not to scale. The marks are the centre of mass, at 0.5133 m from the knob,
and the centre of percussion for this hand, q_c = I_P / (M d) = 0.5192 m from the hand, 0.6692 m from the knob and
0.171 m from the end of the barrel, with I_P = 0.16977 kg m^2 about the hand and d = 0.3633 m the distance from the
hand to the centre of mass (eq:bnc-percussion). The scale below gives the distance x from the knob; dotted lines
take the marks down to it."""

from phb.figlib import figure, tint

L, MR, MP, XP, XH = 0.84, 0.60, 0.30, 0.70, 0.15
M = MR + MP
XCM = (MR * L / 2 + MP * XP) / M
IP = MR * L * L / 12 + MR * (L / 2 - XH) ** 2 + MP * (XP - XH) ** 2
D = XCM - XH
QC = IP / (M * D)
XC = XH + QC
assert round(XCM, 4) == 0.5133 and round(IP, 5) == 0.16977 and round(QC, 4) == 0.5192
assert round(XC, 4) == 0.6692 and round(L - XC, 3) == 0.171

YS = -0.16                                  # the height of the scale
ALT = ("A long thin bar, the bat, with the word knob at its left end. A rounded box around the bar near the left end "
       "is labelled hand. A black dot sits on the bar near the right end. Two coloured lines rise above the bar, "
       "labelled centre of mass and, further right, centre of percussion. Dotted lines take them down to a scale below "
       "the bar, marked x in metres from 0.0 to 0.8. The hand is near 0.15, the centre of mass a little past 0.5, and "
       "the centre of percussion a little short of 0.7, a little to the left of the dot.")


@figure("b1-03-exr-bat", size=(4.1, 1.5), alt=ALT)
def bat(c):
    c.polygon([(0, -0.02), (L, -0.02), (L, 0.02), (0, 0.02)], fill=tint("muted", 0.8), color="ink", width=0.8)
    c.point((XP, 0), color="ink", r=3.2)
    c.rounded_rect(XH - 0.04, -0.045, XH + 0.04, 0.045, 0.02, color="ink", width=0.8)
    c.text((XH, -0.05), "hand", pos="below")
    c.text((0, 0), "knob", pos="left")
    for x, words, pos in ((XCM, "centre of mass", "above left"), (XC, "centre of percussion", "above right")):
        c.segment((x, 0.025), (x, 0.12), color="accent", width=1.0)
        c.text((x, 0.12), words, pos=pos, color="accent")
        c.segment((x, -0.025), (x, YS), color="ink", width=0.5, dash="dotted")
    c.path([(0, YS), (0.92, YS)], color="ink", width=0.6, arrow="->")
    for k in range(9):
        c.tick((0.1 * k, YS), (0, 1))
        if k % 2 == 0:
            c.label((0.1 * k, YS), f"{0.1 * k:.1f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((0.92, YS), r"x\ (\mathrm{m})", pos="right")
