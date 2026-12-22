"""B1, Chapter 4, fig:bdy-exr-nutrients, exr:bdy-egg-butter. The food energy of 100 g of a raw egg and of butter
without salt from the mean factors of the EU rules for labels (fat 37 kJ/g, protein and carbohydrate 17 kJ/g), as
stacked bars, with ticks at the values of the USDA tables (FoodData Central, SR Legacy): egg FDC 171287, 599 kJ,
protein 12.6 g, fat 9.51 g, carbohydrate 0.72 g; butter FDC 173430, 3000 kJ, fat 81.1 g, protein 0.85 g."""

from phb.figlib import figure
from phb.figlib import physics as ph

FOODS = [("egg", [("series1", 37 * 9.51), ("series2", 17 * 12.6), ("series3", 17 * 0.72)], 599),
         ("butter", [("series1", 37 * 81.1), ("series2", 17 * 0.85)], 3000)]
assert round(sum(e for _, e in FOODS[0][1]), 1) == 578.3 and round(sum(e for _, e in FOODS[1][1])) == 3015
KEY = [("series1", "fat"), ("series2", "protein"), ("series3", "carbohydrate")]

ALT = ("Two horizontal stacked bars of food energy in kilojoules, on an axis from 0 to 3000. The upper bar, butter, "
       "is nearly all fat, with a thin part of protein at its end; it ends at 3015, and a tick for the table value "
       "stands at 3000. The lower bar, egg, has a part of fat of 352, a part of protein of 214 and a thin part of "
       "carbohydrate of 12; it ends at 578, and a tick for the table value stands at 599. A key above the bars names "
       "the colours of fat, protein and carbohydrate.")


@figure("b1-04-exr-nutrients", size=(4.4, 1.9), aspect="auto", alt=ALT)
def nutrients(c):
    f = ph.Frame(c, (0, 3400), (0, 2.8), box=(0, 0, 4.0, 1.9))
    f.axes("E", "", "kJ", "", xticks=[0, 1000, 2000, 3000], yticks=[], over=0.1)
    for i, (name, parts, table) in enumerate(FOODS):
        y = 0.6 + 1.0 * i
        x = 0.0
        for col, e in parts:
            c.path([f(x, y - 0.25), f(x + e, y - 0.25), f(x + e, y + 0.25), f(x, y + 0.25)], color=col, width=0.4,
                   closed=True, fill=f"{col}!45")
            x += e
        c.text(f(0, y), name, pos="left")
        c.segment(f(table, y - 0.38), f(table, y + 0.38), color="ink", width=1.0)
        c.text(f(max(table, x), y), f"table {table} kJ", pos="right")
    for j, (col, word) in enumerate(KEY):
        x0 = 100 + 1100 * j
        c.path([f(x0, 2.45), f(x0 + 120, 2.45), f(x0 + 120, 2.65), f(x0, 2.65)], color=col, width=0.4, closed=True,
               fill=f"{col}!45")
        c.text(f(x0 + 150, 2.55), word, pos="right")
