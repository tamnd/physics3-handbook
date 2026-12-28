"""Q1, Chapter 13, fig:sch-lab-setup. The set-up of the carrot lab, seen from the side and not to scale: light from a
window falls on an upright sheet of white paper; the light of the paper passes through the middle of a glass of oil
into the slit of the spectrometer box of Chapter 1. The inset shows the jar of grated carrot in oil standing in a
bowl of hot tap water.
"""

from phb.figlib import FULL, figure, style

ALT = ("A drawing seen from the side. On the left a sheet of white paper stands upright, lit by rays from a window "
       "further left. In the middle a glass of oil stands on the table. On the right the box of the spectrometer "
       "points its slit at the glass. A dashed line runs from the paper through the middle of the glass to the slit. "
       "Above, a small inset shows a jar with grated carrot in oil standing in a bowl of water.")

Y = 0.5                                                  # the height of the line of sight


@figure("q1-13-lab-setup", size=(FULL, 2.4), alt=ALT)
def lab_setup(c):
    c.path([(-0.2, 0), (5.0, 0)], color="ink", width=style.VECTOR)
    # the window: a frame with a cross
    c.path([(-0.2, 0.8), (0.05, 0.8), (0.05, 2.0), (-0.2, 2.0)], color="ink", width=style.VECTOR, closed=True,
           fill="light")
    c.path([(-0.2, 1.4), (0.05, 1.4)], color="ink", width=style.CTRL)
    c.text((-0.075, 2.0), "window", pos="above", size="footnotesize")
    for y0, y1 in ((1.85, 1.05), (1.55, 0.75), (1.25, 0.45)):
        c.arrow((0.1, y0), (1.0, y1), color="muted", width=style.CTRL)
    # the paper
    c.path([(1.08, 0), (1.12, 0), (1.12, 1.3), (1.08, 1.3)], color="ink", width=style.VECTOR, closed=True,
           fill="white")
    c.text((1.1, 1.3), "white paper", pos="above", size="footnotesize")
    # the glass of oil
    c.path([(2.25, 0.85), (2.3, 0), (2.8, 0), (2.85, 0.85)], color=None, closed=True, fill="light")
    c.path([(2.2, 1.0), (2.3, 0), (2.8, 0), (2.9, 1.0)], color="ink", width=style.VECTOR)
    c.text((2.55, 0.0), "glass of oil", pos="below", size="footnotesize")
    # the spectrometer box with its slit facing the glass
    c.path([(3.9, Y + 0.04), (3.9, 0.9), (4.9, 0.9), (4.9, 0.1), (3.9, 0.1), (3.9, Y - 0.04)], color="ink",
           width=style.VECTOR)
    c.path([(3.9, 0.1), (4.9, 0.1), (4.9, 0), (3.9, 0)], color="ink", width=style.CTRL, closed=True, fill="light")
    c.text((4.4, 0.9), "spectrometer", pos="above", size="footnotesize")
    c.text((3.9, Y + 0.04), "slit", pos="above left", size="footnotesize")
    # the line of sight
    c.path([(1.12, Y), (3.9, Y)], color="accent", width=style.CTRL, dash="dashed")
    # the inset: a jar of carrot in oil in a bowl of hot water
    c.path([(2.0, 1.4), (4.7, 1.4), (4.7, 2.45), (2.0, 2.45)], color="muted", width=style.CTRL, closed=True)
    c.path([(2.35, 1.95), (2.45, 1.55), (3.15, 1.55), (3.25, 1.95)], color=None, closed=True, fill="light")
    c.path([(2.25, 2.1), (2.45, 1.55), (3.15, 1.55), (3.35, 2.1)], color="ink", width=style.VECTOR)
    c.path([(2.6, 1.6), (2.6, 2.05), (3.0, 2.05), (3.0, 1.6)], color=None, closed=True, fill="accent!20")
    c.path([(2.6, 1.6), (2.6, 2.15), (3.0, 2.15), (3.0, 1.6)], color="ink", width=style.VECTOR, closed=True)
    c.path([(2.6, 2.15), (2.6, 2.22), (3.0, 2.22), (3.0, 2.15)], color="ink", width=style.VECTOR, closed=True,
           fill="ink")
    for k in range(7):
        x = 2.64 + 0.05 * k
        c.path([(x, 1.63 + 0.02 * (k % 3)), (x + 0.04, 1.72 + 0.03 * (k % 2))], color="accent", width=1.2)
    c.path([(2.9, 1.9), (3.5, 2.2)], color="ink", width=style.CONSTR)
    c.text((3.5, 2.2), "carrot in oil", pos="right", size="footnotesize")
    c.path([(3.1, 1.7), (3.5, 1.65)], color="ink", width=style.CONSTR)
    c.text((3.5, 1.65), "hot water", pos="right", size="footnotesize")
