"""E3, Chapter 4, fig:opi-predict. A small telescope drawn twice, not to scale, with a far house on the left and the
eye on the right: (a) the usual way round, the eyepiece at the eye; (b) turned round, the objective at the eye. No
rays are drawn, so the figure does not give away the answer to the question that it goes with.
"""

from _e3_04 import TEL_FE10, TEL_FO, W, eye, lens
from phb.figlib import figure, style

assert (TEL_FO, TEL_FE10) == (900, 10)

X0, X1 = 0.0, 8.0            # the main tube
R_TUBE = 0.62
X2, R_DRAW = 9.4, 0.3        # the draw tube that holds the eyepiece
S_EYE = 0.05                 # drawing units per mm of the eye

ALT = ("A small telescope drawn twice, not to scale, with a far house on the left and an eye on the right. In (a) the "
       "wide objective faces the house and the eye looks into the small eyepiece. In (b) the telescope is turned "
       "round: the eyepiece faces the house and the eye looks in through the objective.")


def _house(c, x, y, w=1.5, h=1.0):
    body = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    roof = [(x - 0.15, y + h), (x + w + 0.15, y + h), (x + w / 2, y + h + 0.65)]
    c.region(body, color="muted", k=0.75)
    c.polygon(body, color="ink", width=style.VECTOR)
    c.region(roof, color="muted", k=0.45)
    c.polygon(roof, color="ink", width=style.VECTOR)
    door = [(x + 0.6, y), (x + 0.9, y), (x + 0.9, y + 0.5), (x + 0.6, y + 0.5)]
    c.polygon(door, color="ink", width=style.CTRL)
    c.segment((x - 0.6, y), (x + w + 0.6, y), color="ink", width=style.VECTOR)


def _scope(c, flip):
    """The tube with the objective at the left (flip=False), or turned round so that it is at the right."""
    def X(x):
        return X0 + X2 - x if flip else x

    for sg in (1, -1):
        c.segment((X(X0), sg * R_TUBE), (X(X1), sg * R_TUBE), color="ink", width=style.CURVE)
        c.segment((X(X1), sg * R_DRAW), (X(X2), sg * R_DRAW), color="ink", width=style.CURVE)
    c.segment((X(X1), R_TUBE), (X(X1), R_DRAW), color="ink", width=style.CURVE)
    c.segment((X(X1), -R_TUBE), (X(X1), -R_DRAW), color="ink", width=style.CURVE)
    lens(c, X(X0 + 0.12), R_TUBE - 0.04, bulge=0.1)
    lens(c, X(X2 - 0.08), R_DRAW - 0.03, bulge=0.07)
    c.text((X(X0 + 0.12), R_TUBE + 0.1), "objective", pos="above")
    c.text((X(X2 - 0.08), R_TUBE + 0.1), "eyepiece", pos="above")


def _panel(c, flip):
    _house(c, -5.2, -0.75)
    _scope(c, flip)
    eye(c, X2 + 0.45, 0.0, S_EYE)


@figure("e3-04-predict", size=(W(0.75), 2.3), panels=2, cols=1, alt=ALT)
def predict(a, b):
    _panel(a, False)
    a.caption = "the usual way"
    _panel(b, True)
    b.caption = "turned round"
