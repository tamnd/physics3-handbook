---
title: Counting modes again
---

Chapter 1 ended with a law that fits the sky at low frequencies and fails badly at high ones. It gave each mode of a cavity the mean energy $k_\mathrm{B}T$, and the result was the Rayleigh-Jeans law (@sec:cri-cavity). In 1896 Wien proposed a different law, which fits at high frequencies. So which is right? In the autumn of 1900, measurements in Berlin at wavelengths ten times longer than any before showed where each law holds and where it fails. This section puts the two laws next to these measurements of Heinrich Rubens and Ferdinand Kurlbaum.

## The classical law per unit wavelength

The density of modes is $g(\nu) = 8\pi\nu^2/c^3$ (@eq:cri-mode-density). With the mean energy $k_\mathrm{B}T$ per mode, @eq:bbr-b-u gives the radiance of @eq:cri-rj-radiance, $B_\nu = 2\nu^2k_\mathrm{B}T/c^2$. By @eq:bbr-jacobian, with $\nu = c/\lambda$, the same law per unit wavelength is

$$
B_\lambda = \frac{2ck_\mathrm{B}T}{\lambda^4}.
$$ {#eq:bbr-rj-lambda}

Three properties of this law are tests. It grows as $T$ at each wavelength, so the radiation at a fixed wavelength is a straight line against $T$. It has the form $T^5 f(\lambda T)$ of Wien's thermodynamics, with $f(x) = 2ck_\mathrm{B}/x^4$, so thermodynamics does not rule it out. And it has no peak: it grows without limit as $\lambda$ gets shorter, and its integral over all wavelengths is infinite. Real spectra have a peak, @fig:bbr-planck-family, so the law can hold only at long wavelengths, if anywhere.

## Wien's law of 1896

Wien looked for a function $f$ that has a peak and gives a finite total. His model was a gas of molecules that send out light with a wavelength that depends on their speed. With the Maxwell distribution of speeds, he got in 1896 [@wien1896]

$$
B_\lambda = \frac{c_1}{\lambda^5}\,e^{-c_2/(\lambda T)},
$$ {#eq:bbr-wien-law}

with two constants $c_1$ and $c_2$ to be fitted to measurements. The form is $T^5 f(\lambda T)$ again. The exponential makes $B_\lambda$ fall to zero at short wavelengths, so the total is finite, and it grows as $T^4$. The peak is where $\mathrm{d}B_\lambda/\mathrm{d}\lambda = 0$, at $\lambda T = c_2/5$. The model behind the law was weak. But the law fitted the first measurements of Lummer and Pringsheim at wavelengths of a few micrometres. So in 1899 most physicists took it as the law of black-body radiation.

At long wavelengths, where $c_2/(\lambda T)$ is small, the exponential goes to 1 and $B_\lambda \to c_1/\lambda^5$: Wien's law stops growing with the temperature. The Rayleigh-Jeans law grows as $T$ without limit. A measurement at a long wavelength and many temperatures can decide between them.

## Residual rays

So we need long wavelengths. In 1900 the longest wavelengths that physicists could measure were near $\qty{50}{\micro m}$. To get them, Rubens used the residual rays of crystals. A crystal of rock salt, sodium chloride, is transparent to visible light. But near the frequency at which its ions vibrate, it reflects most of the light that falls on it, as a metal does. Reflect the light from a hot cavity four times from plates of rock salt, @fig:bbr-reststrahlen. Then nearly all wavelengths are lost, except those near the band of strong reflection. What is left, the residual rays, is a band near $\qty{51.2}{\micro m}$. Fluorspar, calcium fluoride, gives bands near $\qty{24.0}{\micro m}$ and $\qty{31.6}{\micro m}$.

::: figure fig:bbr-reststrahlen {fig=q1-03-reststrahlen width=1 alt="A scheme from left to right. On the left a box is labelled black body at T. A ray leaves the box and zigzags between two rows of plates, two plates below and two above, labelled rock salt, with four reflections. Beyond the last plate the ray reaches a small block labelled thermopile at 20 degrees Celsius. A label under the plates says: after four reflections only light near 51.2 micrometres is left."}
The residual rays of rock salt, a scheme not to scale. Light from a black body at the temperature $T$ is reflected by four plates of rock salt. Each plate reflects well only near $\qty{51.2}{\micro m}$, so after four reflections almost only that band reaches the thermopile.
:::

::: experiment xp:bbr-rubens-kurlbaum (The residual rays of a black body, 1900)
Heinrich Rubens and Ferdinand Kurlbaum worked at the Reichsanstalt in Berlin. They measured the residual rays from a black body at temperatures from $\qty{85}{K}$ to $\qty{1773}{K}$ [@rubens1901]. The coldest body was cooled with liquid air, and the hottest was an electrically heated cavity. A thermopile at $\qty{20}{°C}$ received the rays. The thermopile also sends out radiation to the black body. So the reading is proportional to the difference $B_\lambda(T) - B_\lambda(\qty{293}{K})$. It is zero when the black body is at the temperature of the thermopile, and negative when the black body is colder. The authors gave the readings on a scale on which the reading at $\qty{1273}{K}$ is 132. They reported the results to the Berlin Academy on 25 October 1900. The book uses their Tables I and II in `data/Q1/rubens-kurlbaum1901/`.
:::

At one wavelength, a law of the form $B_\lambda(T)$ predicts the reading

$$
E(T) = 132 \times \frac{B_\lambda(T) - B_\lambda(\qty{293}{K})}{B_\lambda(\qty{1273}{K}) - B_\lambda(\qty{293}{K})}
$$ {#eq:bbr-isochromat}

on the scale of the paper. There is no free constant. The constants $c_1$, $c_2$ and $k_\mathrm{B}$ divide out, except $c_2$ inside the exponential of Wien. For Rayleigh-Jeans, $E = 132\,(T - \qty{293}{K})/\qty{980}{K}$, a straight line in @fig:bbr-isochromat. For Wien, with $\theta = c_2/\lambda$, $E$ is the same ratio of the terms $e^{-\theta/T}$. With today's value $c_2 = hc/k_\mathrm{B} = \qty{1.4388e-2}{m K}$ and $\lambda = \qty{51.2}{\micro m}$, $\theta = \qty{281.0}{K}$.

::: figure fig:bbr-isochromat {fig=q1-03-isochromat width=0.8 alt="A plot of the deflection, from minus 40 to 210, against the temperature of the black body from 0 to 1800 K. Nine points: minus 20.6 at 85 K, minus 11.8 at 193 K, 0 at 293 K, then 31, 64.5, 98.1, 132, 164.5 and 196.8 at 523 to 1773 K. A straight line labelled Rayleigh-Jeans passes through 0 at 293 K and through the points above 500 K, and falls a little below the point at 85 K. A dashed curve labelled Wien passes through the same points at 293 K and 1273 K but bends over: it is above the points at 523 to 1023 K and reaches only 148 at 1773 K. Below 293 K the dashed curve falls fast and leaves the plot at minus 40 near 200 K."}
The residual rays of rock salt at $\qty{51.2}{\micro m}$: the reading $E$ on the scale of Rubens and Kurlbaum against the temperature of the black body (dots) [@rubens1901], the Rayleigh-Jeans law (line) and Wien's law (dashed), both from @eq:bbr-isochromat. Both laws pass through 0 at $\qty{293}{K}$ and 132 at $\qty{1273}{K}$ by the choice of the scale.
:::

| $T$ (K) | Measured | Rayleigh-Jeans | Wien |
| --- | --- | --- | --- |
| 85 | $-20.6$ | $-28.0$ | $-109.3$ |
| 193 | $-11.8$ | $-13.5$ | $-47.3$ |
| 293 | 0 | 0 | 0 |
| 523 | 31.0 | 31.0 | 63.4 |
| 773 | 64.5 | 64.7 | 98.4 |
| 1023 | 98.1 | 98.3 | 118.7 |
| 1273 | 132 | 132 | 132 |
| 1523 | 164.5 | 165.7 | 141.3 |
| 1773 | 196.8 | 199.3 | 148.2 |

: The residual rays of rock salt: the readings of Table II of Rubens and Kurlbaum [@rubens1901]. The two laws are on the same scale, computed with today's $c_2$. {#tbl:bbr-rubens}

@tbl:bbr-rubens and @fig:bbr-isochromat give the verdict. Above room temperature the readings lie on a straight line, within 1.3 percent of the Rayleigh-Jeans law at every point. Wien's law is twice the reading at $\qty{523}{K}$ and a quarter below it at $\qty{1773}{K}$. In fact Wien's law cannot reach the reading at $\qty{1773}{K}$ at any temperature. As $T$ grows without limit, the exponential goes to 1 and @eq:bbr-isochromat goes to 194.5, below the measured 196.8. So Wien's law fails at this wavelength.

The Rayleigh-Jeans law does not fit everywhere either. At $\qty{85}{K}$ it predicts $-28.0$, and the measurement is $-20.6$. The cold body sends out less than $k_\mathrm{B}T$ per mode gives, but much more than Wien's law gives.

## Where each law holds

The two laws are good in different regions, and the variable that separates the regions is $\lambda T$, or the number $x = c_2/(\lambda T)$. For the residual rays of rock salt, $x = 0.16$ at $\qty{1773}{K}$, where Rayleigh-Jeans fits, and $x = 3.3$ at $\qty{85}{K}$, where it misses by 36 percent. Wien's law fits where $x$ is large, at short wavelengths and low temperatures, where Lummer and Pringsheim had first tested it. A law that is right must become the Rayleigh-Jeans law when $x$ is small and Wien's law when $x$ is large.

Planck found such a law in October 1900, a few days after Rubens told him of these results. The last column of Table II of the paper is under his name. It agrees with all nine readings to within 3.2 on the scale of the paper. The paper also has a column for the law of Rayleigh, in the form of June 1900 with an extra exponential factor [@rayleigh1900]. That is not the law of @eq:bbr-rj-lambda, and its values differ from those of @tbl:bbr-rubens. The next part of this chapter derives Planck's law. It is the Rayleigh-Jeans law within 10 percent for $\lambda T$ above about $\qty{77000}{\micro m K}$. It is Wien's law within 10 percent for $\lambda T$ below about $\qty{6200}{\micro m K}$. The Sun at its peak has $\lambda T$ near $\qty{2900}{\micro m K}$, well inside the region of Wien. The sky of Chapter 1 at $\qty{68}{GHz}$ has $\lambda T$ near $\qty{12000}{\micro m K}$, between the two.

::: example ex:bbr-rubens-check (One reading against two laws)
At $T = \qty{1773}{K}$ the reading for rock salt is 196.8. Compute the Rayleigh-Jeans value on the same scale, and say by how many percent each law misses, with the Wien value 148.2 of @tbl:bbr-rubens.

$E_\mathrm{RJ} = 132 \times (\qty{1773}{K} - \qty{293}{K})/\qty{980}{K} = 199.3$. It is above the reading by $(199.3 - 196.8)/196.8 = 1.3$ percent. Wien's value is below it by $(196.8 - 148.2)/196.8 = 24.7$ percent. The error of the reading is not in the paper. But the readings from $\qty{523}{K}$ to $\qty{1773}{K}$ lie within 1 of a straight line, so an error of about 1 is a fair guess. Rayleigh-Jeans misses by about 2.5 such errors and Wien by about fifty.
:::

::: check chk:bbr-modes
1. At a fixed long wavelength, how does the radiance of a black body grow with $T$ by Rayleigh-Jeans, and by Wien?
2. Why did Rubens and Kurlbaum get negative readings when the black body was colder than $\qty{293}{K}$?
3. For which values of $x = c_2/(\lambda T)$ does each of the two laws fit?
:::
