---
title: "The milestone: Balmer lines against NIST"
---

The question of this chapter asked whether we can compute the lines of hydrogen to four figures. We now have every piece: the constant $R_\mathrm{H}$ with the reduced mass, Bohr's formula for the lines, and a rule for the light in air. This section computes the four visible lines from the constants and puts them beside the measured lines. This is the second half of the milestone of this volume; the first half was the Planck constant of Chapter 4. The model passes, and the small gap that remains has a cause that we can name.

## Four lines in vacuum

Start from the constants of CODATA 2022 [@mohr2025] and keep every figure until the end. By @eq:bhr-rm, $R_\mathrm{H} = R_\infty/(1 + m_\mathrm{e}/m_\mathrm{p}) = \qty{10967758.340}{m^{-1}}$. The Balmer lines end on $n = 2$, so by @eq:bhr-lines their wavelengths in vacuum are
$$
\lambda_\mathrm{vac} = \frac{1}{R_\mathrm{H}}\left(\frac{1}{4} - \frac{1}{n^2}\right)^{-1}.
$$ {#eq:bhr-balmer-vac}
For $n = 3$, 4, 5 and 6 this gives $\qty{656.4696}{nm}$, $\qty{486.2738}{nm}$, $\qty{434.1730}{nm}$ and $\qty{410.2935}{nm}$. The uncertainty of $R_\infty$ is $1.1 \times 10^{-12}$, and the ratio $m_\mathrm{e}/m_\mathrm{p}$ is known even better. So these four numbers are fixed far beyond the figures shown. Any gap to the measured lines belongs to the model, not to the constants.

## From vacuum to air

The measured lines are given in air, so the computed ones must be brought into air first. The **air wavelength** of a line is its wavelength in standard dry air, $\lambda_\mathrm{air} = \lambda_\mathrm{vac}/n_\mathrm{air}$. Standard air has the temperature $\qty{15}{°C}$, the pressure $\const{atm}$ and 0.03 percent of carbon dioxide. Its index changes with the wavelength, @fig:bhr-air-index. Bengt Edlén fitted it in 1966 [@edlen1966]:
$$
(n_\mathrm{air} - 1) \times 10^8 = 8342.13 + \frac{2406030}{130 - \sigma^2} + \frac{15997}{38.9 - \sigma^2},
$$ {#eq:bhr-edlen}
where $\sigma = 1/\lambda_\mathrm{vac}$ is the wave number in $\mathrm{\mu m}^{-1}$. The NIST database uses a later fit by Peck and Reeder [@peck1972]. At the four Balmer lines the two fits differ by at most 2 parts in $10^9$.

::: figure fig:bhr-air-index {fig=q1-08-air-index width=1 alt="Two panels against the wavelength in vacuum from 200 nm to 2000 nm on a logarithmic axis. Panel (a): the refractive index of air minus 1, in units of ten to the minus 4, falls from 3.24 at 200 nm to 2.76 at 656 nm and levels off near 2.73. Panel (b): the vacuum wavelength minus the air wavelength, in nanometres, rises from 0.065 at 200 nm through 0.181 at 656 nm to 0.546 at 2000 nm. Four dots on each curve mark the Balmer lines from 410 nm to 656 nm."}
The refractive index of standard air by @eq:bhr-edlen. (a) $n_\mathrm{air} - 1$ against the wavelength in vacuum. (b) The difference $\lambda_\mathrm{vac} - \lambda_\mathrm{air}$, which grows nearly in proportion to $\lambda$. Dots: the four Balmer lines.
:::

::: example ex:bhr-halpha-air (H-alpha in air from its vacuum value)
Convert the computed H-alpha, $\lambda_\mathrm{vac} = \qty{656.4696}{nm}$, to air.

The wave number is $\sigma = 1/(\qty{0.6564696}{\micro m}) = \qty{1.523299}{\micro m^{-1}}$, so $\sigma^2 = \qty{2.32044}{\micro m^{-2}}$. Then @eq:bhr-edlen gives $(n_\mathrm{air} - 1) \times 10^8 = 8342.13 + 18844.15 + 437.31 = 27623.6$. So $n_\mathrm{air} = 1.000276236$, and $\lambda_\mathrm{air} = \qty{656.4696}{nm}/n_\mathrm{air} = \qty{656.2883}{nm}$. The air shortens the line by $\qty{0.1813}{nm}$, in the fourth figure. At $\qty{20}{°C}$ the index is lower, and the line would be longer by about $\qty{0.003}{nm}$. Tables use standard air for this reason.
:::

## The comparison

::: lab lab:bhr-milestone (The four Balmer lines against NIST) {kind=data data=nist-h-lines}
*Goal.* Compare the four visible lines of Bohr's model, with the reduced mass, with the measured lines. Decide whether the gaps are larger than the errors of measurement.

*Data.* The file `data/Q1/nist-h-lines/extract/h-lines.csv` gives the observed air wavelengths of the Balmer lines and their standard uncertainties [@kramida2026]. The model needs only the constants of `constants.yaml`.

*Analysis.*

1. Compute the four vacuum wavelengths with @eq:bhr-balmer-vac, and convert them to air with @eq:bhr-edlen.
2. For each line form the residual, computed minus measured, divided by the measured wavelength.
3. Divide each residual by the relative uncertainty of the measured line. The constants add nothing to it.

*Results.* @tbl:bhr-milestone gives the four lines, and @fig:bhr-milestone plots the residuals. Each computed line agrees with the measured one within one unit of the fifth significant figure. That is better than the four figures that the question asked for. But all four computed lines are too long, by 6 to 14 parts in a million. For H-gamma and H-delta the residual is 6.3 and 7.2 times the uncertainty of the measurement.

*Doubts.* Four residuals of one sign, two of them far outside their errors, do not come from chance. So the model misses something at the level of $10^{-5}$. The air formula cannot be the cause, because it is good to a few parts in $10^9$. The measured lines are not single lines either, as the next part shows. So the comparison asks which point of a broad line a measurement reports.
:::

| Line | $\lambda_\mathrm{vac}$, Bohr (nm) | $\lambda_\mathrm{air}$, Bohr (nm) | $\lambda_\mathrm{air}$, NIST (nm) | Residual (ppm) | Uncertainty (ppm) |
| --- | --- | --- | --- | --- | --- |
| H-alpha | 656.4696 | 656.2883 | 656.279(3) | 14.2 | 4.6 |
| H-beta | 486.2738 | 486.1380 | 486.135(5) | 6.1 | 10.3 |
| H-gamma | 434.1730 | 434.0510 | 434.0472(6) | 8.7 | 1.4 |
| H-delta | 410.2935 | 410.1777 | 410.1734(6) | 10.6 | 1.5 |

: The milestone. The Balmer lines of Bohr's model with the reduced mass, in vacuum and in standard air. They are compared with the observed lines of NIST [@kramida2026]. The residual is computed minus measured, in parts per million of the wavelength. The last column is the standard uncertainty of the measured line. {#tbl:bhr-milestone}

::: figure fig:bhr-milestone {fig=q1-08-milestone width=1 alt="A plot of the residual in parts per million, from minus 20 to 20, for the four lines H alpha, H beta, H gamma and H delta, with a dashed line at zero. Filled dots labelled Bohr with reduced mass lie at 14.2, 6.1, 8.7 and 10.6, with error bars of 4.6, 10.3, 1.4 and 1.5. Open squares labelled centre of the fine structure lie at 0.8, minus 5.1, minus 2.0 and 0.2, with the same error bars."}
The residuals of @tbl:bhr-milestone (dots), with the error bars of the measured lines. Squares: the same comparison for the centre of the fine structure of each line. The centres come from the NIST levels of hydrogen (data set `nist-levels`) and the strengths of the components.
:::

## What is left: the fine structure

The electron of the ground state moves at $v_1 = \alpha c$, about $c/137$. Relativity changes its energy by a share of order $(v/c)^2 = \alpha^2$, about $5 \times 10^{-5}$. In 1916 Arnold Sommerfeld added relativity and elliptic orbits to Bohr's model [@sommerfeld1916]. Each level $n$ splits into a few levels that lie close together, the fine structure. In 1947 Willis Lamb and Robert Retherford found a further small shift, which needs quantum electrodynamics [@lamb1947]. The NIST database gives all these levels (data set `nist-levels`).

H-alpha therefore consists of seven lines, @fig:bhr-fine-structure. They spread over $\qty{0.020}{nm}$. All of them lie at shorter wavelengths than Bohr's line. The level $n = 2$ is pulled down more than the level $n = 3$, so each jump gives a little more energy. At room temperature the motion of the atoms smears each line over about $\qty{0.008}{nm}$. Then the seven lines merge into two peaks $\qty{0.014}{nm}$ apart. Urey saw this doublet on his plates as a separation of about $\qty{0.016}{nm}$ [@urey1932].

::: figure fig:bhr-fine-structure {fig=q1-08-fine-structure width=1 alt="A plot against the wave number minus Bohr's wave number of H alpha, from minus 0.2 to 0.6 per centimetre. Seven vertical sticks have heights from 0.01 to 1: the tallest stands at 0.073 and the second tallest, 0.56, at 0.403, with smaller sticks at minus 0.061, 0.037, 0.259, 0.305 and 0.368. A smooth curve over them has two peaks near 0.07 and 0.39. A dashed line at 0 is labelled Bohr, and a dashed line at 0.216 is labelled NIST."}
The seven components of H-alpha from the NIST levels of hydrogen (data set `nist-levels`). Their relative strengths come from the theory of Volume Q2, for upper levels filled in proportion to their numbers of states. Curve: the sum of the components, each widened by the motion of atoms at $\qty{300}{K}$. Bohr's line with the reduced mass lies at 0. The observed line of NIST lies at $\qty{0.216}{cm^{-1}}$, near the centre of the curve.
:::

The measured wavelength of a blend like this is close to its centre, the mean of the components weighted by their strengths. For H-alpha the centre lies at $\qty{656.2795}{nm}$ in air, 13.4 parts in a million shorter than Bohr's line. For the other three lines the shift is 11.3, 10.7 and 10.4 parts in a million. The centres agree with the measured lines within 1.5 times their uncertainties, as the squares of @fig:bhr-milestone show. So the fine structure accounts for the gap of Bohr's model at this level.

This agreement explains the gap, but it is not a new test. The NIST levels of hydrogen come from the Dirac equation and quantum electrodynamics, fitted to the best measured lines. The strengths assume that the upper levels are filled in proportion to their numbers of states. A discharge tube need not do that. Volume Q2 derives the fine structure from the Schrödinger equation with corrections for relativity.

::: check chk:bhr-milestone
1. Compute $\lambda_\mathrm{vac}$ of H-beta from $R_\mathrm{H}$ with @eq:bhr-balmer-vac.
2. The index of air at $\qty{486}{nm}$ is $1.000279$. What is the air wavelength of the line of question 1?
3. Why do all four residuals of @tbl:bhr-milestone have the same sign?
:::
