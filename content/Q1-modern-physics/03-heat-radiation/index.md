---
title: Heat radiation and Planck's law
---

::: figure fig:bbr-opening {fig=q1-03-opening width=1 alt="A plot of brightness in MJy per steradian, from 0 to 400, against frequency from 0 to 700 GHz. 43 points from 68 to 640 GHz rise to a peak of about 384 near 160 GHz and fall to near zero. Each point has a vertical error bar drawn 400 times longer than the measured uncertainty. Near the peak the bars are a few units long; the last few points, above 600 GHz, have the longest bars, up to about 110. A smooth curve for a black body at 2.725 K passes through every error bar."}
The spectrum of the sky at microwave frequencies, measured by the instrument FIRAS on the satellite COBE (dots) [@fixsen1996], and the spectrum of a black body at $\qty{2.725}{K}$ (curve). The error bars are drawn 400 times longer than the measured uncertainties, or they would be too short to see. The curve passes through all 43 bars.
:::

From 1989 to 1990 the satellite COBE measured the spectrum of the microwave light that comes from all directions of the sky. The points of @fig:bbr-opening came out on a smooth curve, and the curve agrees with them within their uncertainties. Near the peak these uncertainties are about 5 parts in 100 000 of the peak value [@fixsen1996]. The same shape, stretched along the axes, describes the light of the Sun and of a hot filament. Chapter 1 tried to predict this shape from classical physics and got the Rayleigh-Jeans law. That law fits only the left edge of the plot, and it gives an infinite energy (@sec:cri-cavity).

The question of this chapter: the Sun, a lamp and the sky at $\qty{2.7}{K}$ send out the same shape of spectrum. What fixes the shape, and what does it tell us about light and matter?

The answer came in 1900 from Max Planck. He found a formula that fits all the measurements. But to derive it, he had to let the oscillators that send out the light have energies only in steps of $h\nu$. The constant $h$ that he found is the constant of all of quantum physics.

The first three sections collect the facts that any theory of heat radiation must explain. The first defines a black body and shows that a hole in a hot cavity is one. It also gives the measure of the light that a surface sends out, the spectral radiance (@sec:bbr-black-body). The laws of Stefan and Wien describe how the total power and the peak of the spectrum change with the temperature. They also give the temperature of the Sun (@sec:bbr-stefan-wien). Then the modes of Chapter 1 meet the measurements of 1900. The Rayleigh-Jeans law fits at long wavelengths and Wien's law at short wavelengths, but neither fits everywhere (@sec:bbr-modes). With the energy quantum $h\nu$ Planck's law follows, and it fits the readings at all temperatures (@sec:bbr-planck). Its integral gives the constant of Stefan, and the root of one equation gives the constant of Wien (@sec:bbr-integrals). A fit of the law to the FIRAS data measures the temperature of the sky. It also shows how a statistical uncertainty differs from a systematic one (@sec:bbr-cmb). The last part of the chapter applies the same steps of energy to the heat capacity of solids. Then a home lab measures the temperature of a lamp filament.

## Goals

- Define a black body and the spectral radiance per unit frequency and per unit wavelength. Change from one to the other with the factor $c/\lambda^2$.
- State Kirchhoff's law with its conditions, and explain why a small hole in a cavity is a black body.
- Use the laws of Stefan and Wien to get the temperature of the Sun and the power that a body sends out.
- Explain why the peak of a spectrum depends on the variable of the plot.
- Compare the Rayleigh-Jeans law and Wien's law of 1896 with the measurements of Rubens and Kurlbaum. Say where each fails.
- Derive the mean energy of an oscillator with steps $h\nu$, and from it Planck's law and its two limits.
- Get $\sigma$ from the integral $\pi^4/15$, and $b$ from the root of $x = 5(1 - e^{-x})$.
- Fit Planck's law to the FIRAS data by least squares. Tell apart the statistical uncertainty of the fit and the systematic uncertainty of the temperature.
- Derive Einstein's heat capacity of a solid, fit the Einstein temperature to Weber's diamond, and say where the model fails.
- Measure the temperature of a lamp filament from its resistance, and test how its power grows with the temperature. Check the temperature with two spectra.

## Prerequisites

You need from Chapter 1 the modes of a cavity and the Rayleigh-Jeans law (@sec:cri-cavity), and the equipartition theorem (@sec:cri-equipartition). You need from E1 Electricity and Magnetism the intensity of an electromagnetic wave (@sec:emw-energy). The mathematics is the change of variable in an integral and the solid angle (math3:N1, Chapter 12).

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. A box is painted black inside and has a small hole. Is the hole blacker or less black than the paint?
2. The temperature of a hot plate doubles, from $\qty{500}{K}$ to $\qty{1000}{K}$. Does the power that it sends out grow by 2, by 4 or by 16?
3. The spectrum of the Sun has its peak in the green, near $\qty{500}{nm}$. If you plot the same spectrum per unit frequency, is the peak still at $\qty{500}{nm}$?
4. At long wavelengths, does the radiation of a body grow with the temperature as $T$, as $T^4$, or not at all?
