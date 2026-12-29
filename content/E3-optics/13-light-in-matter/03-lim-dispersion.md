---
title: Dispersion of glass and water
---

One resonance gives the right shape of $n(\lambda)$ in the visible, but it fails in the infrared (@sec:lim-resonance-glass). Glass makers need the index to five decimals over the whole range where a glass is clear. How do they describe it, and what does a single number such as the Abbe number tell us about the electrons?

## Cauchy's formula

In 1836 Cauchy proposed a series in powers of $1/\lambda^2$ for the index [@cauchy1836]. Its first two terms are
$$ n = A + \frac{B_\mathrm{c}}{\lambda^2} , $$ {#eq:lim-cauchy}
with two constants $A$ and $B_\mathrm{c}$ for each material. The model of electrons on springs shows where the formula comes from.

::: derivation der:lim-cauchy (Cauchy's formula from one resonance)
Start from @eq:lim-one-term and take $\lambda$ much longer than $\lambda_0$. Then $\lambda_0^2/\lambda^2$ is small, and $1/(1 - \lambda_0^2/\lambda^2) \approx 1 + \lambda_0^2/\lambda^2$. So
$$ n^2 \approx 1 + B + \frac{B\lambda_0^2}{\lambda^2} . $$
Write $n_\infty = \sqrt{1 + B}$, the index for long waves in this model. The last term is small next to $n_\infty^2$, and $\sqrt{a^2 + \epsilon} \approx a + \epsilon/(2a)$. This gives
$$ n \approx n_\infty + \frac{B\lambda_0^2}{2n_\infty}\,\frac{1}{\lambda^2} , $$
which is @eq:lim-cauchy with $A = n_\infty$ and $B_\mathrm{c} = B\lambda_0^2/(2n_\infty)$.
:::

For N-BK7, $B = 1.2646$ and $\lambda_0 = \qty{97.5}{nm}$ give $A = 1.5049$ and $B_\mathrm{c} = 0.00400\ \mu\mathrm{m}^2$. A direct fit of @eq:lim-cauchy through the F and C lines gives $A = 1.50453$ and $B_\mathrm{c} = 0.00422\ \mu\mathrm{m}^2$. It predicts $n_\mathrm{d} = 1.51675$, against the measured 1.51680. In the visible Cauchy's two terms are as good as one resonance. They fail in the same place, the infrared. At \qty{1014}{nm} the fit is $0.0013$ too high, and at \qty{1550}{nm} it is $0.0056$ too high.

## Sellmeier's formula

In 1871 Sellmeier explained the strange order of colours that some dyes give in a prism. He gave the molecules their own frequencies of vibration [@sellmeier1871]. His formula for the index is a sum of terms like @eq:lim-one-term, one for each resonance:
$$ n^2 - 1 = \sum_i \frac{B_i\lambda^2}{\lambda^2 - C_i} . $$ {#eq:lim-sellmeier}
This is the **Sellmeier equation**. Each term has a strength $B_i$ and a constant $C_i = \lambda_i^2$, the square of the wavelength of its resonance. The catalogues of glass makers give three terms for each glass [@schott2017catalogue].

| Material | $\lambda_1$ | $\lambda_2$ | $\lambda_3$ | Source |
| --- | --- | --- | --- | --- |
| N-BK7 | \qty{77.5}{nm} | \qty{141.5}{nm} | \qty{10.18}{\mu m} | [@schott2014nbk7] |
| fused silica | \qty{68.4}{nm} | \qty{116.2}{nm} | \qty{9.90}{\mu m} | [@malitson1965] |
| N-SF11 | \qty{114.8}{nm} | \qty{249.6}{nm} | \qty{12.46}{\mu m} | [@schott2017catalogue] |

: The resonances of three Sellmeier fits, $\lambda_i = \sqrt{C_i}$. Daimon and Masumura fit water at \qty{20}{°C} with four terms, at \qty{71.4}{nm}, \qty{135.0}{nm}, \qty{161.9}{nm} and \qty{3.27}{\mu m} [@daimon2007]. {#tbl:lim-resonances}

Two terms of each glass lie in the ultraviolet. They stand for the absorption bands of the electrons. The third term lies near \qty{10}{\mu m}, in the infrared. It stands for the vibration of the heavy atoms, which absorb strongly there. For water the last term lies near \qty{3}{\mu m}, where the bond between oxygen and hydrogen vibrates.

The infrared term is what one resonance lacked. Below its own wavelength, $\lambda^2 - C_3$ is negative, so the term is negative. At \qty{1550}{nm} the third term of N-BK7 adds $-0.0240$ to $n^2$, which lowers $n$ by $0.0080$ (@fig:lim-sellmeier). That is about the size of the miss of one resonance in @sec:lim-resonance-glass.

::: figure fig:lim-sellmeier {fig=e3-13-sellmeier width=1}
The Sellmeier equation for real materials. (a) The index of N-BK7 and fused silica from \qty{0.3}{\mu m} to \qty{1.6}{\mu m}, and of water to \qty{1.13}{\mu m}, where its fit ends, from @eq:lim-sellmeier with the coefficients of the data set `refractive-index`. The dots are the indices of its table, at 14 wavelengths from \qty{404.7}{nm} to \qty{1550}{nm} for the glasses and at 12 for water. (b) The three terms of N-BK7, $B_i\lambda^2/(\lambda^2 - C_i)$, against the wavelength. The two ultraviolet terms fall slowly towards their values at long wavelengths, $B_1$ and $B_2$. The infrared term is negative and grows in size with the wavelength.
:::

The fitted terms are not measured resonances. They stand for many absorption bands, as one resonance did, and the formula holds only inside the range where it was fitted. SCHOTT fits N-BK7 between \qty{0.3}{\mu m} and \qty{2.5}{\mu m} [@schott2014nbk7]. Near a resonance the formula diverges, while a real material absorbs. Inside the window, though, the indices of the data sheet follow from the three terms to the last of their five decimals.

## The Abbe number

Chapter 3 met the **Abbe number**, which measures how much the index changes from blue to red (@eq:lns-abbe). A large $V_\mathrm{d}$ means a small spread of the colours.

::: example ex:lim-bk7-abbe (The Abbe number of N-BK7)
The data sheet of N-BK7 gives $n_\mathrm{F} = 1.52238$, $n_\mathrm{d} = 1.51680$ and $n_\mathrm{C} = 1.51432$ [@schott2014nbk7]. Find $V_\mathrm{d}$, and find how much the rounding of the indices can change it.

*Estimate.* The index drops by about 0.008 from blue to red, and $n_\mathrm{d} - 1 \approx 0.5$. So $V_\mathrm{d} \approx 0.5/0.008 \approx 60$.

*Solution.* By @eq:lns-abbe,
$$ V_\mathrm{d} = \frac{1.51680 - 1}{1.52238 - 1.51432} = \frac{0.51680}{0.00806} = 64.12 . $$
Each index is rounded to five decimals, so it may be off by up to $5 \times 10^{-6}$. The difference $n_\mathrm{F} - n_\mathrm{C}$ may then be off by $1 \times 10^{-5}$, which is $0.12\,\%$ of it. So $V_\mathrm{d}$ may be off by $0.08$.

*Check.* SCHOTT gives $V_\mathrm{d} = 64.17$, computed from the indices before rounding. The difference of $0.05$ lies within the $0.08$ that the rounding allows. A difference of two close numbers needs more digits than the numbers themselves.
:::

The same formula gives $V_\mathrm{d} = 67.8$ for fused silica, $55.8$ for water and $25.7$ for the dense flint glass N-SF11. Glass makers sort their glasses on the Abbe diagram, $n_\mathrm{d}$ against $V_\mathrm{d}$, with $V_\mathrm{d}$ growing to the left (@fig:lim-abbe). Crown glasses have $V_\mathrm{d}$ above about 50, and flint glasses lie below.

What sets $V_\mathrm{d}$? Use one resonance again, far from $\lambda_0$, as in @der:lim-cauchy. Then $n^2 \approx 1 + B + B\lambda_0^2/\lambda^2$. The difference of the squares at F and C is
$$ n_\mathrm{F}^2 - n_\mathrm{C}^2 \approx B\lambda_0^2\,\Delta_\mathrm{FC} , \qquad \Delta_\mathrm{FC} = \frac{1}{\lambda_\mathrm{F}^2} - \frac{1}{\lambda_\mathrm{C}^2} = 1.910\ \mu\mathrm{m}^{-2} . $$
Since $n_\mathrm{F}^2 - n_\mathrm{C}^2 = (n_\mathrm{F} + n_\mathrm{C})(n_\mathrm{F} - n_\mathrm{C})$ and $n_\mathrm{F} + n_\mathrm{C} \approx 2n_\mathrm{d}$, the spread is $n_\mathrm{F} - n_\mathrm{C} \approx B\lambda_0^2\Delta_\mathrm{FC}/(2n_\mathrm{d})$. In the same way, $n_\mathrm{d} - 1 = (n_\mathrm{d}^2 - 1)/(n_\mathrm{d} + 1) \approx B/(n_\mathrm{d} + 1)$. Divide the two, and $B$ cancels:
$$ V_\mathrm{d} \approx \frac{2n_\mathrm{d}}{n_\mathrm{d} + 1}\,\frac{1}{\lambda_0^2\,\Delta_\mathrm{FC}} . $$ {#eq:lim-abbe-resonance}
The first factor changes little, from 1.20 to 1.32 for the glasses of @fig:lim-abbe. So the Abbe number depends mainly on where the resonance lies, not on how strong it is.

The catalogue bears this out. Fit one resonance through the F and C indices of each of the 26 glasses in the data set. The fitted $\lambda_0$ runs from \qty{85}{nm} for N-FK51A to \qty{172}{nm} for N-SF66. Yet $V_\mathrm{d}\lambda_0^2$ stays between $0.606$ and $0.640\ \mu\mathrm{m}^2$ for all of them. @eq:lim-abbe-resonance gives values from \qty{3}{\%} to \qty{12}{\%} higher, because it drops the higher powers of $\lambda_0^2/\lambda^2$. So a flint glass disperses strongly because its resonance lies closer to the visible. Its strength $B$ sets the index. The lanthanum glasses show that the two are separate: N-LAK33B has $n_\mathrm{d} = 1.755$, as high as a flint, but $V_\mathrm{d} = 52.3$, as high as a crown.

::: figure fig:lim-abbe {fig=e3-13-abbe width=1}
The Abbe diagram of 26 glasses of SCHOTT [@schott2017catalogue]. (a) $n_\mathrm{d}$ against $V_\mathrm{d}$, with $V_\mathrm{d}$ growing to the left, as glass makers draw it. Crown glasses lie mostly to the left of the line $V_\mathrm{d} = 50$, and flint glasses to the right. (b) The resonance $\lambda_0$ of one term, fitted through the F and C lines of each glass, against $V_\mathrm{d}$. The curve is $V_\mathrm{d}\lambda_0^2 = 0.617\ \mu\mathrm{m}^2$, the mean of the 26 glasses. A glass with its resonance closer to the visible spreads the colours more.
:::

## The spread of a prism

A thin prism with the small apex angle $A$ turns a ray by $\delta = (n - 1)A$ (@sec:rfr-plates-prisms). The blue and the red rays then differ by $(n_\mathrm{F} - n_\mathrm{C})A$. Divide by the deviation of yellow light, $\delta_\mathrm{d} = (n_\mathrm{d} - 1)A$:
$$ \delta_\mathrm{F} - \delta_\mathrm{C} = \frac{\delta_\mathrm{d}}{V_\mathrm{d}} . $$ {#eq:lim-thin-spread}
A thin prism of N-BK7 with $A = 10^\circ$ turns yellow light by $5.17^\circ$ and spreads blue from red by $0.081^\circ$. The same prism of N-SF11 turns yellow light by $7.85^\circ$, but spreads the colours by $0.306^\circ$, almost four times as far.

A prism of $60^\circ$ is not thin. At minimum deviation the ray crosses it symmetrically, and $n\sin(A/2) = \sin\theta_1$ (@eq:rfr-min-deviation). Change $n$ by $\mathrm{d}n$ at a fixed $A$. Then $\sin(A/2)\,\mathrm{d}n = \cos\theta_1\,\mathrm{d}\theta_1$. The deviation is $\delta_\mathrm{m} = 2\theta_1 - A$, so $\mathrm{d}\delta_\mathrm{m} = 2\,\mathrm{d}\theta_1$, and
$$ \frac{\mathrm{d}\delta_\mathrm{m}}{\mathrm{d}n} = \frac{2\sin(A/2)}{\cos\theta_1} . $$ {#eq:lim-prism-dn}
For N-BK7 at $60^\circ$, $\theta_1 = 49.3^\circ$, and $\mathrm{d}\delta_\mathrm{m}/\mathrm{d}n = 1.53$ radians, or $88^\circ$, per unit of index. The spread from C to F is $0.709^\circ$, and for N-SF11 it is $3.94^\circ$ (@fig:lim-prism-spread). So the prism of a spectroscope is best made of a flint glass with a small Abbe number, and a simple lens of a crown glass with a large one.

::: figure fig:lim-prism-spread {fig=e3-13-prism-spread width=1 interactive=lim-prism}
The spread of a prism of $60^\circ$, with each colour at its own minimum deviation, from the Sellmeier coefficients of SCHOTT. (a) A prism of N-BK7 with the rays of the C, d and F lines. The fan is drawn ten times wider than it is. (b) The spread $\delta_\mathrm{F} - \delta_\mathrm{C}$ against $V_\mathrm{d}$ for the 26 glasses of @fig:lim-abbe. It runs from $0.49^\circ$ for N-FK51A to almost $10^\circ$ for N-SF66, whose rays leave the prism nearly along its face. In the moving figure, choose a glass and watch the fan and the deviation change.
:::

::: check chk:lim-dispersion
1. A glass has $A = 1.5000$ and $B_\mathrm{c} = 0.0040\ \mu\mathrm{m}^2$ in @eq:lim-cauchy. Find its index at \qty{400}{nm} and at \qty{700}{nm}.
2. Why is the infrared term of @eq:lim-sellmeier negative in the visible?
3. Glass P has $n_\mathrm{d} = 1.62$ and $V_\mathrm{d} = 60$, and glass Q has $n_\mathrm{d} = 1.62$ and $V_\mathrm{d} = 36$. Which one has its resonance closer to the visible? Use $V_\mathrm{d}\lambda_0^2 \approx 0.62\ \mu\mathrm{m}^2$ to estimate both.
4. A thin prism turns yellow light by $4.0^\circ$, and its glass has $V_\mathrm{d} = 40$. How far apart are the F and C rays?
:::
