---
title: Scattering
---

A swinging electron sends out light. In @der:lim-sheet the waves of a whole sheet of electrons went forward and built the index. Some light also goes sideways. That is why the sky is bright by day, and why a beam of sunlight in a dusty room can be seen from the side. How much light does one electron throw sideways, and why is the light of the sky blue?

## One electron as a small antenna

A charge with the acceleration $a$ sends out the power $P = e^2a^2/(6\pi\varepsilon_0c^3)$, by the Larmor formula (@eq:cri-larmor). The bound electron of @mod:lim-lorentz swings, so it radiates. The power it sends out, divided by the irradiance of the light that drives it, is an area. This is the scattering cross-section $\sigma_\mathrm{s}$ of the electron.

::: derivation der:lim-scatter (The cross-section of a bound electron)
The steady swing of @eq:lim-steady has the amplitude $|\tilde{x}| = (e/m_\mathrm{e})E_0/|\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega|$. The acceleration has the amplitude $\omega^2|\tilde{x}|$. The square of a cosine has the mean $1/2$, so the mean power is
$$ \bar{P} = \frac{e^2\omega^4|\tilde{x}|^2}{12\pi\varepsilon_0c^3} = \frac{e^4E_0^2}{12\pi\varepsilon_0c^3m_\mathrm{e}^2}\,\frac{\omega^4}{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2} . $$
The wave has the irradiance $I = c\varepsilon_0E_0^2/2$. Divide $\bar{P}$ by $I$:
$$ \sigma_\mathrm{s} = \sigma_\mathrm{T}\,\frac{\omega^4}{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2} , \qquad \sigma_\mathrm{T} = \frac{e^4}{6\pi\varepsilon_0^2m_\mathrm{e}^2c^4} = \frac{8\pi}{3}\,r_\mathrm{e}^2 . $$ {#eq:lim-scatter}
Here $r_\mathrm{e} = e^2/(4\pi\varepsilon_0m_\mathrm{e}c^2) = \qty{2.818e-15}{m}$ is the classical radius of the electron.
:::

The area $\sigma_\mathrm{T} = \qty{6.65e-29}{m^2}$ is the Thomson cross-section. @eq:lim-scatter has three ranges, as the index had (@fig:lim-scatter).

- Far above the resonance, $\omega \gg \omega_0$, the fraction tends to 1 and $\sigma_\mathrm{s} = \sigma_\mathrm{T}$. The electron acts as if it were free. This is the case of X-rays, which every electron of an atom scatters alike.
- Near the resonance the electron swings hard, and $\sigma_\mathrm{s}$ can exceed $\sigma_\mathrm{T}$ by many powers of ten. A gas of sodium glows in yellow when the yellow light of a sodium lamp shines on it.
- Far below the resonance, $\omega \ll \omega_0$, the fraction tends to $\omega^4/\omega_0^4$. So $\sigma_\mathrm{s} = \sigma_\mathrm{T}(\lambda_0/\lambda)^4$, the law of Rayleigh [@rayleigh1871].

Visible light lies far below the ultraviolet resonances of the molecules of the air. So air scatters as $1/\lambda^4$, as B1 found (@eq:col-rayleigh). The model gives the reason in one line. The swing has almost the same amplitude at every colour, and the radiated power grows as the fourth power of the frequency. For $\lambda_0 = \qty{100}{nm}$, green light of \qty{550}{nm} sees $\sigma_\mathrm{s} = 1.17 \times 10^{-3}\,\sigma_\mathrm{T}$.

::: figure fig:lim-scatter {fig=e3-13-scatter width=1}
The scattering cross-section of a bound electron from @eq:lim-scatter, in units of $\sigma_\mathrm{T}$, against $\omega/\omega_0$, with $\gamma = 0.05\,\omega_0$. (a) Both axes are logarithmic. Below the resonance the curve follows $(\omega/\omega_0)^4$ (dashed), the law of Rayleigh. Above it the curve levels off at $\sigma_\mathrm{T}$, the law of Thomson. The band of visible light for $\lambda_0 = \qty{100}{nm}$ is shaded. (b) The visible band on linear axes, for $\lambda_0 = \qty{100}{nm}$, against the bare law $(\lambda_0/\lambda)^4$. The resonance raises the blue end a little more than the red end.
:::

## From the index of air to the colour of the sky

The index of air and its scattering come from the same swing. The model ties them together, and the charge and the mass of the electron drop out.

::: derivation der:lim-air (The scattering of air from its index)
A dilute gas holds $N$ molecules per unit volume. Treat each molecule as one electron on a spring, with the plasma frequency of @eq:lim-chi written with $N$. Far from the resonance, @eq:lim-dilute-index and @eq:lim-index give
$$ n - 1 = \frac{Ne^2}{2\varepsilon_0m_\mathrm{e}(\omega_0^2 - \omega^2)} . $$
Solve for $\omega_0^2 - \omega^2$ and put it into @eq:lim-scatter with $\gamma = 0$. The factors $e^4$ and $m_\mathrm{e}^2$ cancel:
$$ \sigma_\mathrm{s} = \frac{e^4\omega^4}{6\pi\varepsilon_0^2m_\mathrm{e}^2c^4}\,\frac{4\varepsilon_0^2m_\mathrm{e}^2(n - 1)^2}{N^2e^4} = \frac{2}{3\pi}\left(\frac{\omega}{c}\right)^4\frac{(n - 1)^2}{N^2} . $$
With $\omega/c = 2\pi/\lambda$,
$$ \sigma_\mathrm{s} = \frac{32\pi^3}{3}\,\frac{(n - 1)^2}{N^2\lambda^4} . $$ {#eq:lim-rayleigh-air}
:::

@eq:lim-rayleigh-air holds for any small molecule, with many electrons or one. It needs only the measured index of the gas. Air at \qty{15}{°C} and one atmosphere holds $N = \qty{2.547e25}{m^{-3}}$ molecules. Edlén's formula gives $n - 1 = 2.778 \times 10^{-4}$ at \qty{550}{nm} [@edlen1966]. So $\sigma_\mathrm{s} = \qty{4.30e-31}{m^2}$ per molecule, and the scattering coefficient is $\beta = N\sigma_\mathrm{s} = \qty{1.10e-5}{m^{-1}}$. Green light crosses \qty{91}{km} of air at sea level, on average, before a molecule turns it aside.

The pressure at the ground is the weight of the air above each square metre, $\qty{101325}{N}$. A mean molecule of air has the mass \qty{4.81e-26}{kg}, so the column holds $2.15 \times 10^{29}$ molecules. The optical depth straight up is the number in the column times $\sigma_\mathrm{s}$:
$$ \tau = 2.15 \times 10^{29}\ \mathrm{m^{-2}} \times \qty{4.30e-31}{m^2} = 0.092 . $$
The molecules of air are not round, and the swing of their electrons does not exactly follow the field. Bodhaine and his co-workers include this with a factor of about 1.05 and find 0.097 at \qty{550}{nm} [@bodhaine1999]. B1 rounded this to 0.1 (@eq:col-tau). So the brightness of the sky follows from the index of air, measured in a laboratory.

::: example ex:lim-blue-red (Blue against red, with the index of air)
Edlén's formula gives $n - 1 = 2.805 \times 10^{-4}$ at \qty{450}{nm} and $2.758 \times 10^{-4}$ at \qty{700}{nm} [@edlen1966]. By what factor does a molecule of air scatter blue light at \qty{450}{nm} more strongly than red light at \qty{700}{nm}?

*Estimate.* The bare law of Rayleigh gives $(700/450)^4 = 5.86$, as in B1 (@ex:col-blue-red). The index is a little larger in the blue, so the factor is a little larger.

*Solution.* By @eq:lim-rayleigh-air, with the same $N$ for both colours,
$$ \frac{\sigma_\mathrm{s}(450)}{\sigma_\mathrm{s}(700)} = \left(\frac{700}{450}\right)^4\left(\frac{2.805}{2.758}\right)^2 = 5.855 \times 1.034 = 6.06 . $$

*Check.* The index of air rises towards the blue because the resonances of its molecules lie in the ultraviolet (@der:lim-index-grows). The same resonances raise the scattering of blue light by \qty{3.4}{\%} above the bare law. A single resonance at \qty{100}{nm} would give 6.22.
:::

## Why clear glass does not glow

Glass holds about a thousand times as many molecules per cubic metre as air. Yet a block of clear glass in a beam of light does not glow from the side. Why not?

In a perfectly uniform material, every small volume holds the same number of molecules. Pick a direction to the side of the beam. Each small volume then has a partner whose wave arrives half a period later in that direction, so the two waves cancel. Only straight ahead do the waves of all the molecules arrive in step. There they build the slowed wave of @der:lim-sheet, which is the index. So a uniform material does not scatter. It only refracts.

Scattering comes from the lack of uniformity. In a gas the molecules sit at random. A volume that holds $\bar{N}$ molecules on the mean holds a number that varies by about $\sqrt{\bar{N}}$. The waves from these random excesses have random phases, so their powers add. The sum is the same as if each molecule scattered on its own, which is the case that Rayleigh worked out. In a liquid or a glass the molecules are packed close, and their number varies far less. So these materials scatter much less than a gas of the same molecules would.

Glass still scatters a little. When glass sets, it keeps the small variations of density that the liquid had at that temperature. They scatter as $1/\lambda^4$, and they set the lowest loss of an optical fibre. Kao and Hockham argued in 1966 that glass could carry light over long links once its impurities were removed [@kao1966]. Today the best fibres lose only 0.14 dB per kilometre at \qty{1550}{nm} [@tamura2018]. The scattering is less at long wavelengths. Above about \qty{1.6}{\mu m} the infrared resonance of silica of @tbl:lim-resonances takes over and the glass begins to absorb.

## The blue sky and the red Sun

In clean air every molecule scatters a little sunlight, and the scattered light comes from every direction of the sky. Its spectrum is the spectrum of the Sun times $1/\lambda^4$, so it is blue. B1 explained this and the red of the setting Sun (@sec:col-scattering). With the optical depth of @der:lim-air the model can now follow the colours through the day.

Take a uniform atmosphere whose density falls with height as $\mathrm{e}^{-z/H}$. Sunlight comes in at the height $h$ above the horizon, along a path of $m$ air masses. Light scattered once towards an observer who looks straight up has the spectrum
$$ L(\lambda) \propto S(\lambda)\left(1 + \sin^2h\right)\tau\,\mathrm{e}^{-\tau}\,\frac{1 - \mathrm{e}^{-(m - 1)\tau}}{(m - 1)\tau} , $$ {#eq:lim-zenith}
where $S$ is the spectrum of the Sun above the air and $\tau(\lambda)$ is the optical depth. The factor $1 + \sin^2h$ is $1 + \cos^2\theta$ for the angle $\theta = 90° - h$ between the sunlight and the line of sight, the pattern of a dipole for light with no polarization. The last factor counts the sunlight that the air above has taken out. With the Sun high, $m$ is close to 1 and the factor is close to 1.

@fig:lim-sky follows @eq:lim-zenith and $\mathrm{e}^{-\tau m}$ from noon to sunset. The sky overhead is blue while the Sun is more than about \qty{20}{°} up, and a lighter blue at \qty{10}{°} and \qty{5}{°}. Lower down it pales to a pale cyan at \qty{2}{°} and to nearly white at sunset. Meanwhile the disc of the Sun turns yellow, then orange, then red. As the Sun sinks, the blue sunlight is scattered out of the beam on its long way, before it reaches the air overhead. So the sky overhead pales, and it darkens as well. In real air, ozone absorbs some of the orange light on the long path at sunset, which keeps the twilight sky overhead blue [@hulburt1953]. The model leaves out ozone, dust and light that is scattered twice.

::: figure fig:lim-sky {fig=e3-13-sky width=1 interactive=lim-sky}
The colours of the sky overhead and of the disc of the Sun in a model of clean air. The model takes one scattering, the optical depth of @der:lim-air with the factor 1.05, the air mass of Kasten and Young [@kasten1989], and the Sun as a black body at \qty{5772}{K}. (a) The spectrum of the sky overhead from @eq:lim-zenith, for the Sun \qty{60}{°} and \qty{5}{°} above the horizon, each scaled to 1 at its top. (b) The colour of the sky overhead (upper row) and of the Sun (lower row) for heights of the Sun from \qty{90}{°} to \qty{0}{°}. Each square is scaled so that its brightest channel is the same, so only the colour changes. Ozone, dust and multiple scattering are left out.
:::

## Clouds and milk

A drop in a cloud is about \qty{10}{\mu m} across, many wavelengths. A drop this large acts on light as a small ball of glass. It reflects and refracts light by the ray optics of Chapter 2, which has no wavelength in it. So a cloud scatters all colours alike, and it is white (@fig:col-drops). Particles of smoke and the drops of fat in milk lie between molecules and cloud drops in size. They scatter blue more than red, but less steeply than $1/\lambda^4$. E4, Chapter 11, "Scattering", works out the scattering of spheres of any size and the polarization of the sky.

::: check chk:lim-scattering
1. By what factor does a bound electron with $\lambda_0 = \qty{100}{nm}$ scatter violet light of \qty{400}{nm} more strongly than red light of \qty{700}{nm}? Compare with the bare law.
2. The column of air above \qty{1}{m^2} holds $2.15 \times 10^{29}$ molecules. Use $\sigma_\mathrm{s} = \qty{1.59e-30}{m^2}$ at \qty{400}{nm} to find the optical depth straight up.
3. Why does a perfect crystal at rest scatter no light to the side, while a gas of the same molecules does?
4. Why is the light of the sky overhead blue, while the Sun on the horizon is red?
:::
