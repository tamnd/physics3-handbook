---
title: Planck's quanta
---

The readings of @tbl:bbr-rubens need a law that is the Rayleigh-Jeans law at small $x = c_2/(\lambda T)$ and Wien's law at large $x$. On 19 October 1900 Planck proposed such a law, a formula that joins the two limits [@planck1900a]. But a formula that fits is not yet an explanation. On 14 December 1900 he gave a derivation with one new assumption [@planck1900b]. The energy of the oscillators that absorb and send out the light comes in steps. This section gives the derivation in a short modern form and compares the law with the readings. Then we follow Planck from the data of 1900 to the first values of $h$, $k_\mathrm{B}$, the Avogadro constant and the electron charge.

## An oscillator with steps of energy

Chapter 1 gave each mode of the cavity the mean energy $k_\mathrm{B}T$ (@sec:cri-cavity). That mean comes from the Boltzmann factor (@eq:cri-boltzmann) with an energy that can take any value from 0 up. Planck's assumption changes only the allowed energies. An oscillator of the frequency $\nu$, a mode of the cavity or an oscillator in its walls, can have only the energies
$$
E_n = nh\nu, \qquad n = 0, 1, 2, \ldots
$$ {#eq:bbr-levels}
where $h$ is a new constant of nature, the **Planck constant**. The step $h\nu$ is the **energy quantum** of the oscillator. In equilibrium at the temperature $T$, the probability of the level $n$ is proportional to $e^{-nh\nu/(k_\mathrm{B}T)}$, @fig:bbr-levels.

::: figure fig:bbr-levels {fig=q1-03-levels width=0.8 interactive=oscillator-levels alt="Two panels side by side. In each, six horizontal levels are stacked at equal steps, labelled 0, h nu, 2 h nu up to 5 h nu, and a bar hangs below the left end of each level; its length is the probability of the level on an axis from 0 to 1. Left panel, h nu = k T: the bars are 0.63, 0.23, 0.09, 0.03 and shorter, and a dashed line for the mean energy lies at 0.58 h nu, a little above half the first step. Right panel, h nu = 3 k T: the bottom bar is 0.95 long, the next 0.05, the others are too short to see, and the dashed mean energy line is at 0.05 h nu, close above the lowest level."}
The levels $0, h\nu, 2h\nu, \ldots$ of one oscillator, with the probability of each level as the length of a bar, for $h\nu = k_\mathrm{B}T$ (left) and $h\nu = 3k_\mathrm{B}T$ (right). The dashed line is the mean energy $\bar{\varepsilon}$. When the step is large against $k_\mathrm{B}T$, almost all the probability is in the lowest level. In the moving version you set $h\nu/(k_\mathrm{B}T)$ from 0.2 to 5. A second graph gives $\bar{\varepsilon}/(k_\mathrm{B}T)$, which tends to 1 when the step is small.
:::

::: derivation der:bbr-mean-energy (The mean energy of an oscillator with steps)
Write $y = h\nu/(k_\mathrm{B}T)$. The weights of the levels are $e^{-ny}$. Their sum is a geometric series with the ratio $e^{-y}$, which is less than 1 because $y > 0$ (math3:N1):
$$
Z = \sum_{n=0}^{\infty}e^{-ny} = \frac{1}{1 - e^{-y}}.
$$
The mean energy is the sum of $nh\nu$ times the weight, divided by $Z$. Since $\sum_n n\,e^{-ny} = -\mathrm{d}Z/\mathrm{d}y = e^{-y}/(1 - e^{-y})^2$,
$$
\bar{\varepsilon} = h\nu\,\frac{e^{-y}/(1 - e^{-y})^2}{1/(1 - e^{-y})} = \frac{h\nu\,e^{-y}}{1 - e^{-y}} = \frac{h\nu}{e^{y} - 1}.
$$
:::

So the mean energy of an oscillator of the frequency $\nu$ at the temperature $T$ is
$$
\bar{\varepsilon} = \frac{h\nu}{e^{h\nu/(k_\mathrm{B}T)} - 1}.
$$ {#eq:bbr-mean-energy}

::: theorem thm:bbr-mean-energy (The mean energy of a quantized oscillator) {lean="none: the Lean target of Q1 for this result, quantizedOscillator_meanEnergy in Physlib, is not written yet"}
Let an oscillator have the energies $nh\nu$, $n = 0, 1, 2, \ldots$, with $h\nu > 0$. Let the level $n$ have the probability proportional to $e^{-nh\nu/(k_\mathrm{B}T)}$, with $T > 0$. Then the mean energy is $h\nu/(e^{h\nu/(k_\mathrm{B}T)} - 1)$, and it is less than $k_\mathrm{B}T$.
:::

The last claim follows from $e^{y} > 1 + y$ for $y > 0$: then $y/(e^{y} - 1) < 1$. When $h\nu$ is small against $k_\mathrm{B}T$, $e^{y} - 1 \approx y$ and $\bar{\varepsilon} \to k_\mathrm{B}T$, the classical value. When $h\nu$ is large, $\bar{\varepsilon} \approx h\nu\,e^{-h\nu/(k_\mathrm{B}T)}$, and the mode is almost never excited, @fig:bbr-mean-energy. The steps cut off the modes of high frequency, and the energy of the cavity becomes finite.

::: figure fig:bbr-mean-energy {fig=q1-03-mean-energy width=0.8 alt="A plot of the mean energy over k T, from 0 to 1.2, against h nu over k T from 0 to 8. A dashed horizontal line at 1 is labelled classical. A curve labelled Planck starts at 1 at the left and falls: it passes a dot at 0.58 at h nu over k T = 1 and a dot at 0.034 at 5, and is close to 0 at 8."}
The mean energy of one mode in units of $k_\mathrm{B}T$ against $y = h\nu/(k_\mathrm{B}T)$: Planck's $y/(e^{y} - 1)$ (curve) and the classical value 1 (dashed). At $y = 1$ the mode has 0.58 of the classical energy; at $y = 5$ only 0.034.
:::

::: example ex:bbr-mode-energy (The energy of a mode at room temperature)
Find the mean energy of a mode of the cavity at $T = \qty{300}{K}$ in units of $k_\mathrm{B}T$. Do it for green light of $\qty{500}{nm}$ and for infrared of $\qty{30}{\micro m}$.

With $\nu = c/\lambda$, $y = hc/(\lambda k_\mathrm{B}T) = c_2/(\lambda T)$. For $\qty{500}{nm}$, $y = \qty{1.4388e-2}{m K}/(\qty{500e-9}{m} \times \qty{300}{K}) = 95.9$ and $\bar{\varepsilon}/(k_\mathrm{B}T) = y/(e^{y} - 1) = \qty{2.1e-40}{}$. In practice a green mode at room temperature holds no energy at all, and this is why a room is dark. For $\qty{30}{\micro m}$, $y = 1.599$ and $\bar{\varepsilon}/(k_\mathrm{B}T) = 0.405$, near the classical value.
:::

## Planck's law

Put the mean energy @eq:bbr-mean-energy in place of $k_\mathrm{B}T$ in the energy density of Chapter 1 (@eq:cri-rayleigh-jeans): $u_\nu = g(\nu)\bar{\varepsilon}$ with $g(\nu) = 8\pi\nu^2/c^3$. With @eq:bbr-b-u, the radiance of a black body is
$$
B_\nu(T) = \frac{2h\nu^3}{c^2}\,\frac{1}{e^{h\nu/(k_\mathrm{B}T)} - 1}.
$$ {#eq:bbr-planck-nu}
This is **Planck's law**. Per unit wavelength, by @eq:bbr-jacobian,
$$
B_\lambda(T) = \frac{2hc^2}{\lambda^5}\,\frac{1}{e^{hc/(\lambda k_\mathrm{B}T)} - 1}.
$$ {#eq:bbr-planck-lambda}

::: law law:bbr-planck (Planck's law) {evidence=xp:bbr-rubens-kurlbaum lean="none: a law of nature tested by measurement; its two limits are targets of the Lean list of Q1"}
Take a closed cavity whose walls are in thermal equilibrium at $T$. The radiation inside it, and the radiation from a small hole in it, has the spectral radiance @eq:bbr-planck-nu, whatever the material of the walls. This radiance is the same in all directions and for both polarizations. A real surface at $T$ sends out its emissivity times this radiance (@law:bbr-kirchhoff).
:::

## The two limits

A new law must agree with the old ones where they worked. At small $x = hc/(\lambda k_\mathrm{B}T)$, $e^{x} - 1 \approx x$ and @eq:bbr-planck-lambda becomes $2ck_\mathrm{B}T/\lambda^4$, the Rayleigh-Jeans law @eq:bbr-rj-lambda. At large $x$, $e^{x} - 1 \approx e^{x}$ and the law becomes Wien's law @eq:bbr-wien-law with $c_1 = 2hc^2$ and $c_2 = hc/k_\mathrm{B}$. So Wien's constant $c_2$ is $hc/k_\mathrm{B}$, and $h$ sets the scale of the variable $x$ of @sec:bbr-modes. In @fig:bbr-three-laws the three laws are drawn on logarithmic axes.

::: figure fig:bbr-three-laws {fig=q1-03-three-laws width=1 alt="A plot on logarithmic axes of the radiance per unit wavelength, in MW per square metre per steradian per micrometre, from 10 to the minus 4 to 10 to the 6, against wavelength from 0.1 to 10 micrometres. A solid curve labelled Planck rises steeply from the lower left, has its top near 26 at 0.5 micrometre, and falls toward the lower right. A dashed straight line labelled Rayleigh-Jeans comes down from the top left, far above the Planck curve at short wavelengths, and joins it at the right end near 10 micrometres. A dotted curve labelled Wien lies on the Planck curve from the left to beyond the peak and then falls below it, to about a fifth of it at 10 micrometres."}
The radiance per unit wavelength of a black body at $\qty{5772}{K}$ by Planck's law (solid), the Rayleigh-Jeans law (dashed) and Wien's law (dotted), on logarithmic axes. The Rayleigh-Jeans law agrees at long wavelengths and grows without limit at short ones. Wien's law agrees at short wavelengths and falls below at long ones.
:::

The error of each limit depends on $x$ only. The Rayleigh-Jeans law is too large by the factor $(e^{x} - 1)/x$, which is 1.10 at $x = 0.19$. Wien's law is too small by the factor $1 - e^{-x}$, which is 0.90 at $x = 2.3$. These are the limits of 10 percent in @sec:bbr-modes.

## Planck's law against the readings

Rubens and Kurlbaum compared their readings with five formulas in their own table [@rubens1901]. Wien's law missed by 49 at $\qty{1773}{K}$ (147.5 against the reading 196.8). Planck's formula of October 1900 missed by at most 3.2, at $\qty{1773}{K}$, and by 1.3 at $\qty{85}{K}$. On the scale of @eq:bbr-isochromat with today's $c_2$, Planck's law gives $-22.47$ at $\qty{85}{K}$, $30.21$ at $\qty{523}{K}$ and $200.33$ at $\qty{1773}{K}$. The readings are $-20.6$, $31.0$ and $196.8$, @fig:bbr-planck-fit. From $\qty{293}{K}$ to $\qty{1773}{K}$ it differs from the Rayleigh-Jeans line by less than 1, since $x$ is small there. Only the cold points tell the two apart: at $\qty{85}{K}$ the line gives $-28.0$ and Planck's law $-22.5$, against the reading $-20.6$.

::: figure fig:bbr-planck-fit {fig=q1-03-planck-fit width=0.8 alt="A plot of the deflection, from minus 40 to 210, against the temperature of the black body from 0 to 1800 K. Nine points: minus 20.6 at 85 K, minus 11.8 at 193 K, 0 at 293 K, then 31, 64.5, 98.1, 132, 164.5 and 196.8 at 523 to 1773 K. A solid curve labelled Planck and a dashed straight line labelled Rayleigh-Jeans lie on top of each other above 293 K and pass near all the points there. Below 293 K the Planck curve bends up and passes near the points at 193 K and 85 K, while the dashed line goes on straight, to minus 28 at 85 K and minus 40 at 0 K."}
The readings of Rubens and Kurlbaum for rock salt (dots), as in @fig:bbr-isochromat, with Planck's law on the same scale (solid) and the Rayleigh-Jeans line (dashed). Planck's law passes near all nine points; the line misses the point at $\qty{85}{K}$.
:::

## Planck's numbers

Planck's law has two unknown constants, and both must come from measurement. Planck did not fit $h$ and $k_\mathrm{B}$ to the readings of Rubens and Kurlbaum. He took two other numbers measured in Berlin. The first is the constant of Wien's displacement law of Lummer and Pringsheim, $\lambda_\mathrm{max}T = \qty{0.294}{cm K}$. The second is the constant of the energy density of the cavity from the measurements of Kurlbaum, $a = \qty{7.061e-16}{J m^-3 K^-4}$ [@planck1901]. From @eq:bbr-planck-lambda, @sec:bbr-integrals derives $\lambda_\mathrm{max}T = hc/(4.965\,k_\mathrm{B})$ and $a = 8\pi^5k_\mathrm{B}^4/(15h^3c^3)$. Two equations give the two constants.

::: example ex:bbr-planck-numbers (Planck's values of h and k)
From $\lambda_\mathrm{max}T = \qty{0.294e-2}{m K}$ and $a = \qty{7.061e-16}{J m^-3 K^-4}$, find $h$ and $k_\mathrm{B}$ as Planck did.

The first relation gives $h/k_\mathrm{B} = 4.965 \times \qty{0.294e-2}{m K}/c = \qty{4.869e-11}{s K}$. The second gives $k_\mathrm{B} = 15ac^3(h/k_\mathrm{B})^3/(8\pi^5) = \qty{1.346e-23}{J/K}$, and then $h = k_\mathrm{B} \times (h/k_\mathrm{B}) = \qty{6.552e-34}{J s}$. Planck wrote the same values in the units of his time, $6.55 \times 10^{-27}$ erg s and $1.346 \times 10^{-16}$ erg per kelvin. They are 1.1 percent and 2.5 percent below today's exact values.
:::

The constant $k_\mathrm{B}$ was new as a measured number. With the gas constant $R$, it gave the number of molecules in a mole, $N_\mathrm{A} = R/k_\mathrm{B}$, which Planck found to be $\qty{6.175e23}{mol^-1}$. With the Faraday constant of electrolysis, $F$, it gave the charge of one ion, $e = F/N_\mathrm{A} = \qty{1.56e-19}{C}$. Both are within 3 percent of today's values. Before 1901 the values of $N_\mathrm{A}$ from the kinetic theory of gases were known only roughly. So Planck's law of heat radiation gave the first accurate values of the size of atoms and of the charge of the electron. This was years before Millikan measured $e$ with oil drops.

Planck saw the steps $h\nu$ as a property of the oscillators in the walls, a rule for counting their energy. He did not see them as a property of the light. Einstein proposed in 1905 that the light itself comes in quanta, and that is Chapter 4.

::: check chk:bbr-planck
1. What is the mean energy of an oscillator with $h\nu = k_\mathrm{B}T$, in units of $k_\mathrm{B}T$?
2. Show that @eq:bbr-planck-lambda becomes @eq:bbr-rj-lambda when $hc/(\lambda k_\mathrm{B}T)$ is small.
3. Which two measured numbers did Planck use to find $h$ and $k_\mathrm{B}$?
:::
