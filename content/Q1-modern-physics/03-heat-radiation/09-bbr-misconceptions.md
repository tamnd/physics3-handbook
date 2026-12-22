---
title: Misconceptions
---

Six wrong ideas about heat radiation and Planck's law are common, in books as well as in class. Each one below comes with the evidence against it.

::: misconception mis:bbr-black-looks-black (A black body looks black)
A black body absorbs all the light that falls on it, but it also sends out light, the spectrum of Planck's law at its temperature (@sec:bbr-black-body). It looks black only when it is cool. At $\qty{295}{K}$ the peak of $B_\lambda$ is at $\qty{9.8}{\micro m}$, in the far infrared, and the part of the exitance between $\qty{400}{nm}$ and $\qty{700}{nm}$ is $1.3 \times 10^{-23}\ \mathrm{W/m^2}$, which no eye can see. The visible part grows fast with the temperature, @fig:bbr-misc-glow: $4.7 \times 10^{-4}\ \mathrm{W/m^2}$ at $\qty{800}{K}$, a dim red glow in a dark room, and $\qty{1.51e5}{W/m^2}$ at $\qty{2700}{K}$, the filament of a lamp. The Sun is near a black body at $\qty{5772}{K}$, and it is the brightest thing in the sky. A small hole in a furnace is the best black body in the laboratory, and it glows as bright as the walls inside.
:::

::: figure fig:bbr-misc-glow {fig=q1-03-misc-glow width=1 alt="A plot of the visible exitance in watts per square metre, from 10 to the minus 8 to 10 to the 8 on a logarithmic axis, against temperature from 600 to 6000 K. One curve rises steeply from 10 to the minus 7 at 600 K, then less steeply, to 3 times 10 to the 7 at 6000 K. Three dots on it are labelled 800 K dim red, near 5 times 10 to the minus 4, lamp 2700 K, near 10 to the 5, and Sun 5772 K, near 10 to the 7."}
The exitance of a black body between $\qty{400}{nm}$ and $\qty{700}{nm}$, $\pi$ times the integral of @eq:bbr-planck-lambda, against its temperature. From $\qty{800}{K}$, where the glow first shows in the dark, to the Sun it grows by a factor of $5 \times 10^{10}$. A lamp at $\qty{2700}{K}$ sends out 5.0 percent of its exitance as visible light, and the Sun 36.6 percent.
:::

::: misconception mis:bbr-peak-body (The peak of a spectrum is a property of the body)
The peak depends on the variable of the plot as well as on the body. A spectrum per unit wavelength and a spectrum per unit frequency differ by the factor $c/\lambda^2$ (@eq:bbr-jacobian), and this factor moves the peak. For the Sun, $B_\lambda$ has its peak at $\qty{502}{nm}$, in the green, and $B_\nu$ at light of $\qty{883}{nm}$, in the infrared (@fig:bbr-two-peaks, @sec:bbr-stefan-wien). For the background radiation, $B_\lambda$ has its peak at $\qty{1.063}{mm}$ and $B_\nu$ at $\qty{160.2}{GHz}$, a wavelength of $\qty{1.87}{mm}$. Both numbers are correct; they answer two different questions. The total power, the integral under either curve, does not depend on the variable.
:::

::: misconception mis:bbr-planck-photons (Planck found the photon in 1900)
Planck gave the steps $h\nu$ to the energy of the oscillators in the walls of a cavity, the matter, and not to the light (@sec:bbr-planck). He treated the light in the cavity with Maxwell's theory, as a wave. For years he took the steps as a formal device and tried to derive them from classical physics [@kragh2000]. The idea that light itself comes in quanta of $h\nu$ is Einstein's, of 1905, and for many years Planck did not accept it. Chapter 4 gives the evidence for light quanta, the photoelectric effect and the scattering of X-rays by electrons.
:::

::: misconception mis:bbr-uv-catastrophe (The ultraviolet catastrophe was measured)
No measurement ever showed a radiation that grows without limit at short wavelengths. The "catastrophe" is a property of the Rayleigh-Jeans law, which gives every mode the energy $k_\mathrm{B}T$ and so an infinite total (@sec:bbr-modes). Paul Ehrenfest gave it its name in 1911 [@ehrenfest1911]. The measurements of 1900 that made Planck change his law were at the other end of the spectrum. Rubens and Kurlbaum found at $\qty{51.2}{\micro m}$, in the far infrared, that the radiation grows in proportion to $T$, where Wien's law gave a limit (@xp:bbr-rubens-kurlbaum). At short wavelengths, in the visible and the near infrared, the measurements agreed with Wien's law, and later with Planck's.
:::

::: misconception mis:bbr-only-peak (A hot body sends out light mainly at its peak wavelength)
The spectrum of a black body is broad, @fig:bbr-misc-band. Only 13 percent of the exitance lies within 10 percent of $\lambda_\mathrm{max}$. A quarter lies at wavelengths below the peak and three quarters above it, and 28 percent lies beyond $2\lambda_\mathrm{max}$. The shape is the same for every temperature, only stretched (@sec:bbr-integrals). This is why a lamp at $\qty{2700}{K}$, with its peak at $\qty{1.07}{\micro m}$ in the infrared, still gives visible light. It is also why the Sun, with its peak in the green, looks white and not green: its light covers all the visible band.
:::

::: figure fig:bbr-misc-band {fig=q1-03-misc-band width=1 alt="A plot of the spectrum over its peak value, from 0 to 1, against the wavelength over the peak wavelength, from 0 to 5. One curve rises from 0 near 0.3 to 1 at 1 and falls slowly, to 0.41 at 2, 0.14 at 3 and 0.03 at 5. The area under the curve left of 1 is shaded light and labelled 25 percent; the area right of 1 is labelled 75 percent. A darker band from 0.9 to 1.1 has a leader line to the words 13 percent within 10 percent of the peak."}
Planck's spectrum $B_\lambda$ over its peak value against $\lambda/\lambda_\mathrm{max}$, the same curve at every temperature. A quarter of the exitance is at wavelengths below the peak, and 13 percent is within 10 percent of it (dark band).
:::

::: misconception mis:bbr-cmb-stars (The background radiation is the light of distant stars)
The light of stars is the spectrum of many bodies at many temperatures, from $\qty{3000}{K}$ to $\qty{30000}{K}$, seen through dust, and it is not one black body. The background fits one Planck curve at $\qty{2.725}{K}$ to 5 parts in 100 000 of the peak (@sec:bbr-cmb). It is also the same in all directions to 1 part in $10^5$, after the motion of the Earth is taken out, while the stars are in the plane of the Galaxy. The amount also does not fit: the background has about 411 photons in each cubic centimetre (@eq:bbr-photon-number), far more than all the starlight in the space between the galaxies. A black body needs matter and light in equilibrium, and the early universe, hot and dense, gives that equilibrium.
:::
