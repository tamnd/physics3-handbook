"""E2, Chapter 1, fig:ckt-ladder. An R-2R ladder on 8.0 V and its conductance matrix.

A source of 8.0 V feeds node 1 through 1 kohm; 1 kohm joins node 1 to node 2 and node 2 to node 3. Each node has
2 kohm to the reference node, and node 3 has a second 2 kohm, the end of the ladder. In millisiemens and milliamperes
the node equations are G v = i with G = [[2.5, -1, 0], [-1, 2.5, -1], [0, -1, 2]] and i = (8, 0, 0). The solution is
4.0, 2.0 and 1.0 V: each node voltage is half the one before it.
"""

import numpy as np
from _e2_01 import ground

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

G = np.array([[2.5, -1, 0], [-1, 2.5, -1], [0, -1, 2]])
v = np.linalg.solve(G, [8.0, 0, 0])
assert np.allclose(v, [4.0, 2.0, 1.0]) and np.allclose(G, G.T)

ALT = ("Left, a ladder circuit. A source of 8.0 volts at the left feeds a top wire with three resistors of 1 kilohm "
       "in a row, which join the nodes 1, 2 and 3. From each node a resistor of 2 kilohms goes down to the bottom "
       "wire, the reference node, and node 3 has a second 2 kilohm resistor down. The node voltages are 4.0, 2.0 "
       "and 1.0 volts. Right, the conductance matrix in millisiemens: rows 2.5, minus 1, 0; minus 1, 2.5, minus 1; "
       "0, minus 1, 2.")

MATRIX = (r"\mathsf{G} = \begin{pmatrix} 2.5 & -1 & 0 \\ -1 & 2.5 & -1 \\ 0 & -1 & 2 \end{pmatrix}"
          r"\ \mathrm{mS}")


@figure("e2-01-ladder", size=(FULL, 1.9), alt=ALT)
def ladder(c):
    ph.wire(c, [(0, 0), (0, 0.4)])
    ph.battery(c, (0, 0.4), (0, 1.2), r"8.0\ \mathrm{V}", size=0.12, plate=0.22, side=1)
    ph.wire(c, [(0, 1.2), (0, 1.6)])
    xs = (1.2, 2.4, 3.6)
    x = 0.0
    for k, xn in enumerate(xs):
        ph.resistor(c, (x, 1.6), (xn, 1.6), r"1\ \mathrm{k}\Omega", size=0.6, side=1)
        ph.resistor(c, (xn, 1.6), (xn, 0), r"2\ \mathrm{k}\Omega", size=0.6, side=1)
        ph.junction(c, (xn, 1.6))
        ph.junction(c, (xn, 0))
        c.label((xn, 2.1), rf"{k + 1}:\ {v[k]:.1f}\ \mathrm{{V}}", pos="center", size="footnotesize", color="accent")
        x = xn
    ph.wire(c, [(3.6, 1.6), (4.4, 1.6)])
    ph.resistor(c, (4.4, 1.6), (4.4, 0), r"2\ \mathrm{k}\Omega", size=0.6, side=1)
    ph.wire(c, [(0, 0), (4.4, 0)])
    ground(c, (2.4, 0))
    c.label((5.3, 0.8), MATRIX, pos="right", box=(1.9, 0.7))
