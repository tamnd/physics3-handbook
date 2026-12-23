---
title: Misconceptions
---

Six wrong ideas about the physics of 1900 are common, in books as well as in class. Each one below comes with the evidence against it.

::: misconception mis:cri-small-gaps (In 1900 physics had only small gaps left)
Kelvin's lecture of 1900 named two clouds, not a finished physics (@sec:cri-classical-physics). No one has found in his writings the phrase that physics had only to measure the next decimal place. The gaps were not small. This chapter finds four failures of one set of assumptions. Hydrogen at $\qty{50}{K}$ has $C_V = \frac{3}{2}R$ instead of the $\frac{7}{2}R$ of equipartition (@ex:cri-hydrogen-cold), and the energy of a cavity is infinite (@sec:cri-cavity). A classical atom collapses in $\qty{1.56e-11}{s}$ (@ex:cri-collapse). In light of $\qty{1}{W/m^2}$ the electrons of Lenard leave the metal at once, not after $\qty{32}{s}$ (@est:cri-delay). Each failure needed a new physics, not a better decimal.
:::

::: misconception mis:cri-uv-planck (The ultraviolet catastrophe led Planck to the quantum)
Planck found his law in October 1900 to fit the measurements of Rubens and Kurlbaum in the far infrared, where the Rayleigh-Jeans law nearly holds. It also had to fit those of Lummer and Pringsheim at shorter wavelengths [@kragh2000]. He did not use equipartition. Rayleigh's note of June 1900 had a factor that made the energy fall at short wavelengths [@rayleigh1900]. The law with the constant of @sec:cri-cavity dates from 1905 [@jeans1905]. The name "ultraviolet catastrophe" is from 1911, in a paper of Paul Ehrenfest [@ehrenfest1911]. The catastrophe shows why classical physics must fail, but it came after the quantum, not before it. Chapter 3 tells the order of events.
:::

::: misconception mis:cri-vibration-half (A vibration takes $\frac{1}{2}k_\mathrm{B}T$)
@thm:cri-equipartition gives $\frac{1}{2}k_\mathrm{B}T$ to each quadratic term of the energy, not to each motion. A vibration has two such terms, the kinetic energy and the potential energy of the spring (@der:cri-half-kt), so it takes $k_\mathrm{B}T$. The data of @sec:cri-equipartition agree. An atom of a solid vibrates in three directions, so a mole has $3R$, the law of Dulong and Petit. With $\frac{1}{2}k_\mathrm{B}T$ per vibration it would have only $\frac{3}{2}R = \qty{12.5}{J/(mol.K)}$. Copper has $\qty{24.4}{J/(mol.K)}$ at $\qty{298}{K}$ and lead $\qty{26.8}{J/(mol.K)}$ (@fig:cri-solids). Hydrogen at $\qty{3000}{K}$, with its vibration free, has $C_V = 3.46R$ [@chase1998]. This is close to the $\frac{7}{2}R$ of three translations, two rotations and one vibration with two terms. It is well above the $3R$ that $\frac{1}{2}k_\mathrm{B}T$ per vibration would give.
:::

::: misconception mis:cri-rj-everywhere (The Rayleigh-Jeans law is wrong at all frequencies)
The law of @sec:cri-cavity fails at high frequency but holds at low frequency. There a mode has $h\nu \ll k_\mathrm{B}T$, in the language of Chapter 3. You can see this in @fig:cri-misc-ratio, which shows the ratio of the law to the spectrum of the cosmic microwave background. At the lowest point of FIRAS, $\qty{68}{GHz}$, the law is 1.93 times too large (@ex:cri-firas-low), and the ratio falls towards 1 below it. Compared with the law of Chapter 3, which fits every point of FIRAS, the ratio is 1.037 at $\qty{4.08}{GHz}$. That is the frequency at which the background was found in 1965. At $\qty{1.42}{GHz}$, the line of hydrogen that radio telescopes use, the ratio is 1.013. Radio astronomers state the brightness of the sky as a temperature by the Rayleigh-Jeans law, because there it is accurate to about one percent.
:::

::: figure fig:cri-misc-ratio {fig=q1-01-misc-ratio width=0.8 alt="A plot of the ratio of the Rayleigh-Jeans law at 2.725 K to the spectrum of the cosmic microwave background, on a log scale from 1 to 10 000, against the frequency on a log scale from 1 to 1000 GHz. A curve rises from near 1 at 1 GHz, through 1.04 at 4.08 GHz and 1.93 at 68 GHz, and grows fast above 100 GHz. The FIRAS points lie on the curve from 68 to about 640 GHz. Two marks show 1.42 and 4.08 GHz."}
The Rayleigh-Jeans law at $\qty{2.725}{K}$ divided by the measured brightness of the cosmic microwave background (dots, FIRAS [@fixsen1996]) and by the law of Chapter 3 (curve), against the frequency. The ratio is 1.93 at the lowest point of FIRAS and tends to 1 at low frequency. The marks show the line of hydrogen at $\qty{1.42}{GHz}$ and the frequency at which the background was found in 1965, $\qty{4.08}{GHz}$.
:::

::: misconception mis:cri-brighter-faster (Brighter light frees faster electrons)
Lenard found in 1902 that the largest energy of the electrons does not depend on the power of the light [@lenard1902]. Brighter light of the same colour frees more electrons, and the current is larger, but the voltage that stops them all is the same (@fig:cri-iv-sketch). What changes the largest energy is the colour of the light: light of a shorter wavelength needs a larger stopping voltage. A wave predicts the opposite on both points (@sec:cri-light-electrons). Chapter 4 gives the energy against the frequency from the measurements of Millikan.
:::

::: misconception mis:cri-one-colour (A hot body glows with one colour)
A hot solid sends out a continuous band of wavelengths, not one colour. The colour that you see is the mix. In @fig:cri-misc-colour you see the measured shape of the spectrum, which Chapter 3 derives, at four temperatures. At $\qty{1000}{K}$ the body sends out 3000 times more light per nanometre at $\qty{650}{nm}$ than at $\qty{450}{nm}$, and it looks dull red. At $\qty{3000}{K}$ the factor is only 4.2, and the mix looks yellow-white. The filament bulb of the lab gives a band from $\qty{423}{nm}$ to beyond $\qty{600}{nm}$ (@fig:cri-lab-spectra). A gas of atoms is different: it gives lines (@sec:cri-atoms). A sodium lamp looks yellow because it gives two lines near $\qty{589}{nm}$, not because it is a hot body at some temperature.
:::

::: figure fig:cri-misc-colour {fig=q1-01-misc-colour width=0.8 alt="A plot of the brightness of a hot body per unit wavelength, divided by its value at 700 nm, on a log scale from 0.000001 to 10, against the wavelength from 400 to 700 nm. Four curves for 1000, 1500, 3000 and 5800 K all span the whole range. The 1000 K curve rises steeply from about 0.000003 at 400 nm to 1 at 700 nm; the 3000 K curve rises gently; the 5800 K curve lies a little above 1, at about 1.2 at 450 nm."}
The shape of the spectrum of a hot body in the visible, from the law of Chapter 3, for four temperatures, each divided by its value at $\qty{700}{nm}$. Each curve covers every colour; the temperature changes the slope. A body at $\qty{5800}{K}$, near the temperature of the surface of the Sun, sends out slightly more blue than red, and its mix looks white.
:::
