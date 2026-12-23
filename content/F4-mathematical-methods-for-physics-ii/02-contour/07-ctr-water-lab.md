---
title: "Lab: the index of water from its absorption"
---

Water is clear in the visible. In the blue, at \qty{0.480}{\mu m}, its extinction index is $\kappa = 7.1 \times 10^{-10}$, so the amplitude of a wave falls by the factor $e$ only after $\lambda/(2\pi\kappa) = \qty{108}{m}$. In the ultraviolet below about \qty{0.17}{\mu m} it absorbs strongly, and in the infrared its absorption grows from about \qty{1}{\mu m} on, with strong bands near \qty{3}{\mu m} and \qty{6}{\mu m} (@fig:ctr-water-nk). The relation @eq:ctr-kk-index says that the index of water in the visible, close to $1.333$, is set by this absorption at other wavelengths. This lab tests the claim on a measured table.

::: figure fig:ctr-water-nk {fig=f4-02-water-nk width=1}
The table of liquid water in `water-optical`, against the wavelength in vacuum from \qty{0.034}{\mu m} to \qty{10}{cm}, on logarithmic scales, with the visible shaded. (a) The extinction index $\kappa$, with a grid at the powers of 10. (b) The refractive index $n$, which dips on the short-wave side of each band and falls below 1 in the far ultraviolet, as above the line of @fig:ctr-kk-lorentz; at long wavelengths it climbs toward $8.8$.
:::

The relation is written with $\omega$, but the wave number $\tilde\nu = 1/\lambda$ is in proportion to $\omega$, and the factor cancels. So @eq:ctr-kk-index holds with $\tilde\nu$ in place of $\omega$. The *subtracted* relation is the difference of @eq:ctr-kk-index at $\tilde\nu$ and at a wave number $\tilde\nu_1$ where $n$ is known:
$$ n(\tilde\nu) = n(\tilde\nu_1) + \frac{2}{\pi}\,(\tilde\nu^2 - \tilde\nu_1^2)\;\mathrm{P}\!\int_0^\infty\frac{\tilde\nu'\kappa(\tilde\nu')}{(\tilde\nu'^2 - \tilde\nu^2)(\tilde\nu'^2 - \tilde\nu_1^2)}\,\mathrm{d}\tilde\nu' . $$ {#eq:ctr-kk-subtracted}
Far from $\tilde\nu$ and $\tilde\nu_1$ its weight falls as $1/\tilde\nu'^4$, where the weight of @eq:ctr-kk-index falls as $1/\tilde\nu'^2$, so the far bands count for less.

::: lab lab:ctr-water-index (The index of water from its absorption) {kind=data data=water-optical}
*Goal.* Compute the index of water at \qty{0.590}{\mu m}, the row of the table next to the yellow sodium line, from the measured $\kappa$ with @eq:ctr-kk-index, then with @eq:ctr-kk-subtracted, and compare both with the measured $n = 1.3336$ of the table.

*Data.* `water-optical`, the table of Segelstein [@segelstein1981] for liquid water at \qty{25}{°C}, from the database refractiveindex.info [@polyanskiy2024]: $n$ and $\kappa$ at 1247 wavelengths from \qty{0.034}{\mu m} to \qty{10}{m}. From \qty{0.2}{\mu m} to \qty{200}{\mu m} it follows the measurements of Hale and Querry [@hale1973]. The database is in the public domain.

*Steps.*

1. Plot $\kappa$ and $n$ against $\lambda$ on logarithmic scales, and find the bands.
2. Change to $\tilde\nu = 1/\lambda$, and interpolate $\ln\kappa$ against $\ln\tilde\nu$ on a fine grid, evenly spaced in $\ln\tilde\nu$, over the whole table.
3. Compute the principal value of @eq:ctr-kk-index at $\tilde\nu = 1/\qty{0.590}{\mu m}$. Write the integrand as $\bigl(\tilde\nu'\kappa(\tilde\nu') - \tilde\nu\kappa(\tilde\nu)\bigr)/(\tilde\nu'^2 - \tilde\nu^2)$, which is finite at $\tilde\nu' = \tilde\nu$, plus $\tilde\nu\kappa(\tilde\nu)$ times $\mathrm{P}\!\int_a^b\mathrm{d}\tilde\nu'/(\tilde\nu'^2 - \tilde\nu^2) = \ln\bigl|(b - \tilde\nu)(a + \tilde\nu)/\bigl((b + \tilde\nu)(a - \tilde\nu)\bigr)\bigr|/(2\tilde\nu)$, where $a$ and $b$ are the ends of the table.
4. Split the result into the parts from the wavelengths below and above \qty{0.5}{\mu m}.
5. Multiply $\kappa$ below \qty{0.2}{\mu m} by 0.9, and compute again.
6. Compute @eq:ctr-kk-subtracted with the anchor $n = 1.3217$ of the table at \qty{1.000}{\mu m}, with the same split of the integrand, and repeat step 5 for it.
7. Repeat steps 3 and 6 at \qty{0.400}{\mu m} and \qty{0.700}{\mu m}, and compare the change of $n$ between them with the table.
:::

## The direct relation

The integral of step 3 gives $n = 1.3791$ at \qty{0.590}{\mu m}, $0.0455$ above the table, an error of 3.4 % (@fig:ctr-water-kk). Of $n - 1$, the absorption below \qty{0.5}{\mu m} gives $0.3804$ and the absorption above it gives $-0.0014$; the parts are rounded. Almost all of $n - 1$ comes from the ultraviolet below \qty{0.2}{\mu m}, the band of @fig:ctr-water-nk where $\kappa$ reaches $0.66$, and not from the infrared bands, although they are closer to the visible.

The relation is exact; the table is not. At \qty{0.106}{\mu m} the table has $\kappa = 0.47$, so the amplitude of light falls by the factor $e$ within $\lambda/(2\pi\kappa) = \qty{0.036}{\mu m}$, and $\kappa$ there is hard to measure by sending light through a layer. In step 5, a $\kappa$ lower by 10 % below \qty{0.2}{\mu m} gives $n = 1.3410$, most of the way to the table. The table also stops at \qty{0.034}{\mu m}. The sum rule $\int\omega'\kappa\,\mathrm{d}\omega' = (\pi/4)\,\omega_\mathrm{p}^2$ of @sec:ctr-kramers-kronig, with $\omega_\mathrm{p}^2 = N_\mathrm{e}e^2/(\varepsilon_0 m_\mathrm{e})$ for $N_\mathrm{e}$ electrons in a unit volume, and the $3.33 \times 10^{28}$ molecules in a cubic metre of water at \qty{997}{kg/m^3}, says that the table holds the absorption of 5.1 of the 10 electrons of each molecule. The rest absorb at shorter wavelengths. By the sign of the weight of @eq:ctr-kk-index they would raise $n$ further, so the gap does not come from the missing end. The direct relation needs $\kappa$ in the far ultraviolet to better than 10 %, and this part of the table does not reach that.

::: figure fig:ctr-water-kk {fig=f4-02-water-kk width=1}
(a) The index of water from \qty{0.2}{\mu m} to \qty{2}{\mu m}: the table (ink), the direct relation @eq:ctr-kk-index (dashed) and the subtracted relation @eq:ctr-kk-subtracted with its anchor at \qty{1.000}{\mu m} (accent, the anchor a hollow dot); the dots mark \qty{0.590}{\mu m}. (b) The share of the result at \qty{0.590}{\mu m} that comes from the wavelengths below $\lambda'$, against $\lambda'$: for the direct relation (dashed) and for the subtracted one (accent).
:::

## The subtracted relation

Step 6 gives $n = 1.3303$, $0.0033$ below the table, an error of 0.25 %. With $\kappa$ lower by 10 % below \qty{0.2}{\mu m} it gives $1.3297$: the change of the far ultraviolet that moved the direct result by $0.038$ moves this one by $0.0006$. The anchor carries what the far bands add at both wave numbers. Panel (b) of @fig:ctr-water-kk shows the shift: in the direct relation the wavelengths below \qty{0.2}{\mu m} give all of $n - 1$, and in the subtracted one they give two thirds of the much smaller $n - n(\tilde\nu_1) = 0.0086$, and the infrared bands between \qty{2}{\mu m} and \qty{10}{\mu m} give a quarter. Another anchor gives a similar result: at \qty{2.000}{\mu m} it gives $1.3264$, and at \qty{0.400}{\mu m} $1.3378$.

The level comes out right; the slope less so. Step 7 gives $n = 1.3422$ at \qty{0.400}{\mu m} and $1.3271$ at \qty{0.700}{\mu m}, a drop of $0.0151$, where the table drops by $0.0210$ from $1.3498$ to $1.3288$. The dispersion in the visible comes mainly from the edge of the ultraviolet band, near \qty{0.17}{\mu m}, the closest strong absorption above the visible, and the subtracted relation does not remove the weight of that edge.

*What the lab shows.* The index of water in the visible is the mark of its absorption in the ultraviolet. From the measured $\kappa$ only, the direct relation gives the index to 3.4 %; with one measured index as an anchor, the subtracted relation gives it to 0.25 %. @exr:ctr-lab-prism uses the computed indices for a water prism.
