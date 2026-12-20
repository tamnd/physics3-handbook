"""M2, Chapter 10, fig:dsp-piano-keyboard. The inharmonicity B of plain steel strings against the note, in semitones
from middle C. The line is the summary of young1952 for the plain strings of six pianos: about 1.2 cents for the
second mode of the middle C string (B = 3.5e-4), doubling every eight semitones above it. The dots are B computed
from the wire data of three plain strings of a small grand piano, Table 1 of stulov2008, with Y = 2.0e11 Pa."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_10b import B_STULOV, B_young, SEMI

ALT = ("The inharmonicity B on a logarithmic scale against the note, from the D an octave below middle C to the C "
       "three octaves above it. A straight line, Young's summary of measured pianos, rises from 0.00035 at middle C "
       "and doubles every eight semitones, to about 0.0078 at the top C. Three dots computed from the wire data of a "
       "small grand piano lie close to the line at A4 and A5; the dot at D3, below middle C, is near 0.00027.")

TOP = 36


@figure("m2-10-piano-keyboard", size=(FULL, 2.6), alt=ALT, aspect="auto")
def keyboard(c):
    lg = math.log10
    f = ph.Frame(c, (-12, TOP + 1), (lg(1e-4), lg(1e-2)), box=(0, 0, 8.0, 3.6))
    ticks = (1e-4, 3e-4, 1e-3, 3e-3, 1e-2)
    f.axes("\\text{semitones from C4}", "B", xticks=(-12, 0, 12, 24, 36), yticks=[lg(t) for t in ticks],
           yticklabels=("10^{-4}", "3\\times 10^{-4}", "10^{-3}", "3\\times 10^{-3}", "10^{-2}"), over=0.3)
    f.curve(lambda s: lg(B_young(s)), 0, TOP)
    c.label(f(18, lg(B_young(18))), "\\text{Young: } \\times 2 \\text{ every 8 semitones}", pos="above left",
            color="accent", gap=6)
    for name, B in B_STULOV.items():
        f.point(SEMI[name], lg(B), color="ink", r=2.0)
        c.label(f(SEMI[name], lg(B)), f"\\text{{{name}}}", pos="below right" if name != "D3" else "above", gap=4)
    assert abs(B_young(36) - 7.8e-3) < 1e-4
