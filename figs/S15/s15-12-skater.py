"""S15, Chapter 12, fig:amo-skater (sec:amo-spin-energy, ex:amo-skater-energy), the still of the moving figure
amo-skater. The skater of ex:amo-skater seen from above, (a) with the arms out and (b) with the arms in: the
shoulders, the head with the axis at its centre, the arms and the hands (TOP_* of _s15_12b.py, rough sizes in
metres), and a curved arrow for the counterclockwise turn. Under each drawing, four horizontal bars, one colour for
each quantity and the same scale in both panels: I (3.5 and 1.0 kg m^2), omega (6.28 and 22.0 rad/s), L (22.0 and
22.0 kg m^2/s) and K_rot (69.1 and 242 J) (BAR_* of _s15_12b.py). These are the start numbers of amo-skater.
"""

import math

from _s15_12b import BAR_LEN, BAR_ROWS, BAR_TXT, TOP_HAND_OUT, TOP_HEAD, TOP_SHOULDER

from phb.figlib import figure, style

S = 0.85                      # units of the drawing for each metre of the body
CY = 0.42                     # the centre of the body in the drawing
X0 = -0.66                    # the left end of the bars
BH = 0.16                     # the height of a bar
ROW_Y = {"I": -0.22, "w": -0.50, "L": -0.78, "K": -1.06}
ROW_SYM = {"I": "I", "w": r"\omega", "L": "L", "K": r"K_\text{rot}"}
ROW_UNIT = {"I": r"\mathrm{kg\,m^2}", "w": r"\mathrm{rad/s}", "L": r"\mathrm{kg\,m^2/s}", "K": r"\mathrm{J}"}
ROW_COL = {"I": "series1", "w": "series2", "L": "series4", "K": "series3"}
assert max(max(a, b) * BAR_LEN[k] for k, a, b in BAR_ROWS) < 1.1

ALT = ("Two panels, each with a skater seen from above and four bars under the drawing. The skater is an oval for "
       "the shoulders with a round head in the middle, where a dot marks the axis. A curved arrow above the body "
       "turns counterclockwise. (a) Arms out: the arms reach straight out to the sides. (b) Arms in: the arms are "
       "bent, and the hands are in front of the chest. The bars, from top to bottom, are I, omega, L and K rot. "
       "With the arms out they read 3.5 kg m squared, 6.28 rad/s, 22.0 kg m squared per s and 69.1 J. With the "
       "arms in they read 1.0 kg m squared, 22.0 rad/s, 22.0 kg m squared per s and 242 J. The bar of I gets "
       "shorter, the bars of omega and K rot get longer, and the bar of L keeps its length.")


def body(c, arms):
    """The skater from above, the axis at (0, CY), the front toward +y."""
    t = [math.radians(a) for a in range(0, 360, 6)]
    c.path([(0.21 * S * math.cos(a), CY + 0.11 * S * math.sin(a)) for a in t], color="ink", width=style.VECTOR,
           closed=True, smooth=True, fill="light")
    for s in (-1, 1):
        sh = (s * TOP_SHOULDER * S, CY)
        if arms == "out":
            hand = (s * TOP_HAND_OUT * S, CY)
            c.segment(sh, hand, color="ink", width=1.4)
        else:
            elbow = (s * 0.27 * S, CY + 0.15 * S)
            hand = (s * 0.06 * S, CY + 0.21 * S)
            c.path([sh, elbow, hand], color="ink", width=1.4)
        c.circle(hand, 0.035 * S, color="ink", width=style.CTRL, fill="white")
    c.circle((0.0, CY), TOP_HEAD * S, color="ink", width=style.VECTOR, fill="white")
    c.point((0.0, CY), r=1.1)
    c.arc((0.0, CY), 0.6, 40, 140, arrow="->", color="ink", width=style.VECTOR)


def bars(c, which):
    for k, a, b in BAR_ROWS:
        v = (a, b)[which]
        y = ROW_Y[k]
        x1 = X0 + v * BAR_LEN[k]
        col = ROW_COL[k]
        c.path([(X0, y - BH / 2), (x1, y - BH / 2), (x1, y + BH / 2), (X0, y + BH / 2)], color=col,
               width=style.CTRL, closed=True, fill=f"{col}!35")
        c.label((X0 - 0.03, y), ROW_SYM[k], pos="left", gap=3)
        c.label((x1, y), BAR_TXT[k][which] + r"\," + ROW_UNIT[k], pos="right", gap=3)


def panel(c, arms):
    c.view(-1.18, 1.18, -1.22, 1.08)
    body(c, arms)
    bars(c, 0 if arms == "out" else 1)


@figure("s15-12-skater", size=(4.6, 2.5), panels=2, share=False, alt=ALT)
def skater_still(a, b):
    a.caption = "arms out"
    b.caption = "arms in"
    panel(a, "out")
    panel(b, "in")
