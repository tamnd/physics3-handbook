---
title: "Lab: counting the background"
---

A Geiger counter on a desk clicks even when no source is near it. The clicks come from radon daughters in the air, from potassium-40 and thorium in the walls, and from muons of the cosmic rays (@sec:dcy-dating). In 1910 Rutherford and Geiger counted the flashes of a polonium source, and their counts follow the Poisson law (@sec:dcy-poisson). This lab asks whether the clicks of your room obey the same law. Then it uses the counter to see the potassium-40 in a jar of salt substitute.

## What the counter counts

A Geiger-Müller tube is a metal cylinder filled with a gas at low pressure, with a thin wire along its axis at about $\qty{400}{V}$. A charged particle that crosses the gas frees a few electrons. The strong field near the wire speeds them up, and they free more electrons, until an avalanche runs along the whole wire. So each particle gives one pulse of the same size, whatever its energy. The counter turns each pulse into a click and adds one to its count. After a pulse the tube is dead for about $\qty{0.2}{ms}$. At a rate of one count per second it misses about one count in 5000, which we neglect.

The tube counts only the particles that reach its gas. Alpha particles stop in its wall. Most gamma rays cross the gas without a collision. Betas above about $\qty{0.5}{MeV}$ cross a thin steel wall and are counted well. So the count rate is a small share $\varepsilon$ of the activity near the tube, and we call $\varepsilon$ the efficiency.

If each decay near the tube is independent of the others, the counts in equal intervals follow the Poisson law @eq:dcy-poisson. Two numbers test this. The first is the ratio of the sample variance $s^2$ to the mean $\bar{n}$, which is close to 1 for Poisson counts. For $m$ intervals it scatters about 1 by about $\sqrt{2/(m - 1)}$, so by 0.11 for $m = 180$. The second is the $\chi^2$ of the histogram against the Poisson law, @eq:dcy-chi2, as in @ex:dcy-chi2-1910.

## The salt

A salt substitute is mostly potassium chloride, KCl, sold for people who must eat less sodium. Potassium is 52.4 percent of its mass, and 0.0117 percent of the potassium atoms are potassium-40 [@kondev2021]. As in @ex:dcy-body-potassium, one gram of potassium has the activity $\qty{31.717}{Bq}$. One gram of KCl therefore has

$$
A_\mathrm{KCl} = \qty{31.717}{Bq/g} \times \frac{39.098}{74.551} = \qty{16.634}{Bq/g}.
$$ {#eq:dcy-kcl-activity}

Of these decays 89.3 percent send out a beta with up to $\qty{1.31}{MeV}$, and the rest a gamma ray of $\qty{1.46}{MeV}$ [@kondev2021]. A jar of $\qty{200}{g}$ holds about 3300 Bq, close to the 4000 Bq of the potassium in your body. Most of its betas stop in the salt itself, so the tube counts only the betas from the top millimetres. @fig:dcy-geiger-kit shows the tube above the dish.

::: figure fig:dcy-geiger-kit {fig=q1-07-geiger-kit width=1 alt="A sketch. On the left a horizontal cylinder labelled Geiger-Müller tube, with a thin wire along its axis labelled wire at about 400 V, is held by a stand. Below it a flat dish holds a layer of salt, labelled 200 g of salt substitute, and a double arrow between the tube and the salt is labelled 1 cm. A cable leads from the tube to a box on the right labelled counter, and an arrow labelled counts leads from the box to a phone labelled log of counts in 10 s."}
The kit of the lab, a sketch not to scale. The tube hangs at a fixed height above a flat dish of salt substitute. The counter board makes a click for each pulse and sends the counts to a phone.
:::

## The lab

::: lab lab:dcy-background-counts (Counting the background and a salt substitute) {kind=home kit=extras}
*Goal.* Test whether the background counts follow the Poisson law, and measure the extra count rate of potassium-40 in a salt substitute.

*Kit.* A Geiger counter that shows or sends its counts, for example a kit with an SBM-20 tube and a phone app. A salt substitute whose label gives the share of potassium chloride, a kitchen scale, a flat dish about $\qty{10}{cm}$ across and a timer. A stand or a pile of books to hold the tube at a fixed height. @fig:dcy-geiger-kit shows the set-up.

*Steps.*

1. Switch the counter on and let it run for a few minutes, away from smoke detectors, old luminous clocks and glazed tiles.
2. Fix the tube $\qty{1}{cm}$ above the empty dish. Record the counts in 180 intervals of $\qty{10}{s}$, which takes $\qty{30}{min}$. A phone app can log them, or you can read a total every ten seconds.
3. Weigh $\qty{200}{g}$ of the salt substitute and spread it flat in the dish. Put the dish back under the tube at the same height.
4. Record 90 more intervals of $\qty{10}{s}$.

*Analysis.*

1. For the background, find the mean $\bar{n}$, the variance $s^2$ and their ratio. Draw the histogram of the counts and the Poisson law with the mean $\bar{n}$.
2. Join the classes with fewer than five expected intervals. Find $\chi^2$ by @eq:dcy-chi2, and compare it with its number of degrees of freedom.
3. Find the two rates $R = N/T$ from the totals, each with the uncertainty $\sqrt{N}/T$. The two counts are independent, so the uncertainty of their difference is the root of the sum of the squares.
4. Divide the extra rate by the activity of the salt from @eq:dcy-kcl-activity. This gives the efficiency $\varepsilon$ of your tube for this dish.

*A sample record.* The readings below are simulated, not measured. A computer drew Poisson counts with a mean of 4.0 for each background interval and 7.6 for each interval with the salt.

| Run | Intervals $m$ | Total $N$ | Time $T$ | Mean $\bar{n}$ | $s^2/\bar{n}$ |
| --- | --- | --- | --- | --- | --- |
| Background | 180 | 692 | $\qty{1800}{s}$ | 3.844 | 1.00 |
| With $\qty{200}{g}$ of KCl | 90 | 655 | $\qty{900}{s}$ | 7.278 | 1.17 |

: The simulated sample record of the lab, not a measurement. Each interval is $\qty{10}{s}$ long. {#tbl:dcy-lab-record}

*Results.* The background ratio $s^2/\bar{n} = 1.00$ lies well inside $1 \pm 0.11$. @fig:dcy-lab-counts (b) shows the histogram against the Poisson law. In the seven classes 0 or 1, 2, 3, 4, 5, 6 and 7 or more, $\chi^2 = 8.98$ for 5 degrees of freedom. A value as large as this comes by chance in 11 percent of records, so the record gives no reason to doubt the Poisson law. The rates are $R_\mathrm{b} = 692/\qty{1800}{s} = (0.384 \pm 0.015)\ \mathrm{s^{-1}}$ and $R_\mathrm{s} = 655/\qty{900}{s} = (0.728 \pm 0.028)\ \mathrm{s^{-1}}$. The extra rate of the salt is $(0.343 \pm 0.032)\ \mathrm{s^{-1}}$, more than ten times its uncertainty. The salt holds $200 \times \qty{16.634}{Bq} = \qty{3327}{Bq}$, so $\varepsilon = 0.3433/3327 = 1.03 \times 10^{-4}$. The tube counts about one decay in ten thousand.

*Doubts.* The efficiency holds only for this tube, dish and height, so a change of any of them needs a new run. A salt substitute may hold other salts; use the share of KCl on its label. The background drifts with the radon in the room, which rises when the windows stay shut. Run the background before and after the salt, and use the mean of the two rates if they differ.

*Your record.* Make the same table with your counts. If you have no counter, use the 2608 intervals of 1910 in `data/Q1/rutherford1910-counts`: their mean is 3.872, their variance 3.696, and the ratio 0.955. With $m = 2608$ the ratio scatters about 1 by only 0.028, so the ratio of 1910 lies 1.6 times this spread below 1.

::: safety
Keep the counter closed in its case, and never touch its board when it is on: the tube runs at about $\qty{400}{V}$. Salt substitute is a food, but large amounts of potassium harm people with weak kidneys, so do not eat the salt of the lab. Keep it in a closed and labelled jar.
:::
:::

::: figure fig:dcy-lab-counts {fig=q1-07-lab-counts width=1 alt="Two panels. Panel (a): dots of the counts in each interval of 10 seconds, from 0 to 15, against the time, from 0 to 45 minutes. A dashed vertical line at 30 minutes is labelled salt in. Up to 30 minutes the dots scatter between 0 and 10 about a horizontal line labelled 3.84; after it they scatter between 2 and 15 about a line labelled 7.28. Panel (b): a bar chart of the number of intervals, from 0 to 45, against the count k, from 0 to 10. The bars rise to 43 at k equal to 4 and fall to 0 and 1 at 9 and 10. Dots for the Poisson law with the mean 3.844 scatter about the tops of the bars."}
The simulated sample record of the lab, not a measurement. (a) The counts in each interval of 10 s against the time; the salt goes under the tube at 30 min. (b) The histogram of the 180 background counts (bars) and the Poisson law with the mean 3.844 (dots).
:::

The clicks of a room and the flashes of 1910 obey the same law, though their sources differ. Neither the counter nor the room sets the spread of the counts; the randomness of each decay does.

::: check chk:dcy-lab
1. A counter gives 1200 counts in $\qty{1}{h}$ on the background. Find the rate and its uncertainty.
2. Why do we add the squares of the two uncertainties, and not the uncertainties, to find the uncertainty of the extra rate?
3. A sample of 100 intervals gives $s^2/\bar{n} = 1.25$. Is this a sign that the counts are not Poisson?
:::
