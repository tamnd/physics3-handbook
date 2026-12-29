---
title: Light in matter
---

Send a narrow beam of sunlight through a glass prism, and it leaves as a band of colours, with violet turned most and red least. The same glass lets all visible light through but stops ultraviolet light of short wavelength. A slab of the crown glass N-BK7 \qty{10}{mm} thick passes more than \qty{99}{\%} of the light at \qty{400}{nm}, but only \qty{30}{\%} at \qty{300}{nm} [@schott2014nbk7]. And on a clear day the sky above us is blue, though the Sun is white.

::: figure fig:lim-opening {fig=e3-13-opening width=1}
Three faces of light in glass, computed from the data of SCHOTT for N-BK7. (a) White light through a prism of $60^\circ$ at minimum deviation. Blue light of \qty{486}{nm} is turned by $39.14^\circ$ and red light of \qty{656}{nm} by $38.43^\circ$; the fan is drawn five times wider than it is. (b) The index of the glass from \qty{300}{nm} to \qty{1000}{nm}. It is larger for short wavelengths and grows faster towards the ultraviolet. (c) The share of the light that \qty{10}{mm} of the glass passes, without the reflections at its faces. Below about \qty{330}{nm} it falls fast.
:::

Chapter 1 found that the index of a material depends on the frequency of the light, because only the light electrons can follow so fast a field (@sec:lit-matter). Chapter 2 measured an index with a prism at minimum deviation, and saw that glass bends blue more than red (@sec:rfr-plates-prisms). Neither chapter said why. Why does the index of glass depend on the colour, and what do the electrons in glass do when light goes through it?

This chapter answers with one model, an electron held near its atom by a spring and shaken by the field of the light. It first builds the model, finds the polarization that the shaken electrons give, and from it the index $n(\omega)$. Two indices of a real glass then fix the frequency of its spring (@sec:lim-resonance-glass). Next the chapter looks close to the resonance of the spring. There the index becomes a complex number, whose real part sets the speed of the wave and whose imaginary part sets its absorption. The two parts always come together (@sec:lim-resonance). Later sections fit the **Sellmeier equation** to measured indices of glass and water, and find the **Abbe number** of a glass. They follow pulses with the **group index** and absorption with the **Beer-Lambert law**. Metals follow, with free electrons that respond up to the **plasma frequency**. They explain the blue sky and the white clouds. A lab measures the dispersion of a water prism with the phone spectrometer of Chapter 12, and six misconceptions close the chapter.

## Goals

After this chapter you can:

- build the Lorentz oscillator model, an electron on a spring driven by the field of light, and find from it the polarization and the index $n(\omega)$;
- explain normal and anomalous dispersion and the absorption near a resonance, with the real and the imaginary parts of the index;
- fit the Sellmeier equation to measured indices of glass and water, and find the Abbe number;
- use the group index and the group velocity in glass and in fibres;
- explain absorption with the law of Beer and Lambert, and the blue sky and the white of clouds;
- measure the dispersion of a water prism or a glass prism with the phone spectrometer.

## Are you ready?

This chapter uses the driven oscillator of M2, the dielectrics of E1, and the index and the prism of Chapters 1 and 2. Try the questions, and if an answer is wrong, read the part that the question names.

::: check chk:lim-ready
1. A damped oscillator with the natural frequency $\omega_0$ and the damping rate $\gamma$ is driven at the frequency $\omega$. Write its complex amplitude for the force $F_0\cos\omega t$. (M2, @eq:rsn-complex-amplitude)
2. For the oscillator of question 1, what is the phase lag of the motion behind the force far below the resonance, at the resonance, and far above it? (M2, @eq:rsn-lag)
3. How wide is the curve of the mean power of a driven oscillator, from one half-power point to the other? (M2, @eq:rsn-width)
4. A field of \qty{1.0e4}{V/m} acts on a dielectric with the susceptibility $\chi = 1.25$. Find its polarization. (E1, @eq:cap-chi)
5. Find the modulus and the angle of the complex number $1/(3 + 4\mathrm{i})$. (M2, @sec:rsn-driven)
6. A prism of $60^\circ$ turns a ray by $38.65^\circ$ at minimum deviation. Find its index. (Chapter 2, @eq:rfr-min-deviation)
:::

## Predict

::: figure fig:lim-predict {fig=e3-13-predict width=0.8}
A hollow prism with thin glass walls is filled with a gas. The gas has one strong absorption line, in the yellow. White light falls on the prism. Take the air outside as vacuum.
:::

Before you read on, write down your answer to this question about @fig:lim-predict. Light at the line itself is absorbed. Where does the light go whose colour lies a little to the red side of the line, and where does the light a little to the blue side go? Is each bent more or less than the light far from the line, or bent the other way? @sec:lim-resonance gives the answer.
