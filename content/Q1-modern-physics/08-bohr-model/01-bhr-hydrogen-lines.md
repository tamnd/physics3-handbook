---
title: The lines of hydrogen
---

Balmer's formula of Chapter 1 fits the four visible lines of hydrogen with one constant (@eq:cri-balmer). Is it a lucky fit of four numbers, or does it hold for lines that Balmer never saw? Lines in the ultraviolet and the infrared answer this. To compare them we first need a better measure of a line than its wavelength in air.

## Wave numbers in vacuum

Light slows a little in air. The refractive index of air is $n_\mathrm{air} = 1.00028$ for visible light, so a wavelength in air is shorter than in vacuum by that factor. The red line of hydrogen, H-alpha, has the wavelength $\qty{656.279}{nm}$ in air and $\qty{656.460}{nm}$ in vacuum. The two differ in the fourth figure. Spectroscopists measure the lines of the visible and the infrared in air, and they give the lines below $\qty{200}{nm}$ in vacuum, where air absorbs. Section 5 gives the refractive index of air as a function of the wavelength.

The frequency of a line does not change in air, so a rule for lines is best written with the frequency $\nu$. It is simpler still to write it with the *wave number*
$$
\tilde{\nu} = \frac{1}{\lambda_\mathrm{vac}} = \frac{\nu}{c},
$$ {#eq:bhr-wave-number}
the number of wavelengths in vacuum per unit length. Its unit is $\mathrm{m^{-1}}$; spectroscopists often use $\mathrm{cm^{-1}}$. H-alpha has $\tilde{\nu} = 1/\qty{656.460}{nm} = \qty{15233.2}{cm^{-1}}$.

::: experiment xp:bhr-lines (The lines of hydrogen in the NIST database)
The NIST Atomic Spectra Database lists the measured lines of the hydrogen atom from many sources [@kramida2026]. The file `data/Q1/nist-h-lines/extract/h-lines.csv` keeps 83 whole lines with a measured wavelength. Of these, 11 are in the far ultraviolet, between $\qty{91.8}{nm}$ and $\qty{121.6}{nm}$, with wavelengths in vacuum. Then 35 lines run from $\qty{656.279}{nm}$ in the red to $\qty{365.7}{nm}$. Another 37 run from $\qty{1875.13}{nm}$ in the infrared to $\qty{825.0}{nm}$. These lines have wavelengths in air. The uncertainties are from $\qty{0.0002}{nm}$ to $\qty{0.1}{nm}$. Each of the three groups crowds towards a short-wave edge.
:::

## Rydberg's formula

In 1890 Johannes Rydberg sorted the lines of many elements into series [@rydberg1890]. He wrote each series with the wave number, as a constant minus a term that falls with a whole number. For hydrogen, Balmer's formula becomes $\tilde{\nu} = (4/B)(1/2^2 - 1/n^2)$. The 2 in it suggests that other whole numbers may take its place. The **line spectrum of hydrogen** in @xp:bhr-lines, with its ultraviolet and infrared lines, shows that they do.

::: law law:bhr-rydberg (The Rydberg formula for hydrogen) {evidence=xp:bhr-lines lean="none: an empirical law tested by measurement; Section 2 derives it from Bohr's model"}
Each line of the hydrogen atom has a wave number in vacuum
$$
\tilde{\nu} = R_\mathrm{H}\left(\frac{1}{m^2} - \frac{1}{n^2}\right), \qquad m = 1, 2, 3, \ldots, \quad n = m + 1, m + 2, \ldots,
$$ {#eq:bhr-rydberg}
with one constant $R_\mathrm{H}$ for all the lines. The formula holds to about one part in $10^5$. Lines with the same $m$ form a series.
:::

This law is the **Rydberg formula**. Take $R_\mathrm{H}$ from H-alpha, the line with $m = 2$ and $n = 3$. Then $R_\mathrm{H} = 36/(5 \times \qty{656.4603}{nm}) = \qty{1.096791e7}{m^{-1}}$. This one number gives every other line. H-beta, H-gamma, H-delta and H-epsilon come out within 9 parts in a million of the measured lines in air. The infrared line with $m = 3$ and $n = 5$ comes out at $\qty{1281.798}{nm}$ in air, and NIST gives $\qty{1281.8072(8)}{nm}$. So the formula holds far beyond the four lines that Balmer fitted, to five figures or better.

::: example ex:bhr-lyman-alpha (The wavelength of Lyman-alpha)
Predict the strongest line of hydrogen, with $m = 1$ and $n = 2$, from $R_\mathrm{H} = \qty{1.096791e7}{m^{-1}}$.

By @eq:bhr-rydberg, $\tilde{\nu} = R_\mathrm{H}(1 - 1/4) = \frac{3}{4}R_\mathrm{H} = \qty{8.2259e6}{m^{-1}}$. So $\lambda = 4/(3R_\mathrm{H}) = \qty{121.567}{nm}$, in the far ultraviolet. NIST gives $\qty{121.56701(21)}{nm}$ in vacuum. A constant taken from a red line predicts a line five times shorter to within 3 parts in a million.
:::

## The series

Each value of $m$ gives a family of lines, and each family carries the name of its finder. The lines with $m = 1$ are the Lyman series, in the far ultraviolet. The Balmer series has $m = 2$, and the Paschen series, with $m = 3$, is in the infrared. The series of Brackett ($m = 4$) and of Pfund ($m = 5$) lie further in the infrared, @fig:bhr-series. Each series begins with its longest wavelength, the line with $n = m + 1$. As $n$ grows, $1/n^2$ falls to zero, and the lines crowd towards the *series limit* $\tilde{\nu} = R_\mathrm{H}/m^2$.

| Series | $m$ | Found | Region | First line (vacuum) | Limit (vacuum) |
| --- | --- | --- | --- | --- | --- |
| Lyman | 1 | 1906 | far ultraviolet | $\qty{121.57}{nm}$ | $\qty{91.175}{nm}$ |
| Balmer | 2 | 1885 | visible | $\qty{656.46}{nm}$ | $\qty{364.70}{nm}$ |
| Paschen | 3 | 1908 | infrared | $\qty{1875.6}{nm}$ | $\qty{820.58}{nm}$ |
| Brackett | 4 | 1922 | infrared | $\qty{4052.2}{nm}$ | $\qty{1458.8}{nm}$ |
| Pfund | 5 | 1924 | infrared | $\qty{7459.8}{nm}$ | $\qty{2279.4}{nm}$ |

The wavelengths of the table come from @eq:bhr-rydberg with $R_\mathrm{H}$ from H-alpha. The Lyman, Balmer and Paschen series do not overlap. From $m = 3$ on, each series reaches into the next one: the Brackett lines begin at $\qty{4052}{nm}$ and end at $\qty{1459}{nm}$, inside the Paschen range (@exr:bhr-overlap).

::: figure fig:bhr-series {fig=q1-08-series width=1 alt="Five horizontal rows of short vertical ticks above a logarithmic wavelength axis from 80 nm to 10000 nm. The rows are labelled Lyman, Balmer, Paschen, Brackett and Pfund from top to bottom. In each row the ticks start at a long-wave first line and crowd to the left towards a dashed mark, the limit of the series. The Lyman row lies between 91 and 122 nm, the Balmer row between 365 and 656 nm, the Paschen row between 821 and 1876 nm, the Brackett row between 1459 and 4052 nm and the Pfund row between 2279 and 7460 nm. A shaded band from 380 to 750 nm is labelled visible."}
The five series of hydrogen with $m = 1$ to 5 on one logarithmic axis of the wavelength in vacuum, from @eq:bhr-rydberg with $n$ up to 30. Each series crowds towards its limit (dashed). Only the Balmer series lies in the visible band (shaded); from $m = 3$ on the series overlap.
:::

::: example ex:bhr-balmer-limit (The limit of the Balmer series)
Find the limit of the Balmer series in vacuum and in air.

With $m = 2$ and $n \to \infty$, @eq:bhr-rydberg gives $\tilde{\nu} = R_\mathrm{H}/4$, so $\lambda = 4/R_\mathrm{H} = \qty{364.700}{nm}$ in vacuum. At this wavelength $n_\mathrm{air} = 1.000285$, so the limit in air is $\qty{364.700}{nm}/1.000285 = \qty{364.596}{nm}$. Chapter 1 found Balmer's constant $B = \qty{364.599}{nm}$ in air from H-alpha (@fig:cri-balmer). The limit is $B$, because $B = 4/R_\mathrm{H}$. The two values differ by $\qty{0.003}{nm}$, since the index of air is a little larger at $\qty{365}{nm}$ than at $\qty{656}{nm}$.
:::

## The Ritz combination principle

In 1908 Walther Ritz noticed a rule that holds for the lines of many atoms [@ritz1908]. Write each line as a difference of two *terms*. For hydrogen the terms are $T_n = R_\mathrm{H}/n^2$, and each line is $\tilde{\nu} = T_m - T_n$. If two lines share a term, their difference is again a difference of two terms. So the difference of two lines is often a line as well. This is the **Ritz combination principle**:
$$
\tilde{\nu}_{mn} = T_m - T_n = (T_k - T_n) - (T_k - T_m) = \tilde{\nu}_{kn} - \tilde{\nu}_{km},
$$ {#eq:bhr-ritz}
with $k < m < n$. Here $\tilde{\nu}_{mn}$ is the line between the terms $m$ and $n$, @fig:bhr-ritz. In the same year Friedrich Paschen found two lines of hydrogen in the infrared, near $\qty{1875}{nm}$ and $\qty{1282}{nm}$ [@paschen1908]. They are the first two lines with $m = 3$.

::: example ex:bhr-ritz-paschen (Paschen-alpha from two Balmer lines)
Predict the first Paschen line from the measured lines H-alpha, $\qty{656.279(3)}{nm}$ in air, and H-beta, $\qty{486.135(5)}{nm}$ in air.

Convert to vacuum first: H-alpha is at $\qty{656.460}{nm}$ and H-beta at $\qty{486.271}{nm}$, so $\tilde{\nu}_\alpha = \qty{15233.21}{cm^{-1}}$ and $\tilde{\nu}_\beta = \qty{20564.67}{cm^{-1}}$. H-alpha is $T_2 - T_3$ and H-beta is $T_2 - T_4$, so their difference is $T_3 - T_4 = \qty{5331.46}{cm^{-1}}$. That gives $\lambda = \qty{1875.66}{nm}$ in vacuum, or $\qty{1875.15}{nm}$ in air with $n_\mathrm{air} = 1.000273$. The uncertainties of the two lines add in quadrature, to $\qty{0.22}{cm^{-1}}$, or $\qty{0.08}{nm}$. NIST gives $\qty{1875.13(10)}{nm}$ in air, $\qty{0.02}{nm}$ away.
:::

::: figure fig:bhr-ritz {fig=q1-08-ritz width=1 alt="A horizontal axis of the wave number from 0 to 21000 per centimetre. Two arrows start at zero. The upper one, labelled H beta, ends at 20565. The lower one, labelled H alpha, ends at 15233. A third arrow, labelled Paschen alpha, continues the lower row from the tip of H alpha to 20565, and its length is marked 5331 per centimetre. A dotted vertical line joins the tips of the H beta and Paschen alpha arrows."}
The Ritz combination principle with three lines of hydrogen. The wave number of H-beta is the sum of those of H-alpha and of Paschen-alpha, because each line is a difference of two terms (@eq:bhr-ritz).
:::

The principle makes a spectrum much simpler. Hydrogen has a few terms, one for each whole number $n$, and the lines are their differences. A table of terms is far shorter than a table of lines. But no one knew in 1908 what a term was. Section 2 shows that a term is an energy of the atom, divided by $hc$.

::: check chk:bhr-hydrogen-lines
1. A line has the wavelength $\qty{500.000}{nm}$ in air, where $n_\mathrm{air} = 1.000279$. What is its wavelength in vacuum, and its wave number in $\mathrm{cm^{-1}}$?
2. What is the longest wavelength of the Lyman series, and why is there no Lyman line at $\qty{150}{nm}$?
3. The lines H-alpha and H-beta share the term $T_2$. Which line has the wave number $T_3 - T_4$, and in which series is it?
:::
