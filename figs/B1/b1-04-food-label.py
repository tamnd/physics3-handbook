"""B1, Chapter 4, fig:bdy-food-label. A model nutrition label of a cereal bar, per 100 g, in the form of a European
label. It is a made-up label, not that of a real product. The energy line is in the accent. The asserts check that
the energy follows from the masses with the conversion factors of the European rules (kJ per gram: fat 37,
carbohydrate 17, protein 17, fibre 8; kcal per gram: 9, 4, 4, 2), as in ex:bdy-label of Section 1."""

from phb.figlib import figure

FAT, CARB, FIBRE, PROT = 12.0, 55.0, 4.0, 8.0
KJ = 37 * FAT + 17 * CARB + 8 * FIBRE + 17 * PROT
KCAL = 9 * FAT + 4 * CARB + 2 * FIBRE + 4 * PROT
assert KJ == 1547 and KCAL == 368

ROWS = [("Energy", "1547 kJ / 368 kcal", True), ("Fat", "12 g", False), ("of which saturates", "5.0 g", False),
        ("Carbohydrate", "55 g", False), ("of which sugars", "20 g", False), ("Fibre", "4.0 g", False),
        ("Protein", "8.0 g", False), ("Salt", "0.50 g", False)]

ALT = ("A table with the heading Nutrition declaration, per 100 g. Its rows read: energy 1547 kJ / 368 kcal, in red "
       "and in bold; fat 12 g; of which saturates 5.0 g; carbohydrate 55 g; of which sugars 20 g; fibre 4.0 g; "
       "protein 8.0 g; salt 0.50 g.")


@figure("b1-04-food-label", size=(3.2, 2.4), alt=ALT)
def label(c):
    w, rh = 3.2, 0.26
    top = rh * (len(ROWS) + 1)
    c.path([(0, 0), (w, 0), (w, top), (0, top)], color="ink", width=0.8, closed=True)
    c.text((0.08, top - rh / 2), r"\textbf{Nutrition declaration}", pos="right")
    c.text((w - 0.08, top - rh / 2), "per 100 g", pos="left")
    for i, (name, value, hot) in enumerate(ROWS):
        y = top - rh * (i + 1)
        c.segment((0, y), (w, y), color="ink", width=0.8 if i == 0 else 0.4)
        x = 0.3 if name.startswith("of which") else 0.08
        col = "accent" if hot else "ink"
        c.text((x, y - rh / 2), rf"\textbf{{{name}}}" if hot else name, pos="right", color=col)
        c.text((w - 0.08, y - rh / 2), rf"\textbf{{{value}}}" if hot else value, pos="left", color=col)
