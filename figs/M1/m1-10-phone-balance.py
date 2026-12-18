"""M1, Chapter 10, fig:phone-balance. A phone, seen from the side, rests on the edge of a pencil. (a) The edge is
straight below the centre of gravity G: the contact force and the weight act on one vertical line and have no torque
about the edge. (b) The edge is a distance d to the left of G: the weight has the lever arm d and the torque Mgd, which
turns the phone clockwise, toward G. The phone is 15 cm long; d is 1.5 cm; the arrows have equal lengths."""

from _m1_10 import NORMAL, WEIGHT, add, cg_mark, dim, force, polar

from phb.figlib import FULL, figure, style, tint

LEN, TH = 1.5, 0.09        # the phone, in units of the drawing (10 units for each metre)
R = 0.07                   # the radius of the pencil
D = 0.15                   # 1.5 cm
GX = 0.68                  # G is 6.8 cm from the left end, a little left of the middle
F = 0.55                   # the length of each force arrow

ALT = ("Two side views of a phone resting on a pencil, seen end on as a small circle. (a) The pencil is straight "
       "below the centre of gravity G. An arrow F_N points up from the pencil and an arrow M g points down from G, "
       "on the same vertical line. (b) The pencil is a distance d to the left of G. The two arrows are now on "
       "parallel lines a distance d apart, and a curved arrow shows the phone turning clockwise.")


def phone(c, x0):
    y0 = 2 * R
    c.polygon([(x0, y0), (x0 + LEN, y0), (x0 + LEN, y0 + TH), (x0, y0 + TH)], fill=tint("ink", 0.8), color="ink",
              width=style.VECTOR)
    return (x0 + GX, y0 + TH / 2)


def pencil(c, x):
    c.circle((x, R), R, color="ink", width=style.VECTOR, fill=tint("ink", 0.92))
    c.segment((x - 0.5, 0.0), (x + 0.5, 0.0), color="muted", width=style.CONSTR)


@figure("m1-10-phone-balance", size=(FULL, 2.0), alt=ALT)
def balance(c):
    # (a) balanced
    g = phone(c, 0.0)
    pencil(c, g[0])
    force(c, (g[0], 2 * R + TH), (0, F), "\\mathbf{F}_N", color=NORMAL, pos="right")
    force(c, g, (0, -F - 2 * R), "M\\mathbf{g}", color=WEIGHT, pos="right")
    cg_mark(c, g, r=0.035)
    c.label(g, "G", pos="above left", gap=4)
    c.text((LEN / 2, -0.75), "(a)", pos="center")
    # (b) the edge is d to the left of G
    x0 = LEN + 1.0
    g = phone(c, x0)
    e = g[0] - D
    pencil(c, e)
    force(c, (e, 2 * R + TH), (0, F), "\\mathbf{F}_N", color=NORMAL, pos="left")
    force(c, g, (0, -F - 2 * R), "M\\mathbf{g}", color=WEIGHT, pos="right")
    cg_mark(c, g, r=0.035)
    c.label(g, "G", pos="above right", gap=4)
    dim(c, (e, -0.45), (g[0], -0.45), "d", off=(0, 0), pos="below")
    c.segment((e, -0.02), (e, -0.5), color="muted", width=style.CONSTR, dash="dotted")
    # the phone turns clockwise about the edge
    ctr = (e, 2 * R)
    c.arc(ctr, 0.62, 20, 60, color="mutedtext", width=style.VECTOR, arrow="<-")
    c.label(add(ctr, polar(0.62, 40)), "Mgd", pos="above right")
    c.text((x0 + LEN / 2, -0.75), "(b)", pos="center")
