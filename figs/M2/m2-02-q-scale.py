"""M2, Chapter 2, fig:dmp-q-scale. The quality factors of real oscillators on a log scale.

A door closer set near critical damping, Q about 0.5 (Section 2.3). A passenger car, b/b_c about 0.3, so
Q = 1/(2 x 0.3) = 1.7 [slaski2011]. The swing of ex:dmp-swing, Q = 45. A quartz tuning fork at 32 768 Hz, Q about
1000 in air and 10 000 in vacuum [friedt2007]. The violin modes of the fused silica fibres that hang the mirrors of
Advanced LIGO, Q up to 2 x 10^9 near 500 Hz [cumming2020]. A superconducting niobium cavity of TESLA at 1.3 GHz,
Q0 at least 5 x 10^9 [aune2000].
"""

from _m2_02 import SWING_Q, log_scale

from phb.figlib import FULL, figure

ITEMS = [(0.5, "door closer", "below"), (1 / 0.6, "car", "above"), (SWING_Q, "swing", "below"),
         (1e3, "quartz fork in air", "above"), (1e4, "in vacuum", "below"),
         (2e9, "LIGO fibre", "above"), (5e9, "TESLA cavity", "below")]
assert round(1 / 0.6, 1) == 1.7 and round(SWING_Q) == 45

ALT = ("A horizontal scale of the quality factor Q, from one tenth to 10 to the 10. Marked from left to right: a door "
       "closer, about 0.5; a car, 1.7; a swing, 45; a quartz tuning fork in air, a thousand, and in vacuum, ten "
       "thousand; the violin modes of the glass fibres of the LIGO mirrors, 2 billion; and a superconducting "
       "cavity, 5 billion.")


@figure("m2-02-q-scale", size=(FULL, 1.6), alt=ALT)
def q_scale(c):
    c.view(-0.5, 12.6, -1.7, 1.6)
    log_scale(c, -1, 10, 11.0, ITEMS, "Q")
