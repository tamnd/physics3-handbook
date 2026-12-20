"""M2, Chapter 11, fig:wsp-predict-overtones. The question of the Predict box: (a) the frequencies of a string
fixed at both ends with its lowest at 100 Hz are 100, 200, 300, 400 Hz (the standing waves of Chapter 8); (b) a drum
with its lowest at 100 Hz: what is the next one? The answer (159 Hz, j_11/j_01 = 1.593) comes in Section 11.2, so
the figure does not show it."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two spectra side by side, frequency from 0 to 450 hertz. Left, a string: four equal spikes at 100, 200, 300 "
       "and 400 hertz. Right, a drum: one spike at 100 hertz, and a question mark where the next frequency should go.")


def spectrum(c, lines, ask=False):
    f = ph.Frame(c, (0, 450), (0, 1.2), box=(0, 0, 2.3, 1.1))
    f.axes("f", "", "Hz", "", xticks=(0, 100, 200, 300, 400), yticks=(), grid=False)
    for x in lines:
        c.path([f(x, 0), f(x, 1)], color="accent", width=2.0)
    if ask:
        c.label(f(240, 0.5), "?", pos="center", size="Large")
        c.path([f(130, 0.08), f(380, 0.08)], color="mutedtext", width=style.CTRL, dash="dashed", arrow="<->")
    return f


@figure("m2-11-predict-overtones", size=(FULL, 1.45), panels=2, alt=ALT)
def predict(a, b):
    spectrum(a, (100, 200, 300, 400))
    a.caption = "a string"
    spectrum(b, (100,), ask=True)
    b.caption = "a drum"
