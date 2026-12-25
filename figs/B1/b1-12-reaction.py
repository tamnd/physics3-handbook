"""B1, Chapter 12, fig:saf-reaction, Section 1 (stopping). Reaction times as horizontal bars, with the distance that a
car at 50 km/h (13.89 m/s) covers in each before the brakes work. The ruler test: 0.20 s (a catch after 20 cm, M1
exr:ruler-drop), 2.8 m. The times to brake of green2000: a driver who fully expects the signal, 0.70 to 0.75 s (9.7 to
10.4 m); brake lights ahead, about 1.25 s (17.4 m); a surprise, about 1.5 s (20.8 m)."""

from phb.figlib import figure
from phb.figlib import physics as ph

V = 50 / 3.6
ROWS = [("ruler test", 0.20, 0.20), ("expected", 0.70, 0.75), ("brake lights ahead", 1.25, 1.25),
        ("surprise", 1.50, 1.50)]
DIST = [f"{V * lo:.1f} m" if lo == hi else f"{V * lo:.1f} to {V * hi:.1f} m" for _, lo, hi in ROWS]
assert DIST == ["2.8 m", "9.7 to 10.4 m", "17.4 m", "20.8 m"]

ALT = ("A horizontal bar chart of reaction times in seconds, from 0 to 1.8. From top to bottom: ruler test, 0.2 s, "
       "labelled 2.8 m; expected, 0.70 to 0.75 s, labelled 9.7 to 10.4 m; brake lights ahead, 1.25 s, labelled "
       "17.4 m; surprise, 1.5 s, labelled 20.8 m. The ruler bar is grey and the three road bars are shaded.")


@figure("b1-12-reaction", size=(4.7, 1.9), aspect="auto", alt=ALT)
def reaction(c):
    ph.plot_frame(c, 0, 1.8, 0, 4.4, x="t", y="", xunit="s", xticks=[0, 0.5, 1.0, 1.5],
                  yticks=[1, 2, 3, 4], yticklabels=["", "", "", ""], grid=False)
    for k, ((name, lo, hi), d) in enumerate(zip(ROWS, DIST)):
        y = 4 - k
        col = "muted" if k == 0 else "accent"
        c.region([(0, y - 0.3), (lo, y - 0.3), (lo, y + 0.3), (0, y + 0.3)], color=col, k=0.6, edge="ink",
                 width=0.4)
        if hi > lo:
            c.region([(lo, y - 0.3), (hi, y - 0.3), (hi, y + 0.3), (lo, y + 0.3)], color=col, k=0.85, edge="ink",
                     width=0.4)
        c.text((-0.03, y), name, pos="left")
        c.text((hi + 0.03, y), d, pos="right")
