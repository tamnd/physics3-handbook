---
title: Frequency and size
---

Why does a large bell sound low and a small bell high? A cello sounds lower than a violin, and a large dog barks lower than a small one. Dimensional analysis gives the law of the frequency, and the square-cube law gives its exponent. But the exponent is not the same for all bodies.

## A string

Start with a string of length $L$, held at its two ends, with the tension $F_\mathrm{T}$ and the mass $\mu$ for each unit of length. Its lowest frequency is
$$ f = \frac{1}{2L}\sqrt{\frac{F_\mathrm{T}}{\mu}} . $$ {#eq:scl-string}
Dimensional analysis gives the form $f \propto (1/L)\sqrt{F_\mathrm{T}/\mu}$, and the factor $\frac{1}{2}$ comes from the waves on a string in M2 Oscillations and Waves. Now make the strings of two instruments from one material, at the same stress. Then $F_\mathrm{T}/\mu$ is the stress over the density, which is the same for both, and
$$ f \propto \frac{1}{L} . $$ {#eq:scl-string-size}
So the longer string sounds lower, if the material and the stress stay the same.

::: example ex:scl-cello (A cello and a violin)
The strings of a violin vibrate over a length of about 33 cm, and those of a cello over about 69 cm. Predict the ratio of their pitches for strings of one material at the same stress. The strings G, D and A of a cello are tuned one octave below those of a violin. An octave is a factor of 2 in frequency.

*Prediction.* By @eq:scl-string-size, $f_\text{violin}/f_\text{cello} = 69/33 = 2.09$.

*Meaning.* The prediction is 5 % above the octave. The strings of real instruments differ in their material and their stress, and the octave is a choice of the makers. The cello is about twice as long as the violin because its strings are an octave lower.
:::

## A beam

A string is pulled back by its tension. What pulls back a ruler held at one end, or the prong of a tuning fork? Both are beams that bend. The stiffness of the material against bending, the modulus of Young $E$, pulls the beam back, and its density $\rho$ gives it inertia. Take a beam held at one end, of length $L$ and of thickness $t$ in the direction of the bending. Its lowest frequency is
$$ f = 0.162\,\frac{t}{L^{2}}\sqrt{\frac{E}{\rho}} . $$ {#eq:scl-beam}
The number 0.162 comes from the theory of a bending beam. Dimensional analysis by itself cannot give the form, because $t$ and $L$ are two lengths, so the physics of bending must decide. The stiffness at the free end grows as $t^{3}$ and the mass as $t$, so the frequency grows as $\sqrt{t^{3}/t} = t$. The stiffness falls as $1/L^{3}$ while the mass grows as $L$, so $f$ falls as $\sqrt{1/L^{4}} = 1/L^{2}$. @fig:scl-modes shows the two shapes of vibration.

::: figure fig:scl-modes {fig=f1-07-modes width=1 interactive=scl-ruler-modes}
The lowest mode of vibration of a string held at its two ends, and of a beam held at one end. The beam bends with the largest motion at its free end. Not to scale.
:::

What exponent does a beam then have? It depends on how it grows, and two cases give two exponents.

- *Isometric scaling.* When $t$ and $L$ grow by one factor, $t/L^{2} \propto 1/L$, and $f \propto 1/L$ as for a string. A large bell of one shape sounds lower in proportion to its size.
- *The same thickness.* When only $L$ changes, as for a ruler that you push further over the edge of a table, $f \propto L^{-2}$.

::: example ex:scl-ruler-half (A ruler at half its length)
A ruler of steel with $t = \qty{0.80}{mm}$ is held at one end. Its free length is 10 cm. Take $E = \qty{200}{GPa}$ and $\rho = \qty{7900}{kg/m^3}$. Find its frequency, and the frequency at half the free length.

*At 10 cm.* $\sqrt{E/\rho} = \qty{5032}{m/s}$, so $f = 0.162 \times 0.00080/0.10^{2} \times 5032 = \qty{65}{Hz}$.

*At 5 cm.* $f \propto L^{-2}$, so the frequency is $2^{2} = 4$ times higher: 260 Hz.

*Meaning.* Halving the length raises the pitch by two octaves. A ruler of the same shape at half the size, half as thick too, would rise by one octave only.
:::

Other bodies follow other laws. A pendulum has $f \propto L^{-1/2}$ (Chapter 4). On water much deeper than the wavelength, the frequency of a wave falls as the inverse square root of that wavelength. A string, a bell and a pendulum all vibrate. But the forces that pull them back differ, and so do the exponents.

::: check chk:scl-vibrations
1. A guitar string vibrates over 65 cm at 110 Hz. You press it down so that it vibrates over 52 cm at the same tension. Find the new frequency.
2. A tuning fork is made 1.5 times larger in every length. By what factor does its frequency change?
3. A ruler held at one end vibrates at 80 Hz. You push it further out, to 1.25 times the free length. Find the new frequency.
:::
