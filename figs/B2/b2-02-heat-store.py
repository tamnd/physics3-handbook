"""B2, Chapter 2, fig:ebl-heat-store, Section 5 (imbalance). Where the 381 ZJ gained by the Earth from 1971 to 2020
went, from the shares of the Earth heat inventory of von Schuckmann and others (refs/vonschuckmann2023): the ocean 89
percent, 339 ZJ; the land 6 percent, 23 ZJ; the melting of ice 4 percent, 15 ZJ; the air 1 percent, 3.8 ZJ. The
energies are the shares times 381 ZJ, as in the text."""

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

TOTAL = 381.0
SHARES = [("ocean", 0.89), ("land", 0.06), ("ice", 0.04), ("air", 0.01)]
ZJ = {n: s * TOTAL for n, s in SHARES}
assert abs(sum(s for _, s in SHARES) - 1) < 1e-12
assert [round(ZJ["ocean"]), round(ZJ["land"]), round(ZJ["ice"]), round(ZJ["air"], 1)] == [339, 23, 15, 3.8]
TEXT = {"ocean": "339 ZJ, 89 \\%", "land": "23 ZJ, 6 \\%", "ice": "15 ZJ, 4 \\%", "air": "3.8 ZJ, 1 \\%"}

ALT = ("A bar chart of energy in zettajoules, from 0 to 400, with four bars from the top: ocean 339 ZJ, 89 "
       "percent; land 23 ZJ, 6 percent; ice 15 ZJ, 4 percent; air 3.8 ZJ, 1 percent. The bar of the ocean is "
       "far longer than the other three together.")


@figure("b2-02-heat-store", size=(4.4, 1.8), aspect="auto", alt=ALT)
def heat_store(c):
    n = len(SHARES)
    ph.plot_frame(c, 0, 400, 0, n + 0.1, x="E", y="", xunit="ZJ", yunit="", xticks=[0, 100, 200, 300, 400],
                  yticks=[], grid=False)
    for i, (name, _) in enumerate(SHARES):
        y, v = n - 0.45 - i, ZJ[name]
        c.region([(0, y - 0.3), (v, y - 0.3), (v, y + 0.3), (0, y + 0.3)], color="series1", k=0.45, edge="series1",
                 width=0.3)
        c.text((-6, y), name, pos="left")
        c.text((v + 6, y), TEXT[name], pos="right")
