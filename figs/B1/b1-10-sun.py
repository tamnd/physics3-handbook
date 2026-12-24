"""B1, Chapter 10, fig:col-sun, Section 1 (the light of the Sun). The spectrum of sunlight from data/B1/solar-g173
through _b1_10: above the air (etr, accent) and the global light on the ground at air mass 1.5, the Sun 48.2 degrees
from the point overhead (ink), from 280 to 1200 nm, each averaged over bins of 5 nm so that the lines can be told
apart. The visible band 380-750 nm is shaded. The dips of the ground curve are marked: oxygen near 760 nm and water
vapour near 940 and 1130 nm. The numbers of the text: the peak above the air at 451 nm, 2.14 W/(m^2 nm), and the
totals 1347.9 and 1000.4 W/m^2."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_10 import SUN, SUN_PEAK


def binned(col, lo=280, hi=1200, step=5):
    out = []
    x = lo
    while x < hi:
        vals = [r[col] for r in SUN if x <= r[0] < x + step]
        out.append((x + step / 2, sum(vals) / len(vals)))
        x += step
    return out


ETR = binned(1)
GLO = binned(2)
assert SUN_PEAK[0] == 451.0
G760 = min(v for x, v in GLO if 750 < x < 775)
assert G760 < 0.7 * max(v for x, v in GLO if 740 < x < 750)

ALT = ("A graph of the power of sunlight on each square metre for each nanometre, from 0 to 2.2, against the "
       "wavelength from 280 to 1200 nanometres. A shaded strip from 380 to 750 is labelled visible. The upper curve, "
       "labelled above the air, rises steeply from the left, peaks near 450 nanometres at about 2.1, and falls "
       "slowly to about 0.5 at 1200. The lower curve, labelled on the ground, starts at zero below 300, peaks near "
       "1.5 around 500, and has sharp dips labelled oxygen near 760 and water near 940 and 1130.")


@figure("b1-10-sun", size=(5.0, 2.9), aspect="auto", alt=ALT)
def sun(c):
    ph.plot_frame(c, 280, 1230, 0, 2.35, x=r"\lambda", xunit="nm", y=r"E_\lambda", yunit=r"W/(m^2\,nm)",
                  xticks=[300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200], yticks=[0, 0.5, 1, 1.5, 2],
                  yticklabels=["0", "0.5", "1", "1.5", "2"], grid=False)
    c.region([(380, 0), (750, 0), (750, 2.3), (380, 2.3)], color="muted", k=0.85)
    c.text((565, 2.3), "visible", pos="below")
    c.curve(ETR, color="accent", width=1.1)
    c.curve(GLO, color="ink", width=0.9)
    c.text((880, 1.05), "above the air", pos="above right")
    c.text((560, 0.95), "on the ground", pos="below", halo=True)
    for x, y, word, pos in ((765, 0.42, "oxygen", "right"), (940, 0.2, "water", "below"),
                            (1098, 0.12, "water", "left")):
        c.text((x, y), word, pos=pos, halo=True)
