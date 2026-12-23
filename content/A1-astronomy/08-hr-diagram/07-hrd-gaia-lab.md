---
title: "Lab: an HR diagram from Gaia"
---

@fig:hrd-gaia-100pc came from the archive of Gaia as counts on a grid, ready to draw. This lab draws the diagram again from the stars themselves. You take a random sample of the stars within $\qty{100}{pc}$ and turn each magnitude and parallax into an absolute magnitude with its error. Then you choose which stars to trust, and the lab shows how the choice changes the diagram.

## From the catalogue to a sample

Gaia DR3 lists 1 811 709 771 sources [@vallenari2023]. A parallax above 10 mas puts a source within $\qty{100}{pc}$, and 574 531 sources pass that test. Their rows would fill about 55 MB, too much for the data of a book, so the lab uses a random part of them. Gaia gives each source a number `random_index`, a random shuffle of the whole numbers from 0 to 1 811 709 770. The sources with `random_index` below 40 000 000 are a random 2.21 percent of the catalogue. Within $\qty{100}{pc}$ they are 12 665 sources, the data set `gaia-dr3-100pc`. The query to the archive is two lines of ADQL, its query language:

```text
SELECT source_id, parallax, parallax_error, phot_g_mean_mag, bp_rp, ruwe
FROM gaiadr3.gaia_source WHERE parallax > 10 AND random_index < 40000000
```

The query is exact, so it returns the same rows each time. A random sample keeps the shape of the diagram. Each kind of star appears in it with the same share as in the whole, within the scatter of counting. Of the 12 665 sources, 1654 have no colour, and 27 of these have no $G$ either. That leaves 11 011 stars with both. @fig:hrd-lab-flow shows the steps from the catalogue to the diagram.

::: figure fig:hrd-lab-flow {fig=a1-08-lab-flow width=0.8}
The steps of the lab, from the catalogue of Gaia DR3 [@vallenari2023] to the diagram. The archive makes the first three cuts, and the program of the reader makes the rest. The counts are those of the data set `gaia-dr3-100pc` and of the simulation `hrdiagram`.
:::

## The absolute magnitude and its error

The magnitude $G$ and the parallax give the absolute magnitude by the distance modulus of @eq:dst-distance-modulus. With $d = 1000/\varpi$ in parsecs for $\varpi$ in mas, it reads
$$ M_G = G + 5 \log_{10} \varpi - 10 . $$ {#eq:hrd-gaia-mg}
We take off no dust, which dims a star within $\qty{100}{pc}$ by a few hundredths of a magnitude.

For most of these stars the error of $G$ is a few thousandths of a magnitude, so the error of $M_G$ comes from the parallax. A small change $\delta\varpi$ moves $\log_{10} \varpi$ by $\delta\varpi/(\varpi \ln 10)$. The error of the absolute magnitude is therefore
$$ \sigma_{M_G} = \frac{5}{\ln 10}\,\frac{\sigma_\varpi}{\varpi} \approx 2.17\,\frac{\sigma_\varpi}{\varpi} . $$ {#eq:hrd-gaia-error}
It depends only on the relative error of the parallax. A parallax known to 10 percent gives $\sigma_{M_G} = 0.22$ mag, and one known to 1 percent gives 0.022 mag. The formula is the first order: for a large relative error the true range of $M_G$ is lopsided, longer on the bright side. At 10 percent the two sides are 0.23 and 0.21 mag, close to the 0.22 mag of the first order.

::: example ex:hrd-gaia-star (A star like the Sun)
The star Gaia DR3 4333742711723764224 of the sample has $G = 7.7858$, $\varpi = 23.4505$ mas and $\sigma_\varpi = 0.0237$ mas. Find its absolute magnitude and the error.

By @eq:hrd-gaia-mg,
<!-- phb:allow N002 the check reads log_10 as the natural log in the absolute magnitude of the star -->
$$ M_G = 7.7858 + 5 \log_{10} 23.4505 - 10 = 7.7858 + 6.8508 - 10 = 4.637 . $$
The relative error of the parallax is $0.0237/23.4505 = 0.00101$, so by @eq:hrd-gaia-error
$$ \sigma_{M_G} = 2.17 \times 0.00101 = 0.0022 . $$
The star lies at $1000/23.4505 = \qty{42.6}{pc}$, and its colour is $G_\mathrm{BP} - G_\mathrm{RP} = 0.777$. Its $M_G$ is within 0.002 of the value 4.635 of the Sun [@pecaut2013].
:::

## Which stars to trust

A faint source near the limit of Gaia has a parallax of low precision. Its distance $1/\varpi$ is biased, @fig:dst-inverse-bias, and its $M_G$ has a large error. The usual cure is a cut on the relative error: keep a star only if $\sigma_\varpi/\varpi$ is below some fraction. With 10 percent, the error of $M_G$ stays below 0.22 mag. Of the 11 011 stars, 7765 pass. @fig:hrd-lab-diagram shows the stars that pass and those that fail.

::: figure fig:hrd-lab-diagram {fig=a1-08-lab-diagram width=1 interactive=hrd-gaia-cut}
One star in six of the 11 011 stars of the lab with $G$ and a colour, from Gaia DR3 [@vallenari2023]. Dark dots pass the cut $\sigma_\varpi/\varpi < 0.1$, and light grey dots fail it. The red bars are $\pm\sigma_{M_G}$ of @eq:hrd-gaia-error where it is above 0.05 mag. The white dwarfs lie below the dashed line $M_G = 10 + 2.5\,(G_\mathrm{BP} - G_\mathrm{RP})$. The ring marks the Sun, a G2 V star [@pecaut2013].
:::

## The lab

::: lab lab:hrd-gaia (An HR diagram from Gaia DR3) {kind=data data=gaia-dr3-100pc}
*Goal.* Draw the HR diagram of a random sample of the stars within $\qty{100}{pc}$ from Gaia DR3, with the error of each absolute magnitude. Find the place of the Sun, the width of the main sequence and the effect of the cut on the parallax.

*Data.* The file `sample-100pc.csv` of the data set `gaia-dr3-100pc` holds the 12 665 sources of the query above [@vallenari2023; @riello2021]. Each row gives the position, `parallax` and `parallax_error` in mas, the magnitudes $G$, $G_\mathrm{BP}$ and $G_\mathrm{RP}$, the colour `bp_rp` and `ruwe`. The last one tells how well the motion of a single star fits the track of the source on the sky. It is near 1 for a good fit. For the comparison, the data set `gaia-dr3-hyades` holds the members of the Hyades of @lab:dst-hyades [@babusiaux2018].

*Method.* (1) Keep the rows that have $G$, a colour and a positive parallax. (2) Keep the stars with $\sigma_\varpi < 0.1\,\varpi$. (3) Find $M_G$ by @eq:hrd-gaia-mg and $\sigma_{M_G}$ by @eq:hrd-gaia-error. (4) Plot $M_G$ down the page against $G_\mathrm{BP} - G_\mathrm{RP}$, with the error bars. (5) Sort the stars with the borders of @fig:hrd-gaia-100pc. A star is a white dwarf if $M_G > 10 + 2.5\,(G_\mathrm{BP} - G_\mathrm{RP})$, and a giant if $M_G < 2.5$ and $G_\mathrm{BP} - G_\mathrm{RP} > 0.8$; the rest form the main sequence. (6) Take the stars of the main sequence within 0.05 of the colour of the Sun, 0.823. Find the median and the 16th and 84th percentiles of their $M_G$. (7) Repeat steps 2 and 5 for the cuts 1, 2, 5 and 20 percent. A spreadsheet can do all of it, and the simulation `hrdiagram` below does it in Go.

*Results.* The cut keeps 7765 stars: 6523 on the main sequence, 1218 white dwarfs and 24 giants. The median error $\sigma_{M_G}$ is 0.0084 mag, and the largest is 0.217 mag, at the edge of the cut. The main sequence runs as a narrow band from $M_G \approx 1$ at the blue end to $M_G \approx 15$ at the red end. Within 0.05 of the colour of the Sun lie 146 stars of the main sequence. Their $M_G$ has the median 4.63, with the 16th and 84th percentiles at 3.99 and 4.94. The Sun, at 4.635, sits in the middle of the band.

The two percentiles lie 0.47 mag on each side of the middle of the band. The median error of these 146 stars is 0.003 mag, about 150 times smaller. So the width is real: the stars differ, and the errors do not make the band. The stars of the field mix many ages and compositions. Some are also pairs that Gaia sees as one source, and an equal pair is $2.5 \log_{10} 2 = 0.75$ mag brighter than one of its stars.

The cut changes the diagram, most of all below the main sequence. The table gives the numbers for five cuts.

| $\sigma_\varpi/\varpi$ below | kept | main sequence | white dwarfs | giants | median $\sigma_{M_G}$ (mag) |
| --- | --- | --- | --- | --- | --- |
| 0.01 | 5381 | 5192 | 169 | 20 | 0.0047 |
| 0.02 | 6019 | 5730 | 265 | 24 | 0.0055 |
| 0.05 | 6515 | 6099 | 392 | 24 | 0.0062 |
| 0.1 | 7765 | 6523 | 1218 | 24 | 0.0084 |
| 0.2 | 10479 | 7246 | 3209 | 24 | 0.0196 |

From the cut of 5 percent to that of 10 percent, 1250 stars join. Of these, 826 fall below the line of the white dwarfs. They do not join the thin band of the white dwarfs. They fill a patch between it and the main sequence, near $M_G = 15$ and colours 1 to 3: the dark dots with bars in @fig:hrd-lab-diagram. The 1250 stars that join have a median $G$ of 19.7, near the faint limit of Gaia, and 952 of them have `ruwe` above 1.4, a poor fit. Many of them are not near stars at all, but faint distant sources whose parallax and colour take in the light of a neighbour [@babusiaux2018].

At 5 percent the white dwarfs make 6.0 percent of the stars kept, close to the 5 to 6 percent of @fig:hrd-gaia-100pc. That diagram removes the smear with cuts on the photometry, not with a tighter cut on the parallax. A tighter cut has its own price: at 1 percent the faint true white dwarfs go first, and their share falls to 3.1 percent. Every cut trades the clean stars it keeps against the true stars it loses.

*Comparison.* The Hyades give a test, @fig:hrd-lab-hyades. Of the 515 members of @lab:dst-hyades, 510 have $G$ and a colour, all with the parallax known to better than 3 percent. Their largest $\sigma_{M_G}$ is 0.055 mag. They make a main sequence from $M_G \approx 1$ down to colour 4.4 near $M_G = 14.5$, with 2 giants and 9 white dwarfs. At a given colour they spread by about 0.16 mag on each side of their median, a third of the width of the field. Each star has its own parallax, so the depth of the cluster does not widen the band. The stars of the cluster were born together, so they share one age and one composition. Their band follows the upper edge of the band of the field.

::: figure fig:hrd-lab-hyades {fig=a1-08-lab-hyades width=1}
The 510 members of the Hyades with $G$ and a colour, from the data set `gaia-dr3-hyades` [@babusiaux2018; @vallenari2023]. They lie over the field stars of @fig:hrd-lab-diagram that pass the cut. The Hyades make a narrower main sequence along the upper edge of the band of the field, with 2 giants and 9 white dwarfs. The ring marks the Sun [@pecaut2013].
:::

*What the method cannot do.* Gaia sees stars down to about $G = 21$. At $\qty{100}{pc}$ that is $M_G = 21 - 5 = 16$, so the faintest red dwarfs and the coolest white dwarfs drop out of the far part of the sphere. A cut on $\sigma_\varpi/\varpi$ removes faint stars first, so it favours the near and bright ones. The lab also leaves out the dust and the zero point of the parallax, about 0.02 mas, 0.2 percent of a parallax of 10 mas.
:::

::: simulation sim:hrd-hrdiagram (The diagram by a program) {sim=hrdiagram}
The program `hrdiagram` reads the sample and the members of the Hyades and finds $M_G$ and $\sigma_{M_G}$ for each star. It applies a cut and sorts the stars into the three groups. Its output holds the stars of @fig:hrd-lab-diagram, the members of @fig:hrd-lab-hyades and the table of cuts. Its tests check @eq:hrd-gaia-mg at 10 and 100 pc and the first-order error against the exact range. They also check every count of this lab. On the site, @fig:hrd-lab-diagram moves the cut from 0.5 to 30 percent with the same numbers.
:::
