"""B1, Chapter 4, fig:bdy-food-climb. The energy in 100 g of six foods, from the tables of the US Department of
Agriculture (FoodData Central, SR Legacy, 2019), as bars, and the height that a person of 60 kg could climb with it
at an efficiency of 0.25 (eq:bdy-climb), written at the end of each bar. The efficiency is a model value."""

from phb.figlib import figure
from phb.figlib import physics as ph

G, M, ETA = 9.81, 60.0, 0.25
FOODS = [("apple", 200), ("banana", 371), ("rice, cooked", 544), ("egg", 599), ("almonds", 2420),
         ("butter", 3000)]   # kJ per 100 g: FDC 171689, 173944, 168878, 171287, 170567, 173430
H = [round(ETA * e * 1e3 / (M * G)) for _, e in FOODS]
assert H == [85, 158, 231, 254, 1028, 1274]

ALT = ("A horizontal bar chart of the energy in 100 grams of six foods, in kilojoules, from 0 to 3000. From the top: "
       "apple 200, banana 371, cooked rice 544, egg 599, almonds 2420 and butter 3000. At the end of each bar is the "
       "height a person of 60 kilograms could climb with it at an efficiency of 0.25: 85, 158, 231, 254, 1028 and "
       "1274 metres.")


@figure("b1-04-food-climb", size=(4.4, 2.4), aspect="auto", alt=ALT)
def climb(c):
    n = len(FOODS)
    f = ph.Frame(c, (0, 3600), (0, n), box=(0, 0, 4.0, 2.4))
    f.axes("E", "", "kJ", "", xticks=[0, 1000, 2000, 3000], yticks=[], over=0.1)
    for i, ((name, e), h) in enumerate(zip(FOODS, H)):
        y = n - i - 0.5
        c.path([f(0, y - 0.3), f(e, y - 0.3), f(e, y + 0.3), f(0, y + 0.3)], color="accent", width=0.5,
               closed=True, fill="accent!35")
        c.text(f(0, y), name, pos="left")
        c.label(f(e, y), rf"{h}\ \mathrm{{m}}", pos="right")
