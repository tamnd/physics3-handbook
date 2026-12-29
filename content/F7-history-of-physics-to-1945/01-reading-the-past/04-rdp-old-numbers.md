---
title: Old units and the size of a digit
---

Ptolemy's degrees are still our degrees, but most old units are not. An old French report gives a length in toises, feet and lines, a weight in grains and a temperature in degrees of Réaumur. Before such a number can be compared with a modern one, its unit must be found in SI, from a source of its own time. This section reads the units of one such source, and then asks how fine the last digit of an old number is.

## The metre in old measures

In 1810 Delambre printed the third volume of the *Base du système métrique décimal*. It is the record of the measurement of the meridian between Dunkirk and Barcelona, and of the making of the metre [@delambre1810]. On page 433 the commission of the metre gives its result. In our translation: "it will be proper to fix this unit, named metre, which is the ten-millionth part of the quarter of the meridian, at 0.256537 module; which, since the module is, as we said at the start of this memoir, the double toise, comes, in the old measures, to 3 feet 11.296 lines, using the toise of Peru, at 13 degrees of the mercury thermometer divided into 80 parts" [@delambre1810, p. 433]. The report is signed on 11 floréal of the year 7 of the Republic, by Van Swinden, Trallès, Laplace, Méchain, Delambre and others [@delambre1810, p. 433].

An **old unit** is a unit of measure that is no longer in use, and whose size in SI has to be read from the sources of its time. The sentence above holds three of them: the toise, the foot and the line. Their sizes follow from the numbers of the same book.

Two pages later the metre is written as 443.296 lines [@delambre1810, p. 445]. So 3 feet are $443.296 - 11.296 = 432$ lines, and one foot is 144 lines. The module is two toises, so the metre is $2 × 0.256537 = 0.513074$ toise, and a toise is $443.296/0.513074 = 864.000$ lines, or 6 feet. Since the metre is 443.296 lines, one line is
$$
1\ \text{line} = \frac{1000\ \text{mm}}{443.296} = \qty{2.255829}{mm}.
$$ {#eq:rdp-line}
A foot is then $144 × 2.255829 = \qty{324.839}{mm}$, and a toise is $864 × 2.255829\ \text{mm} = \qty{1.949036}{m}$.

These factors hold under a condition. A rule of iron grows longer when it warms, so a length read on it depends on its temperature. The commission names the temperature of the toise: 13 degrees on a thermometer of 80 parts. In another place the book says that the metre is 443.296 lines taken on an iron toise like that of Peru at 16.25 degrees, or the platinum metre of the Archives at zero [@delambre1810, p. 140]. The two temperatures are the same, on two different scales.

## The degree of Réaumur

In the year 3 of the Republic, Borda and Brisson reported on a provisional standard of the metre. They wrote, in our translation, that "this same metre taken at the temperature of the cellars of the Observatory, that is at 10 degrees of the thermometer of Réaumur, or 12 degrees ½ of the centigrade thermometer, would have 3 feet 11.46 lines, and at 13 degrees ⅘ of the thermometer of Réaumur, or 17 degrees ¼ of the centigrade thermometer, it would have 3 feet 11 lines ½" [@delambre1810, p. 685].

The sentence gives two pairs of readings, and two pairs fix a straight line. Its slope is $(17.25 - 12.5)/(13.8 - 10) = 4.75/3.8 = 1.25$, and $1.25 × 10 = 12.5$, so the line passes through zero. Both scales then start at the same point, and
$$
\text{degrees centigrade} = \tfrac{5}{4} \times \text{degrees Réaumur}.
$$ {#eq:rdp-reaumur}
The factor $5/4$ is $100/80$, which fits the thermometer divided into 80 parts of page 433. With it, the 13 degrees of the toise are $13 × 1.25 = 16.25$ degrees centigrade, the temperature of page 140. The rule holds for the mercury thermometers of these reports. A thermometer of another liquid, or one with other fixed points, needs its own source.

## The grain and the pound

The weights came from the same commission. Lefèvre-Gineau compared the new unit with the "pile of Charlemagne", the set of standard weights of 50 marcs then used in France. The book gives the result, in our translation: "the true kilogram, or the cubic decimetre of distilled water at its greatest density, weighs 18827.15 grains in a vacuum", and a cubic foot of the same water weighs "645343 grains, or 70 livres 223 grains" [@delambre1810, p. 579]. Another page writes the kilogram as "18827 grains or 2 livres 5 gros 35 grains", and the whole pile of 50 marcs as 12.2279475 units of 18842.088 grains each [@delambre1810, p. 638]. This "unit" is the working weight of the experiments, an arbitrary weight that the commission named so. The kilogram came out as 0.9992072 of it [@delambre1810, pp. 579 and 638].

These numbers give the old weights in grains. The pile is $12.2279475 × 18842.088 = 230\,400$ grains, so a marc is 4608 grains. The cubic foot gives the livre: $(645\,343 - 223)/70 = 9216$ grains, two marcs. Then $18\,827 - 2 × 9216 - 35 = 360$ grains are 5 gros, so a gros is 72 grains. Finally,
$$
1\ \text{grain} = \frac{10^6\ \text{mg}}{18\,827.15} = \qty{53.1148}{mg},
$$ {#eq:rdp-grain}
and a livre is $9216 × 53.1148\ \text{mg} = \qty{489.506}{g}$. @tbl:rdp-units collects the factors.

These factors take the metre and the kilogram of 1799 for those of the SI. In 1889 the first General Conference on Weights and Measures met. It accepted that the international metre and kilogram are equal to those kept in the Archives [@cgpm1889, p. 38]. The international kilogram stayed the unit of mass until 2019 [@bipm2019]. The conference of 1983 wrote that its new definition of the metre "introduces no appreciable discontinuity into the unit of length" [@cgpm1983]. So the factors give the old units as the commission fixed them from its own metre and kilogram. An old toise that survives today, measured again, could differ from them.

| Unit | In the source | In SI |
| --- | --- | --- |
| line (ligne) | $1/443.296$ of the metre | $\qty{2.255829}{mm}$ |
| foot (pied) | 144 lines | $\qty{324.839}{mm}$ |
| toise | 6 feet, 864 lines | $\qty{1.949036}{m}$ |
| grain | $1/18\,827.15$ of the kilogram | $\qty{53.1148}{mg}$ |
| gros | 72 grains | $\qty{3.82426}{g}$ |
| marc | 4608 grains | $\qty{244.753}{g}$ |
| livre | 9216 grains, 2 marcs | $\qty{489.506}{g}$ |
| degree of Réaumur | $5/4$ of a degree centigrade | $\qty{1.25}{K}$ in a difference |

: Old French units in SI, from the numbers of the commission of the metre [@delambre1810, pp. 433, 445, 579, 638 and 685]. The line holds for a toise at 13 degrees of Réaumur. {#tbl:rdp-units}

::: figure fig:rdp-units {fig=f7-01-units width=0.9 alt="Two horizontal scales with logarithmic ticks. The upper scale is length in millimetres from 1 to 3000, with accent marks at 2.26 labelled line, 324.8 labelled foot and 1949 labelled toise, and a filled mark at 1000 labelled metre. The lower scale is mass in grams from 0.01 to 2000, with accent marks at 0.0531 labelled grain, 3.82 labelled gros, 244.8 labelled marc and 489.5 labelled livre, and a filled mark at 1000 labelled kilogram."}
The old French units of length and weight beside the metre and the kilogram, on logarithmic scales. Accent marks: values computed from the numbers of the commission [@delambre1810, pp. 433, 445, 579 and 638].
:::

Can the cubic foot of water test these factors? A foot of $\qty{0.324839}{m}$ gives a cube of $\qty{0.0342773}{m^3}$, and 645 343 grains are $\qty{34.2773}{kg}$. The kilogram of the commission is the weight of a cubic decimetre of water, so the cube should weigh 34.2773 kg, and it does. But the commission did not weigh a cubic foot of water: it wrote that it "consequently" found its weight [@delambre1810, p. 579], from the kilogram and the foot. The agreement shows that the arithmetic is right, and nothing more. Before a number can test anything, ask whether it was measured or computed.

## How fine is the last digit

The metre of 443.296 lines has its last digit in thousandths of a line, $\qty{0.0023}{mm}$. The commission itself wrote that in practice, "using only two decimals, as was done for the provisional metre", the value is 443.3 lines [@delambre1810, p. 445]. The provisional metre had been 443.442 lines, set "by probable combinations of the same degrees of the Earth, made before" [@delambre1810, p. 433]. Borda wrote it as 443.44 lines [@delambre1810, p. 688].

The step of the last digit of a number is its resolution. Its uncertainty is how far it may be from the true value. The way a number is written shows its resolution, but its uncertainty has to be argued from other evidence. Written with two decimals, the provisional metre had a resolution of a hundredth of a line, $\qty{0.023}{mm}$, and it was $\qty{0.33}{mm}$ too long (@ex:rdp-metre).

::: example ex:rdp-metre (The provisional metre)
The report of the commission gives the provisional metre as 443.442 lines and the definitive metre as 443.296 lines [@delambre1810, p. 433]. In use the provisional metre was written with two decimals, as 443.44 lines [@delambre1810, p. 688]. How much longer was the provisional metre, in lines and in millimetres? How many steps of the last digit of the two-decimal form is that?

*Estimate.* The difference is about 0.15 line. A line is a little more than 2 mm, so this is about 0.3 mm.

*Solution.* The difference is $443.442 - 443.296 = 0.146$ line. With @eq:rdp-line it is
$$
0.146 \times \qty{2.255829}{mm} = \qty{0.329}{mm}.
$$
In the two-decimal form the last digit has a step of 0.01 line. The difference is $0.146/0.01 = 14.6$ steps of that digit. With both metres written with two decimals, as 443.44 and 443.30 lines, it is $0.14$ line, or 14 steps.

*Check.* The commission wrote that the definitive measure is shorter than the provisional one by "about a third of a millimetre" [@delambre1810, p. 433], our translation. A third of a millimetre is 0.333 mm.
:::

The same holds for Ptolemy's table. Peters remarked that the minutes of longitude are always 10′, 20′, 30′, 40′ or 50′, with three exceptions, all in Virgo. In the latitudes, 144 stars have 15′ or 45′. Knobel saw in this "a difference in the graduation of the instruments" [@peters1915, pp. 14 to 15]. So the longitudes were read to a sixth of a degree, and many latitudes to a quarter. @sec:rdp-dating showed that rounding to $10'$ spreads the longitudes by $0.048°$, and that their true scatter is about four times larger. The resolution of the table is $10'$, and its uncertainty is larger.

A number found by computing can carry finer digits than any instrument. On 23 February 139 Ptolemy gives the Sun at Pisces $3\tfrac{1}{20}$°, "by its true motion" [@ptolemy1816, p. 12], our translation. That is a step of $3'$, finer than any longitude of the catalogue. Ptolemy did not read it on his rings: he took it from his theory of the Sun, and @sec:rdp-dating found it $0.72°$ behind the true Sun. A fine digit says how a number was found, not how good it is.

## A page dated by its units

The units of a page can date it, as the longitudes dated the catalogue. A page that gives the metre as 443.44 lines uses the provisional metre, as Borda and Brisson did in the year 3 [@delambre1810, p. 685]. A page that gives 443.296 lines was written after the report of 11 floréal of the year 7 [@delambre1810, p. 433]. The book itself gives a date of that year in both calendars: the first platinum metre went to the Archives on "4 messidor year 7 (22 June 1799)" [@delambre1810, p. 693].

Such a date holds in one direction better than in the other. The value 443.296 did not exist before the year 7, so a page that uses it cannot be older. But an author may copy the provisional value from an older book long after the year 7. So a new value gives a sure "not before", and an old value gives only a likely "not after".

::: check chk:rdp-old-numbers
1. How many lines are in a toise, and how many millimetres?
2. A thermometer of Réaumur reads 20 degrees. What does a centigrade thermometer read?
3. Why does the agreement of the cubic foot of water with the kilogram not test the factors of @tbl:rdp-units?
:::
