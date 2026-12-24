"""Q1, Chapter 8, fig:bhr-flames. The lines of five metals in a flame, on dark strips from 380 nm to 800 nm: the
resonance lines of Li, Na, K, Ca and Sr and the weaker violet pair of K (5p to 4s), with air wavelengths from the NIST
ASD (data/Q1/nist-flame-lines). The boxes mark the broad bands of CaOH near 554 nm and 622 nm and of SrOH near 606 nm
and 682 nm (Gaydon, The Spectroscopy of Flames, 1974); each box is 16 nm wide, a sketch of where the band lies, not of
its shape. Lines beyond 700 nm are drawn in the colour of 700 nm, since the eye sees them only faintly. The program
checks the wavelengths that the alt text names.
"""

from _q1_01 import rows, wl_rgb

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Five dark strips above one another, labelled lithium, sodium, potassium, calcium and strontium, with a "
       "wavelength axis from 380 to 800 nm below. Lithium has one red line at 670.8 nm. Sodium has a yellow line at "
       "589 nm. Potassium has a pair of red lines at 766.5 and 769.9 nm and one thin violet line for the weak pair at "
       "404.4 and 404.7 nm. Calcium has a violet line at 422.7 nm and two broad bands drawn as boxes near 554 and 622 nm, labelled "
       "CaOH. Strontium has a blue line at 460.7 nm and two boxes near 606 and 682 nm, labelled SrOH. A grey bar above"
       " the strips beyond 700 nm is labelled the eye sees little.")

LINES = {}
for r in rows("nist-flame-lines", "flame-lines"):
    lam = float(r["obs_wl_air_nm"])
    if 380 < lam < 800:
        LINES.setdefault(r["spectrum"].split()[0], []).append(lam)
assert [f"{v:.1f}" for v in LINES["Li"]] == ["670.8", "670.8"]
assert [f"{v:.0f}" for v in LINES["Na"]] == ["589", "590"] and f"{min(LINES['Na']):.3f}" == "588.995"
assert [f"{v:.1f}" for v in LINES["K"]] == ["404.4", "404.7", "766.5", "769.9"]
assert [f"{v:.1f}" for v in LINES["Ca"]] == ["422.7"] and [f"{v:.1f}" for v in LINES["Sr"]] == ["460.7"]
BANDS = {"Ca": ("CaOH", (554, 622)), "Sr": ("SrOH", (606, 682))}
NAMES = [("Li", "lithium"), ("Na", "sodium"), ("K", "potassium"), ("Ca", "calcium"), ("Sr", "strontium")]
H, GAP = 0.55, 0.5                          # the height of a strip and the gap above it
X0, X1 = 380, 800


def colour(lam: float) -> str:
    return wl_rgb(min(lam, 700.0))


def light(hexc: str, k: float = 0.35) -> str:
    """The colour hexc mixed with the share k of white, for the boxes of the bands."""
    return "#" + "".join(f"{round(int(hexc[i:i + 2], 16) * (1 - k) + 255 * k):02X}" for i in (1, 3, 5))


@figure("q1-08-flames", size=(FULL, 3.2), alt=ALT)
def flames(c):
    top = len(NAMES) * (H + GAP)
    g = ph.Frame(c, (X0, X1), (0, top), box=(0, 0, 11.0, top))
    for i, (sym, name) in enumerate(NAMES):
        y0 = top - (i + 1) * (H + GAP)
        c.region([g(X0, y0), g(X1, y0), g(X1, y0 + H), g(X0, y0 + H)], color="ink", k=0.0)
        c.text(g(X0, y0 + H / 2) + (-0.12, 0), name, pos="left", size="footnotesize")
        for lam in LINES[sym]:
            weak = sym == "K" and lam < 500
            c.segment(g(lam, y0 + 0.05), g(lam, y0 + H - 0.05), color=colour(lam),
                      width=0.6 if weak else 1.4)
        if sym in BANDS:
            mol, centres = BANDS[sym]
            for lam in centres:
                c.polygon([g(lam - 8, y0 + 0.12), g(lam + 8, y0 + 0.12), g(lam + 8, y0 + H - 0.12),
                           g(lam - 8, y0 + H - 0.12)], fill=light(colour(lam)), color=None)
                c.text(g(lam, y0 + H), mol, pos="above", size="footnotesize", gap=1.5)
    c.region([g(700, top - 0.4), g(X1, top - 0.4), g(X1, top - 0.25), g(700, top - 0.25)], color="muted", k=0.6)
    c.text(g(750, top - 0.25), "the eye sees little", pos="above", size="footnotesize", gap=1.5)
    y = -0.15
    c.path([g(X0, 0) + (0, y), g(X1, 0) + (0.3, y)], color="ink", width=style.AXIS, arrow="->")
    for w in range(400, 801, 50):
        c.tick(g(w, 0) + (0, y), (0, 1))
        c.label(g(w, 0) + (0, y), str(w), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(g(X1, 0) + (0.3, y), r"\lambda\ (\mathrm{nm})", pos="right", gap=3)
