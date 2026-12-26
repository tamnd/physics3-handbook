---
title: "Lab: a day of water"
---

Tree A of @ex:fer-city-water starts from one leaf: the water $u$ that one person uses at home in a day, guessed as 100 to 300 litres. This lab tests that leaf in your home. First you draw a tree for the water of your home in a day and give it a factor of uncertainty. Then you read the water meter at the start and at the end of a day. The reading tests the tree, and a reading of each leaf shows which guess was wrong. Last, you scale the value of your home to a city and compare it with the data set `city-water`.

## The tree first

The use of water at home that is easiest to count is the toilet. A tree that starts from it has three leaves: the flushes of each person in a day, the litres of one flush, and the share of the home water that goes to the toilet. The water of one person is
$$ u = \frac{\text{flushes in a day} \times \text{litres of a flush}}{\text{share of the toilet}} . $$
Before any reading, the guesses for a home of four people are these. Each person flushes 4 to 8 times a day. A flush takes 6 to 12 litres: a modern toilet takes 6 litres or less, and an old one takes more. The toilet takes 0.20 to 0.35 of the water of a home. The geometric means of the bounds are 5.66 flushes, 8.49 litres and 0.265, so
$$ u = \frac{5.66 \times \qty{8.49}{L}}{0.265} = \qty{181}{L} , \qquad V = 4 u = \qty{726}{L} . $$
Here $V$ is the water of the home in a day. The values in this section are rounded for print; each step uses the unrounded values.

The number of people is known, so it adds no spread. The three guesses have the spreads $\tfrac12 \ln 2 = 0.347$, $\tfrac12 \ln 2 = 0.347$ and $\tfrac12 \ln 1.75 = 0.280$. They come from different things that you know: your habits, the age of the toilet and a guess of how a home uses its water. Take them as independent for now. By @eq:fer-spread-sum, $s_N = 0.564$, and the factor of uncertainty is $f_N = 1.76$. The tree says that the home uses between 413 and 1276 litres in a day, with odds of two to one (@fig:fer-lab-tree).

::: figure fig:fer-lab-tree {fig=f1-01-lab-tree width=1}
The tree of @lab:fer-water-day for a home of four people, made before any reading. The water of the home in a day is four times the water of one person. The water of one person is the water of the toilet divided by the share of the toilet. Each leaf has its bounds and their geometric mean. The root, in the accent, has the range of the factor of uncertainty 1.76.
:::

## The meter

Most homes have a water meter, in a cupboard, under the sink, in the basement or in a box in the ground near the street. The meter in @fig:fer-lab-setup is of a common kind. The black digits count cubic metres, the red digits count litres, and a small dial counts tenths of a litre. Some meters in the United States count cubic feet or US gallons. One cubic foot is \qty{28.3}{L}, and one US gallon is \qty{3.785}{L}.

::: figure fig:fer-lab-setup {fig=f1-01-lab-setup width=1}
The kit of @lab:fer-water-day. (a) The face of a water meter, drawn. The black digits count cubic metres, the red digits count litres, and the small dial counts tenths of a litre. This meter reads 1307 cubic metres, 642 litres and 0.4 of a litre. (b) The check of the meter. A pot on a kitchen scale under the kitchen tap. The meter must move one litre for each kilogram of water.
:::

::: lab lab:fer-water-day (A day of water) {kind=home kit=kitchen}
*Goal.* Estimate the water that your home uses in a day with a tree and its factor of uncertainty. Measure it with the water meter, and measure each leaf of the tree. Then scale the value to a city and compare it with `city-water`.

*Kit.* The water meter of the home. A kitchen scale and a pot that holds at least 2 litres. A sheet of paper next to the toilet for a tally of the flushes. A clock. With no meter that you can read: a jug and a timer.

*Steps.*

1. Before you read the meter, draw the tree of @fig:fer-lab-tree with your own bounds and the number of people of your home. Write down $V$ and its range. Do this first, so that the readings cannot change your guesses.
2. Find the meter and learn to read it (@fig:fer-lab-setup a). Write each reading in litres, to the nearest litre.
3. Check the meter with the scale (@fig:fer-lab-setup b). Put the pot on the scale and set the scale to zero. Read the small dial, run 2 kg of water from the kitchen tap into the pot, and read the dial again. One kilogram of water is one litre, so the meter must move \qty{2.0}{L}, to its last mark of \qty{0.1}{L}.
4. Check for a leak. With no water in use in the home, watch the small dial for 10 minutes. If it turns, find the leak, as a toilet that runs or a tap that drips, or measure its rate and subtract it.
5. Read the meter at the start of a normal day, at each meal, at bedtime and the next morning at the same time. Write the time and the reading each time.
6. Each person marks each flush on the tally sheet.
7. Measure one flush. Read the red digits and the small dial before a flush, and again when the cistern is full. The small dial turns more than once in a flush, so the red digits give the whole litres.
8. With no meter, use the jug. Fill it at the shower and at the kitchen tap for \qty{10}{s} each, weigh it, and find each flow in litres a second. Time each shower and each use of the tap. Take the litres of a flush from the label of the toilet, and the litres of the washing machine and the dishwasher from their manuals. Add the parts. This path misses some small uses, so its total is a little too small.

::: safety
A meter in a box in the ground has a heavy cover. Lift it with a second person and keep your fingers from under it. Look for insects and spiders before you put a hand into the box. Do not turn the valves next to the meter. Wipe water off the floor at once, so that nobody slips.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated, not measured. They are the readings that a home of four people with a modern toilet could give on a normal day. Read your own meter and use your own numbers.

The check of the meter gave \qty{2.0}{L} on the dial for \qty{2.03}{kg} of water, which agrees to the last mark of the dial. The small dial did not move in 10 minutes with no water in use, so the home has no leak that the meter can see. The readings of the day are these:

| Time | Reading (m³) | Water since the last reading (L) |
| --- | --- | --- |
| 07:00 | 1307.642 | |
| 09:00 | 1307.852 | 210 |
| 12:00 | 1307.882 | 30 |
| 14:00 | 1307.934 | 52 |
| 18:00 | 1307.975 | 41 |
| 21:00 | 1308.161 | 186 |
| 23:00 | 1308.259 | 98 |
| 07:00, the next day | 1308.276 | 17 |

The home used $V = 1308.276 - 1307.642 = \qty{0.634}{m^3}$, or 634 litres, in the day. Most of it went in two parts of the day: the showers of the morning, and the cooking, the dishwasher and the showers of the evening (@fig:fer-lab-day).

::: figure fig:fer-lab-day {fig=f1-01-lab-day width=1}
Simulated readings of @lab:fer-water-day: the water that a home of four people used since 07:00, against the time of day. The dots are the eight readings of the meter, and the line joins them. At the right end, the shaded bar is the range of the tree, 413 to 1276 litres, and the dashed line is its value, 726 litres. The readings are simulated.
:::

*The whole tree.* The ratio of the reading to the tree is $634/726 = 0.874$. That is inside the factor of uncertainty 1.76, so the estimate passes. On the log scale the miss is $\ln 0.874 = -0.135$, a quarter of the spread $s_N = 0.564$.

*Leaf by leaf.* The tally sheet had 20 flushes, 5 for each person. One flush moved the dial by \qty{6.4}{L}. So the toilet used $20 \times \qty{6.4}{L} = \qty{128}{L}$, a share of $128/634 = 0.202$ of the water of the day. The table compares each leaf with its reading.

| Leaf | Tree | Reading | Reading / tree |
| --- | --- | --- | --- |
| flushes of each person in a day | 5.66 | 5.0 | 0.88 |
| litres of a flush | 8.49 | 6.4 | 0.75 |
| share of the toilet | 0.265 | 0.202 | 0.76 |
| water of the home in a day (L) | 726 | 634 | 0.87 |

Two leaves missed by about 25 %, more than the whole tree did. Their misses cancelled, because the litres of a flush are in the numerator and the share of the toilet is in the denominator. That is not luck. The two guesses share a cause: a toilet that takes less water for each flush also takes a smaller share of the water of the home. So their errors have a positive correlation, $\rho_{ij} > 0$.

A factor in the denominator enters @eq:fer-log-sum with a minus sign, so its term of the covariance in @eq:fer-spread-cov changes sign. Take $\rho_{ij} = 0.5$ as a guess of the size of the link. Then
$$ s_N^2 = 0.347^2 + 0.347^2 + 0.280^2 - 2 \times 0.5 \times 0.347 \times 0.280 = 0.222 , $$
so $s_N = 0.471$ and $f_N = 1.60$. The tree with the link is less uncertain than the tree without it: its range is 453 to 1162 litres. The reading of 634 litres is inside both ranges.

## From the home to the city

The home used $634/4 = \qty{158.5}{L}$ for each person. Tree A guessed the leaf $u$ as 100 to 300 litres, with the geometric mean 173 litres, and the reading is inside that range. Put the reading into tree A in place of the guess, and keep the ratio of the city to its homes, $r = 2.12$ (1.5 to 3). The city then uses
$$ u r = \qty{158.5}{L} \times 2.12 = \qty{336}{L} $$
for each person in a day, or $\qty{3.4e5}{m^3}$ for a city of one million people.

The reading does not make $u$ exact for a city. One home on one day is not the mean home of the city on a mean day. Give that leaf a factor of uncertainty of 1.5, a guess, and keep the factor $\sqrt{2} = 1.41$ of $r$. By @eq:fer-spread-sum, $s = \sqrt{(\ln 1.5)^2 + (\tfrac12 \ln 2)^2} = 0.533$, and the factor of uncertainty is 1.70. The range is 197 to 573 litres for each person.

New York used 447 litres for each person in a day in 2024 [@nycdep2025], a ratio of 1.33 to the estimate. That is inside the factor 1.70, so the estimate passes. As @sec:fer-checking says, do not read more into it. The value of 1979, 806 litres, is outside the range: a tree with the leaves of a home of today does not fit the city of 1979.

*What the lab shows.* The tree, made before any reading, was 14 % above the reading of the meter, well inside its factor of uncertainty. The readings of the leaves show that two guesses were each about 25 % too large. Their errors cancelled because they share a cause, the kind of toilet. A test of the whole estimate also tests each leaf, and the leaves tell you what to guess better next time. One day is a small sample: @exr:fer-water-week asks for a week.
