"""R1, Chapter 10, fig:dop-opening. A lamp of 532 nm in its own frame moves to the right at 0.2c along a line at the
height H = 1.5 above an observer at the origin, in the frame of the observer (eq:dop-angle).

Each dot is a place x on the line from which the lamp sends light that reaches the observer. That light travels from
(x, H) to the origin, at the angle theta to the motion with cos(theta) = -x / sqrt(x^2 + H^2), and arrives with the
wavelength lambda = gamma (1 - beta cos(theta)) 532 nm. The dot has the colour of that wavelength, by the rule of
interactive/bbg-stretch/figure.js.

- The three thin lines: light sent at theta = 30, 90 and 150 degrees, from x = -2.598, 0 and +2.598, which arrives
  at 448.9, 543.0 and 637.0 nm (ex:dop-passing gives 543.0 at 90 degrees).
- The dots at the ends, x = -4.5 and +4.5, send light that arrives at 439.9 and 646.0 nm. Farther out the
  wavelengths would approach gamma (1 - beta) 532 = 434.4 nm and gamma (1 + beta) 532 = 651.6 nm.
"""

import math

from phb.figlib import FULL, figure, style

B = 0.2
G = 1 / math.sqrt(1 - B * B)
L0 = 532.0
H = 1.5
XE = 4.5
RD = 0.085  # the radius of a dot, in the units of the drawing


def received(x):
    """The wavelength in nm of the light that the lamp sends from x and that reaches the observer."""
    return G * (1 - B * (-x / math.hypot(x, H))) * L0


def colour(nm):
    """The hex colour of a wavelength in nm, as rgb(w) of interactive/bbg-stretch/figure.js."""
    r = g = b = 0.0
    if nm < 440:
        r, b = (440 - nm) / 60, 1.0
    elif nm < 490:
        g, b = (nm - 440) / 50, 1.0
    elif nm < 510:
        g, b = 1.0, (510 - nm) / 20
    elif nm < 580:
        r, g = (nm - 510) / 70, 1.0
    elif nm < 645:
        r, g = 1.0, (645 - nm) / 65
    else:
        r = 1.0
    k = [round(205 * min(1.0, max(0.0, v))) for v in (r, g, b)]
    return "#" + "".join(f"{v:02X}" for v in k)


XS = [-XE + 0.25 * i for i in range(37)]
THREE = [-H / math.tan(math.radians(30.0)), 0.0, H / math.tan(math.radians(30.0))]
assert abs(XS[-1] - XE) < 1e-12
assert [round(received(x), 1) for x in THREE] == [448.9, 543.0, 637.0]
assert [round(received(x)) for x in (-XE, XE)] == [440, 646]
assert round(G * (1 - B) * L0, 1) == 434.4 and round(G * (1 + B) * L0, 1) == 651.6

ALT = ("A horizontal row of 37 coloured dots above a single point marked observer. The lamp moves to the right "
       "along the row at 0.2 c, shown by an arrow at the right end. The dots run from violet blue at the left end, "
       "through blue and green, to orange red at the right end. Three thin grey lines run from three dots down to "
       "the observer: one from the left, labelled 449 nm, one from straight above, labelled 543 nm, and one from "
       "the right, labelled 637 nm.")


@figure("r1-10-opening", size=(FULL, 1.9), alt=ALT)
def opening(c):
    c.path([(-XE - 0.3, H), (XE + 0.3, H)], color="muted", width=style.CONSTR)
    for x, nm in zip(THREE, (448.9, 543.0, 637.0), strict=True):
        c.path([(x, H), (0.0, 0.0)], color="muted", width=style.CONSTR)
        c.text((x, H), f"{nm:.0f} nm", pos="above", gap=5)
    # the coloured dots as small filled discs: a path takes a hex fill, a dot does not
    for x in XS:
        disc = [(x + RD * math.cos(2 * math.pi * k / 24), H + RD * math.sin(2 * math.pi * k / 24)) for k in range(24)]
        c.path(disc, color=None, fill=colour(received(x)), closed=True)
    c.path([(XE + 0.45, H), (XE + 1.25, H)], color="ink", width=style.VECTOR, arrow="->")
    c.label((XE + 0.85, H), "0.2c", pos="above", gap=4)
    c.point((0.0, 0.0), color="ink", r=2.4)
    c.text((0.0, 0.0), "observer", pos="below", gap=4)
