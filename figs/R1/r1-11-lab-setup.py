"""R1, Chapter 11, fig:emr-lab-setup and lab:emr-coil. The set-up of the lab, as a diagram, not to scale.

(a) The two runs, each at its start. A plastic tube with its front end marked by tape, a coil of 300 turns halfway
along it (drawn wider than its band of 5 mm), and a cylinder magnet glued to the end of a wooden dowel, north pole at
the tip, 3 cm inside the front. In run A the tube is taped down and the dowel is pushed; in run B the plain end of the
dowel is taped down and the tube is pushed toward it. (b) The circuit: two resistors of 10 kilohm from 5V to GND
hold the end E of the coil at about 2.5 V, with 100 nF to GND; the end S goes to A0 through 1 kilohm.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Two panels, one above the other. The first shows the two runs, each as a plastic tube lying flat with a coil "
       "wound round its middle and a strip of tape marking its front end on the left. A wooden dowel enters the front "
       "end, and a magnet on its tip, north pole first, sits just inside the tube. In run A the tube is taped down and "
       "an arrow pushes the dowel to the right. In run B the left end of the dowel is taped down and an arrow pushes "
       "the tube to the left. The second panel shows the circuit. The end S of the coil goes through a resistor of "
       "1 kilohm to the input A0 of the board. The end E goes to the middle of two resistors of 10 kilohm in series "
       "from the pin 5V to GND, at about 2.5 volts, with a capacitor of 100 nanofarad from there to GND.")

K = 0.13                          # units of the drawing per cm along the tube
X_FRONT = 2.4                     # the front end of the tube
X_TIP = X_FRONT + 3 * K           # the tip of the magnet, 3 cm inside
X_COIL = X_FRONT + 10 * K         # the middle of the coil, halfway along the tube
X_END = X_FRONT + 20 * K
X_DOWEL = 0.75                    # the plain end of the dowel (the dowel is drawn shorter than 30 cm)
R_TUBE, R_DOWEL = 0.8 * K, 0.5 * K
Y_A, Y_B = 1.3, 0.4
assert abs(X_END - 5.0) < 1e-9


def rect(c, x0, y0, x1, y1, fill, color="ink"):
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    if color is None:
        c.polygon(pts, color=None, fill=fill)
    else:
        c.polygon(pts, color=color, width=ph.PART, fill=fill)


def run(c, y, labels):
    """The tube, the coil, the dowel and the magnet at the start of a run, along the height y."""
    rect(c, X_FRONT, y - R_TUBE, X_END, y + R_TUBE, tint("muted", 0.92), color=None)
    rect(c, X_DOWEL, y - R_DOWEL, X_TIP - K, y + R_DOWEL, tint("muted", 0.6))
    rect(c, X_TIP - K, y - R_DOWEL, X_TIP, y + R_DOWEL, "ink")
    c.text((X_TIP, y), "N", pos="right", gap=2)
    for s in (-1, 1):
        c.segment((X_FRONT, y + s * R_TUBE), (X_END, y + s * R_TUBE), color="ink", width=ph.PART)
    c.segment((X_END, y - R_TUBE), (X_END, y + R_TUBE), color="ink", width=ph.PART)
    rect(c, X_FRONT, y - R_TUBE - 0.02, X_FRONT + 0.1, y + R_TUBE + 0.02, tint("accent", 0.55))
    rect(c, X_COIL - 0.1, y - 0.2, X_COIL + 0.1, y + 0.2, tint("accent", 0.8))
    for k in range(1, 5):
        x = X_COIL - 0.1 + 0.04 * k
        c.segment((x, y - 0.2), (x, y + 0.2), color="accent", width=style.CONSTR)
    if labels:
        c.text((X_FRONT + 0.05, y + R_TUBE + 0.02), "front", pos="above", gap=3)
        c.text((X_COIL, y + 0.2), "coil, 300 turns", pos="above", gap=3)
        c.text((X_TIP - K / 2, y - R_TUBE), "magnet", pos="below", gap=3)
        c.text((4.25, y - R_TUBE), "tube", pos="below", gap=3)
        c.text((1.5, y - R_DOWEL), "dowel", pos="below", gap=3)


def tape(c, x, y, h):
    """A strip of tape across a body, holding it to the table."""
    rect(c, x - 0.1, y - h, x + 0.1, y + h, tint("muted", 0.8))
    c.text((x, y + h), "taped", pos="above", gap=3)


def resistor(c, p, q, horizontal=False):
    """A resistor as a white box between p and q."""
    (x0, y0), (x1, y1) = p, q
    d = 0.06
    if horizontal:
        rect(c, x0, y0 - d, x1, y1 + d, "white")
    else:
        rect(c, x0 - d, y0, x1 + d, y1, "white")


@figure("r1-11-lab-setup", size=(FULL, 3.9), panels=2, cols=1, alt=ALT)
def lab_setup(a, b):
    for c in (a, b):
        c.view(-0.05, 5.4, -0.12, 1.78)
    # (a) the two runs
    for y, name in ((Y_A, "run A"), (Y_B, "run B")):
        a.text((0.0, y), name, pos="right", gap=0)
        run(a, y, labels=(y == Y_A))
    tape(a, 4.7, Y_A, R_TUBE + 0.05)
    a.arrow((1.1, Y_A + 0.22), (1.8, Y_A + 0.22), color="ink", width=style.VECTOR)
    a.text((1.45, Y_A + 0.22), "push", pos="above", gap=4)
    tape(a, 0.95, Y_B, R_DOWEL + 0.05)
    a.arrow((4.9, Y_B + 0.3), (4.2, Y_B + 0.3), color="ink", width=style.VECTOR)
    a.text((4.55, Y_B + 0.3), "push", pos="above", gap=4)
    a.caption = "the two runs"
    # (b) the circuit; the coil as four loops between S (top) and E (bottom)
    xc, ys, ye = 0.8, 1.5, 0.6
    pts = []
    n = 4
    h = (ys - ye) / n
    for k in range(n):
        for j in range(25):
            t = math.pi * j / 24
            pts.append((xc - 0.5 * h * math.sin(t), ys - k * h - 0.5 * h * (1 - math.cos(t))))
    b.path(pts, color="accent", width=style.VECTOR)
    b.text((xc - 0.5 * h, (ys + ye) / 2), "coil", pos="left", gap=4)
    b.text((xc, ys), "S", pos="above", gap=3)
    b.text((xc, ye), "E", pos="below", gap=3)
    # the board
    bx = 4.2
    b.rounded_rect(bx, -0.05, 5.3, 1.7, 0.06, color="ink", width=ph.PART, fill="white")
    b.text((4.95, 0.82), "Uno", pos="center")
    pins = {"A0": 1.5, "5V": 1.1, "GND": 0.05}
    for name, y in pins.items():
        b.point((bx, y), r=1.6)
        b.text((bx, y), name, pos="right", gap=3)
    # S through 1 kilohm to A0
    b.segment((xc, ys), (1.6, ys), color="ink", width=style.VECTOR)
    resistor(b, (1.6, ys), (2.1, ys), horizontal=True)
    b.label((1.85, ys + 0.06), r"1\ \mathrm{k}\Omega", pos="above", gap=3)
    b.segment((2.1, ys), (bx, ys), color="ink", width=style.VECTOR)
    # the divider from 5V to GND, with the capacitor
    xd, xm, ym = 2.9, 3.5, 0.6
    b.path([(bx, 1.1), (xd, 1.1), (xd, 1.0)], color="ink", width=style.VECTOR)
    resistor(b, (xd, 1.0), (xd, 0.75))
    b.segment((xd, 0.75), (xd, 0.45), color="ink", width=style.VECTOR)
    resistor(b, (xd, 0.45), (xd, 0.2))
    b.path([(xd, 0.2), (xd, 0.05), (bx, 0.05)], color="ink", width=style.VECTOR)
    b.label((xd - 0.06, 0.875), r"10\ \mathrm{k}\Omega", pos="left", gap=3)
    b.label((xd - 0.06, 0.325), r"10\ \mathrm{k}\Omega", pos="left", gap=3)
    b.path([(xd, ym), (xm, ym), (xm, 0.35)], color="ink", width=style.VECTOR)
    b.segment((xm - 0.12, 0.35), (xm + 0.12, 0.35), color="ink", width=style.VECTOR)
    b.segment((xm - 0.12, 0.29), (xm + 0.12, 0.29), color="ink", width=style.VECTOR)
    b.segment((xm, 0.29), (xm, 0.05), color="ink", width=style.VECTOR)
    b.label((xm + 0.12, 0.32), r"100\ \mathrm{nF}", pos="right", gap=3)
    for p in ((xd, ym), (xm, 0.05)):
        b.point(p, r=1.6)
    # E to the middle of the divider
    b.segment((xc, ye), (xd, ym), color="ink", width=style.VECTOR)
    b.label(((xd + xm) / 2 + 0.02, ym), r"2.5\ \mathrm{V}", pos="above", gap=3)
    b.caption = "the circuit"
