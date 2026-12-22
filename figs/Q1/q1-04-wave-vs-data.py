"""Q1, Chapter 4, fig:pho-wave-vs-data. What a wave predicts and what is measured, a sketch with no scale: (a) the
largest energy of the electrons against the intensity at a fixed frequency (wave: grows in proportion; measured: the
same at every intensity); (b) against the frequency at a fixed intensity (wave: falls as 1/nu^2, eq:pho-shaken;
measured: zero below nu0, then a straight line, eq:pho-einstein)."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels without numbers on the axes. Left panel: K max against the intensity I. A dashed line "
       "labelled wave rises from the origin; a solid horizontal line labelled measured stays at one height. "
       "Right panel: K max against the frequency nu. A dashed curve labelled wave starts high at low frequency "
       "and falls toward zero; a solid line labelled measured is zero up to the frequency nu0 and then rises as "
       "a straight line.")


@figure("q1-04-wave-vs-data", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def wave_vs_data(a, b):
    g = ph.Frame(a, (0, 1), (0, 1), box=(0, 0, 3.4, 2.4))
    g.axes("I", r"K_\mathrm{max}", xticks=[], yticks=[], grid=False)
    g.curve(lambda x: 0.9 * x, 0, 1, color="series2", width=style.VECTOR, dash="dashed")
    a.text(g(0.62, 0.72), "wave", pos="left", color="series2")
    g.curve(lambda x: 0.45, 0, 1, color="series1")
    a.text(g(1.0, 0.45), "measured", pos="below left", color="series1")
    a.caption = "against the intensity"

    h = ph.Frame(b, (0, 1), (0, 1), box=(0, 0, 3.4, 2.4))
    h.axes(r"\nu", r"K_\mathrm{max}", xticks=[0.35], xticklabels=[r"\nu_0"], yticks=[], grid=False)
    h.curve(lambda x: min(1.0, 0.03 / x ** 2), 0.17, 1, color="series2", width=style.VECTOR, dash="dashed")
    b.text(h(0.3, 0.45), "wave", pos="right", color="series2")
    h.curve(lambda x: max(0.0, 1.3 * (x - 0.35)), 0, 1, color="series1", n=400)
    b.text(h(0.6, 0.28), "measured", pos="below right", color="series1")
    b.caption = "against the frequency"
