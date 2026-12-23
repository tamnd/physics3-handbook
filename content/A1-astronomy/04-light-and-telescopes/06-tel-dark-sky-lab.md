---
title: "Lab: how dark is your sky?"
---

How many stars can you see from where you live? This lab measures the darkness of your sky with your eyes, a star map and a phone. You count the stars in a field of known stars, and the count gives the limiting magnitude of @sec:tel-magnitudes. By @eq:tel-magnitude-difference a limit one magnitude fainter means that you see stars that send 2.5 times less flux (@sec:tel-magnitudes). A phone records the light of the dusk until its sensor reads 0. At the end you send your count to Globe at Night, a map of the night sky built from reports like yours.

## The air in the way

A star low in the sky looks fainter, because its light crosses more air than the light of a star at the zenith. Take the air as flat layers. Then the path at the angle $z$ from the zenith is longer than the path straight up by the factor
$$ X = \frac{1}{\cos z} , $$ {#eq:tel-airmass}
the airmass. This flat model agrees with the airmass of Rozenberg, which follows the curve of the Earth. The two differ by less than 1 percent above an altitude of $\qty{15}{°}$, and by 3 percent at $\qty{9}{°}$ [@green1992].

Each airmass dims a star by the same number of magnitudes $k$, which changes from night to night. A star of magnitude $m_{V,0}$ above the air then has the magnitude
$$ m_V = m_{V,0} + kX $$ {#eq:tel-extinction}
on the ground, in the band V, and looks fainter than at the zenith by $\Delta m_V = k(X - 1)$. The rule holds for a clear sky that is the same in every direction.

Green adds up the parts of the dimming at sea level in V. The molecules of the air give 0.145, haze, dust and smoke about 0.120, and ozone 0.016, so $k = 0.28$ [@green1992]. Near a height of $\qty{1100}{m}$ his model gives 0.20, and a hazy night gives more.

The loss is largest near the horizon. At an altitude of $\qty{20}{°}$ the airmass is 2.92, so a star there looks fainter than at the zenith by $0.28 \times 1.92 = 0.54$ magnitude, @fig:tel-lab-airmass. Above $\qty{60}{°}$ the dimming is less than 0.05. Polaris stands about as high as your latitude, by @eq:sky-pole-altitude. That runs from $\qty{9}{°}$ at Cà Mau, where it dims by 1.5 magnitude, to $\qty{23}{°}$ at Hà Giang, where it dims by 0.44.

::: figure fig:tel-lab-airmass {fig=a1-04-lab-airmass width=0.9}
The model dimming $k(X - 1)$ against the altitude of a star, for $k = 0.20$ (dashed, near $\qty{1100}{m}$), 0.28 (solid, sea level) and 0.40 (dotted, a hazy night). The dot marks 0.54 magnitude at $\qty{20}{°}$; the band is the altitude of Polaris from Vietnam.
:::

## The fields

A count tells you a magnitude only in a field of stars of known magnitude. Orion lies on the celestial equator, so both hemispheres see it, in the evenings from December to March. The field is the box with Betelgeuse, Bellatrix, Rigel and Saiph at its corners, @fig:tel-lab-orion-field. Inside it the Bright Star Catalogue [@hoffleit1991] holds 68 stars to magnitude 6.5. This count leaves out the corners and takes two stars closer than 1 arcminute as one. The count table gives the number $N$ of these stars of magnitude $m_V$ or brighter:

| $m_V$ | 2.0 | 2.5 | 3.0 | 3.5 | 4.0 | 4.5 | 5.0 | 5.5 | 6.0 | 6.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $N$ | 2 | 3 | 4 | 5 | 7 | 10 | 21 | 30 | 44 | 68 |

Between two rows, read your limit in proportion. A count of 18 lies between 10 at 4.5 and 21 at 5.0, so the limit is $4.5 + 0.5 \times 8/11 = 4.86$.

::: figure fig:tel-lab-orion-field {fig=a1-04-lab-orion-field width=0.9}
(a) Orion, north up and east to the left, with the stars of the Bright Star Catalogue to magnitude 6.5. A brighter star has a larger dot. The stars inside the dashed box are black, as are the four corner stars, which the count leaves out. (b) The count table.
:::

Orion is not always up, so two other fields serve as ladders: you note the faintest star of the ladder that you see. The Little Dipper runs from Polaris and Kochab (2.02 and 2.08) through Pherkad (3.05). Then come $\varepsilon$, $\zeta$ and $\delta$ UMi (4.23, 4.32 and 4.36), and last $\eta$ UMi (4.95). From Vietnam the Little Dipper stands low, in the evenings from April to August. Crux runs from Acrux (0.76, two stars that look like one) through Mimosa (1.25) and Gacrux (1.63). It ends with $\delta$ Cru (2.80) and then $\varepsilon$ Cru (3.59). From Ho Chi Minh City it crosses the meridian $\qty{16}{°}$ to $\qty{22}{°}$ high, by @eq:sky-meridian-altitude. On both ladders each star needs its own correction for the air. @fig:tel-lab-setup shows the set-up under the sky of Hanoi.

::: figure fig:tel-lab-setup {fig=a1-04-lab-setup width=0.9}
The set-up, seen from the side with north to the left. It shows the phone face up on a chair, the observer with a red torch and a notebook, and a helper. The sky is that of Hanoi at 20:00 on 7 January 2027. Orion stands high in the south-east and Polaris about $\qty{22}{°}$ high in the north. Not to scale.
:::

## The lab

::: lab lab:tel-dark-sky (How dark is your sky?) {kind=home kit=phone}
*Goal.* Find the limiting magnitude of your sky at the zenith from a star count, with its uncertainty. Also record the light of the dusk until a phone can no longer read it.

*Kit.* A phone with phyphox [@staacks2018], which reads the light sensor of many Android phones in lux. On an iPhone it cannot, so do the count only. A chair, a red torch, a notebook, a pencil, a second person, and a copy of @fig:tel-lab-orion-field (a).

*Set-up.* Choose a clear night within three days of the new Moon, at a place away from street lamps and lit windows. Find the time of sunset. In a dark room, open the light sensor of phyphox and note the smallest reading above 0: this is the floor of your phone.

*Dusk part.*

1. After the Sun has set, lay the phone face up on the chair in the open. Start the light sensor and do not touch the phone.
2. Stop the record about 50 minutes after sunset and export the data.

*Count part.*

1. Stay 20 minutes in the dark so that your eyes adapt, and use only the red torch.
2. Count the stars that you see inside the box, while the helper marks each one on the map.
3. Count again after 10 minutes, and on two more nights if you can. Note the time, the weather and any lights nearby.

*Northern option: the Little Dipper.* Note the faintest star of the ladder that you see. Find its altitude and that of the next fainter star with @eq:sky-sin-h or a planetarium program.

*Southern option: Crux.* Do the same with Crux. If you see $\varepsilon$ Cru, the ladder ends: count in Orion too.

*Analysis.*

1. Plot the dusk record on a log axis against the minutes after sunset, and note the first 0.
2. Fit a line to $\log_{10} E_\mathrm{v}$ for the readings from 3 to 500 lx. Find from it how many minutes the light takes to fall a factor of 10.
3. Read the limit of each count from the table, and add $k(X - 1)$ with $k = 0.28$ at the altitude of the middle of the box. This is the limit at the zenith.
4. Give the mean of the counts with its uncertainty. For a ladder, give the range from the corrected magnitude of the faintest star that you see to that of the next star.

*A sample record.* The record below is simulated, not a measurement. The dusk is a model of the light of the Sun at each altitude under a clear sky [@schlyter2023]. To it the model adds 0.002 lx from the stars and the airglow. A model phone reads it in steps of 1 lx with a random error of 5 percent. The counts come from a model limit with a random error.

The dusk of Hanoi on 7 January 2027, with sunset at 17:30, every fifth reading:

| minutes after sunset | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $E_\mathrm{v}$ (lx) | 427 | 215 | 73 | 28 | 10 | 3 | 1 | 0 | 0 | 0 | 0 |

The line fitted to the 26 readings from 3 to 500 lx falls a factor of 10 in 11.0 minutes, @fig:tel-lab-dusk. The first 0 comes at 32 minutes, with the Sun $\qty{7.7}{°}$ below the horizon. The civil, the nautical and the astronomical twilight end with the Sun $\qty{6}{°}$, $\qty{12}{°}$ and $\qty{18}{°}$ down, at 24, 52 and 79 minutes. The phone stops 47 minutes before the night begins.

::: figure fig:tel-lab-dusk {fig=a1-04-lab-dusk width=0.9}
Simulated readings, not measurements: a model phone face up in Hanoi on 7 January 2027, every minute from sunset (17:30), on a log axis. The solid line is the fit; the open circles are readings of 0, below the floor of 0.5 lx (dotted). The dashed curve is the model of the dusk [@schlyter2023]; the marks show the Sun $\qty{6}{°}$, $\qty{12}{°}$ and $\qty{18}{°}$ down.
:::

Here are the counts of a reader in Sóc Sơn, north of Hanoi, at 21:00. The model limit is 4.6 at the zenith, with a random error of 0.25 magnitude a night:

| night | 7 January | 8 January | 9 January |
| --- | --- | --- | --- |
| altitude of Alnilam | $\qty{59.2}{°}$ | $\qty{59.8}{°}$ | $\qty{60.4}{°}$ |
| stars in the box | 7 | 18 | 10 |
| limit from the table | 4.00 | 4.86 | 4.50 |
| dimming $k(X - 1)$ | 0.046 | 0.044 | 0.042 |
| limit at the zenith | 4.05 | 4.91 | 4.54 |

Alnilam, the middle star of the belt, stands near the middle of the box. The mean is 4.50 and the standard deviation 0.43, so the uncertainty of the mean is $0.43/\sqrt{3} = 0.25$. The result $4.50 \pm 0.25$ agrees with the 4.6 of the model, and @fig:tel-lab-readers sets it beside nine other readers. The bars of the figure show the spread of the counts, not the uncertainty of the mean.

::: figure fig:tel-lab-readers {fig=a1-04-lab-readers width=0.9}
Simulated results, not measurements: the limit at the zenith for ten readers in Vietnam. Each is the mean of counts in Orion on three nights in January 2027. The bar is their spread, or 0.25 if that is larger. The hollow circles are the model values, chosen to span the reports of Globe at Night.
:::

*Your record.* Make the same tables with your own readings, and send your count to Globe at Night [@globeatnight2025]. Its web page shows eight charts of the constellation: choose the one most like your sky, and give the place, the time and the cloud. In 2025 the program had 6301 reports under a clear sky from 70 countries, 2280 in Orion and only 4 from Vietnam, @fig:tel-lab-gan-map.

::: figure fig:tel-lab-gan-map {fig=a1-04-lab-gan-map width=1}
The reports of Globe at Night in 2025 under a clear sky [@globeatnight2025] (CC BY 4.0). (a) A dot for each cell of 2 by 2 degrees with reports, shaded by the median chart. The shades mean limiting magnitude 1 to 2, 3 to 4, or 5 to 7. (b) The number of reports of each chart; the median is 3.
:::

*Doubts.* The sensor cannot read the night. Its floor of 0.5 lx is 250 times the light of a moonless sky, and $5 \times 10^7$ times that of a star of magnitude 6 [@schlyter2023]. Two people at one place count differently, and one report of Globe at Night scatters by 1.2 magnitudes about the mean of its place [@kyba2013]. The sky is brighter near the horizon, above all toward a city, so a low field reads worse than the airmass gives. The Moon, haze and a lamp at the edge of your view lower the count. At 5 stars one star more or less moves the limit by up to half a magnitude, at 40 by less than 0.1.

::: safety
Start the dusk part after sunset, and never aim the phone or your eyes at the Sun. Go out with another person, to a safe open place that you know in daylight, and do not climb onto a roof or a wall. Keep away from roads and from the edge of water. Use the red torch, watch your step, and do not leave the chair where people may trip over it.
:::
:::
