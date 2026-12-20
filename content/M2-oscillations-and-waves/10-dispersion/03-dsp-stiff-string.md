---
title: The stiff string
---

The ideal string of Chapter 6 bends with no effort. Only its tension pulls it back to straight, and all its waves move at one speed $v = \sqrt{F_\mathrm{T}/\mu}$. Its modes of Chapter 8 have the frequencies $f_1, 2f_1, 3f_1, \dots$, an exact harmonic series. A real wire of steel also resists bending. This adds a second restoring force, and that force is stronger for short waves than for long waves. So the string becomes dispersive, and its overtones are no longer exact multiples of the fundamental. A [piano tuner]{.idx key="piano!tuning"} hears this effect in every octave.

## The bending force {#sec:dsp-bending}

Bend a straight wire into an arc, as in @fig:dsp-stiff-bending (a). The outer side of the arc becomes longer, and the inner side becomes shorter. The steel on the outer side pulls back like a stretched spring, and the steel on the inner side pushes back like a squeezed spring. Together they try to turn the ends of the piece back and make it straight again. The sharper the bend, the larger these strains and the larger the push back. Unlike the tension, this force acts even when the string is slack.

::: figure fig:dsp-stiff-bending {fig=m2-10-stiff-bending width=0.9}
(a) A bent piece of wire. The dashed line is the middle of the wire, which keeps its length. (b) Two waves of the same height on a wire. The curvature of $y = A\sin kx$ at a crest is $Ak^2$, so half the wavelength gives four times the curvature.
:::

How sharp is the bend of a wave? The curvature of a gentle curve $y(x)$ is $\partial^2 y/\partial x^2$. For a wave $y = A\sin kx$ it is $-Ak^2\sin kx$. @fig:dsp-stiff-bending (b) shows that a wave with half the wavelength bends the wire four times as sharply. The [bending moment]{.idx} in the wire is proportional to the curvature. The net force on a short piece comes from the change of that moment along the wire, and this takes two more derivatives. The result, which Volume M7 (Continuum Mechanics and Elasticity) derives from the strains in the wire, is a force per length
$$ -Y I_\text{area}\,\frac{\partial^4 y}{\partial x^4} $$ {#eq:dsp-bending-force}
on the wire. Here $Y$ is [Young's modulus]{.idx} of the material, and $I_\text{area}$ is the area moment of the cross section. It measures how far the material of the cross section lies from the middle line. For a round wire of radius $r$, $I_\text{area} = \pi r^4/4$. It is not the moment of inertia of M1, though its formula looks similar. A thick wire is much stiffer than a thin wire: twice the radius gives 16 times the bending force.

Add this force to the tension force of Chapter 6. Newton's second law for a short piece of the wire, per length, is then
$$ \mu\,\frac{\partial^2 y}{\partial t^2} = F_\mathrm{T}\,\frac{\partial^2 y}{\partial x^2} - Y I_\text{area}\,\frac{\partial^4 y}{\partial x^4}. $$ {#eq:dsp-stiff-wave}
A **stiff string** is a string whose wire resists bending, so that its motion obeys @eq:dsp-stiff-wave and not only the wave equation.

::: derivation der:dsp-stiff-dispersion (The dispersion relation of a stiff string)
Try a travelling wave $y = A\cos(\omega t - kx)$ in @eq:dsp-stiff-wave. Each derivative in $t$ gives a factor $\omega$, and each derivative in $x$ gives a factor $k$, with the signs
$$ \frac{\partial^2 y}{\partial t^2} = -\omega^2 y, \qquad \frac{\partial^2 y}{\partial x^2} = -k^2 y, \qquad \frac{\partial^4 y}{\partial x^4} = k^4 y. $$
Put them in @eq:dsp-stiff-wave:
$$ -\mu\omega^2 y = -F_\mathrm{T}k^2 y - Y I_\text{area}k^4 y. $$
This is true at all $x$ and $t$ only if the factors of $y$ agree. Divide by $-\mu y$ and use $v^2 = F_\mathrm{T}/\mu$:
$$ \omega^2 = v^2k^2 + \beta k^4, \qquad \beta = \frac{Y I_\text{area}}{\mu}. $$ {#eq:dsp-stiff-string}
For a round wire of radius $r$ and density $\rho$, $I_\text{area} = \pi r^4/4$ and $\mu = \rho\pi r^2$, so
$$ \beta = \frac{Y r^2}{4\rho}. $$ {#eq:dsp-beta-wire}
:::

The bending coefficient $\beta$ has the unit $\mathrm{m^4/s^2}$, so that $\beta k^4$ has the unit of $\omega^2$. For long waves, $\beta k^2 \ll v^2$, and the string is ideal: $\omega = vk$. For short waves the term $\beta k^4$ takes over, and $\omega$ grows as $k^2$. @fig:dsp-stiff-dispersion (a) shows the curve. It bends upward away from the straight line of the ideal string.

::: figure fig:dsp-stiff-dispersion {fig=m2-10-stiff-dispersion width=0.9}
(a) The dispersion relation of a stiff string, @eq:dsp-stiff-string, and of the ideal string. (b) The phase velocity and the group velocity of the stiff string, in the same range of $k$. The dotted line is the speed $v$ of the ideal string.
:::

With the definitions of @sec:dsp-phase-group, the phase velocity and the group velocity are
$$ v_\mathrm{p} = \frac{\omega}{k} = \sqrt{v^2 + \beta k^2}, \qquad v_\mathrm{g} = \frac{\mathrm{d}\omega}{\mathrm{d}k} = \frac{v^2 + 2\beta k^2}{\sqrt{v^2 + \beta k^2}}. $$
Both grow with $k$, so short waves on a stiff string move faster than long waves. The group velocity is larger than the phase velocity, as @fig:dsp-stiff-dispersion (b) shows. This is the opposite of deep water in @sec:dsp-water. A sharp pluck of a stiff wire sends the short waves ahead of the long ones.

## The overtones of a stiff string {#sec:dsp-overtones}

Fix the string at $x = 0$ and $x = L$. We take ends that hold the wire in place but let it turn freely. Then the modes of Chapter 8 still fit: $y = \sin(n\pi x/L)\cos\omega_n t$ satisfies @eq:dsp-stiff-wave and is zero at both ends. Real piano strings are held more firmly at the ends, and this changes the result below by a small amount [@fletcher1998].

::: derivation der:dsp-overtones (The frequencies of the overtones)
Mode $n$ has the wave number $k_n = n\pi/L$. Put it in @eq:dsp-stiff-string:
$$ \omega_n^2 = v^2k_n^2 + \beta k_n^4 = v^2k_n^2\left(1 + \frac{\beta k_n^2}{v^2}\right) = v^2k_n^2\left(1 + \frac{\pi^2\beta}{v^2L^2}\,n^2\right). $$
Take the square root and divide by $2\pi$. With $v k_n/(2\pi) = n v/(2L)$,
$$ f_n = n\,\frac{v}{2L}\sqrt{1 + Bn^2}, \qquad B = \frac{\pi^2\beta}{v^2L^2}. $$ {#eq:dsp-overtones}
Here $B$ is a pure number, not the magnetic field of E1. For a round wire of diameter $d = 2r$, @eq:dsp-beta-wire and $v^2 = F_\mathrm{T}/\mu$ with $\mu = \rho\pi d^2/4$ give
$$ B = \frac{\pi^3 Y d^4}{64\,F_\mathrm{T}L^2}. $$ {#eq:dsp-inharmonicity}
The fundamental is $f_1 = (v/2L)\sqrt{1 + B}$. Divide:
$$ \frac{f_n}{n f_1} = \sqrt{\frac{1 + Bn^2}{1 + B}} \approx 1 + \frac{B}{2}\left(n^2 - 1\right), $$ {#eq:dsp-overtone-ratio}
where the last step uses $\sqrt{1 + \epsilon} \approx 1 + \epsilon/2$ for small $\epsilon$ and keeps only the first order in $B$. It holds while $Bn^2 \ll 1$.
:::

::: lean der:dsp-overtones
Lean checks @eq:dsp-overtones and the exact form of @eq:dsp-overtone-ratio, for $v > 0$, $L > 0$, $\beta \ge 0$ and each mode $n \ge 1$. It takes $f_n = \omega_n/(2\pi)$ with $\omega_n^2 = v^2k_n^2 + \beta k_n^4$ and $k_n = n\pi/L$. Lean does not check the approximation for small $B$, or @eq:dsp-inharmonicity for a round wire.
:::

The number $B$ is the [inharmonicity]{.idx} of the string. For $B = 0$ the overtones are exact multiples of $f_1$. For $B > 0$ overtone $n$ is sharp by the fraction $B(n^2 - 1)/2$, and this grows as $n^2$. Musicians measure small ratios of frequency in [cents]{.idx key="cent (music)"}: one cent is $1/1200$ of an octave, so a ratio $r$ is $1200\log_2 r$ cents. For small $B$, overtone $n$ is sharp by about $865.6\,B(n^2 - 1)$ cents. @fig:dsp-stiff-partials shows the ratio of @eq:dsp-overtone-ratio for three values of $B$. By @eq:dsp-inharmonicity, $B$ grows as $d^4$ and falls as $L^2$. Short, thick strings are the most inharmonic. They are at the top of the piano, and in small pianos.

::: figure fig:dsp-stiff-partials {fig=m2-10-stiff-partials width=1.0}
(a) $f_n/(nf_1)$ against $n$ from @eq:dsp-overtone-ratio. The middle value of $B$ is the A4 string of @ex:dsp-piano-inharmonicity, and the largest is the A5 string of the same piano. (b) The first twelve partials on a frequency axis. The ideal string gives evenly spaced lines; the stiff string pushes each line up by more than the one before.
:::

::: example ex:dsp-piano-inharmonicity (The inharmonicity of a piano string)
Stulov gives the wire data of a grand piano [@stulov2008, Table 1]. The string of A4 has $f_1 = \qty{440}{Hz}$, the length $L = \qty{0.3993}{m}$, the diameter $d = \qty{0.950}{mm}$ and the tension $F_\mathrm{T} = \qty{687}{N}$. Take Young's modulus of piano wire $Y = \qty{2.0e11}{Pa}$, which is the ratio $Y/\rho$ of Young [@young1952] times the density $\rho = \qty{7860}{kg/m^3}$ of the steel. Find $B$, and the sharpness of overtones 2 and 8. Compare with the measurements of Young.

*Estimate.* The wire is about 400 times thinner than it is long, so $(d/L)^2 \approx 6 \times 10^{-6}$. The ratio of $Y d^2$ to the tension is $2 \times 10^{11} \times 10^{-6}/700 \approx 300$, and $\pi^3/64 \approx 0.5$. So $B \approx 0.5 \times 300 \times 6 \times 10^{-6} \approx 10^{-3}$.

*Solution.* By @eq:dsp-inharmonicity,
$$ B = \frac{\pi^3 Y d^4}{64\,F_\mathrm{T}L^2} = 7.2 \times 10^{-4}. $$
By @eq:dsp-overtone-ratio, overtone 2 is sharp by the ratio $1.00108$, which is $1.9$ cents, and overtone 8 by the ratio $1.0224$, which is 38 cents. That is more than a third of a semitone.

<!-- phb:allow N002 B here is the value of Young's measured rule or of the A5 string, not the B of the wire data of C4 -->
[Young]{.idx key="Young, Robert W."} measured the plain steel strings of six pianos [@young1952]. At middle C (C4), he found the second mode about 1.2 cents sharp of the mode of a string without stiffness. In @eq:dsp-overtones this is $865.6\,B\,n^2 = 1.2$ cents with $n = 2$, so $B = 3.47 \times 10^{-4}$ for C4. Above middle C, he found that the inharmonicity doubles every eight semitones. A4 is nine semitones above C4, so his rule gives $B = 3.47 \times 10^{-4} \times 2^{9/8} = 7.6 \times 10^{-4}$.

<!-- phb:allow N002 B here is the value of Young's measured rule or of the A5 string, not the B of the wire data of C4 -->
*Check.* The wire data give $7.2 \times 10^{-4}$, and the measured rule gives $7.6 \times 10^{-4}$: they agree to about 5 percent. The tension also agrees with the data: $F_\mathrm{T} = \mu(2Lf_1)^2$ with $\mu = \rho\pi d^2/4$ gives $\qty{688}{N}$. The A5 string of the same piano ($L = \qty{0.2083}{m}$, $d = \qty{0.900}{mm}$, $F_\mathrm{T} = \qty{672}{N}$) gives $B = 2.2 \times 10^{-3}$, and Young's rule, $3.47 \times 10^{-4} \times 2^{21/8}$ for the 21 semitones above C4, gives $2.1 \times 10^{-3}$. The two agree to about 2 percent.
:::

@fig:dsp-piano-keyboard puts the two sources side by side over the keyboard. The rule of Young is a summary of real pianos, not a law of nature, and below middle C it depends on the size of the piano. For the wound strings of the bass, where copper wire is wrapped round a steel core, @eq:dsp-inharmonicity does not apply directly. The form of @eq:dsp-overtones still fits them, with $B$ found from the measured partials.

::: figure fig:dsp-piano-keyboard {fig=m2-10-piano-keyboard width=1.0}
The inharmonicity of plain steel strings over the keyboard, on a logarithmic scale. The line is the summary of Young for six pianos [@young1952]. The dots come from @eq:dsp-inharmonicity with the wire data of a grand piano [@stulov2008, Table 1].
:::

[Fletcher]{.idx key="Fletcher, Harvey"}, [Blackham]{.idx key="Blackham, E. Donnell"} and [Stratton]{.idx key="Stratton, Richard"} measured the frequencies of up to 49 partials of single notes of an upright piano [@fletcher1962]. @fig:dsp-piano-measured shows their lowest note, A0. Its 16th partial is 103 cents sharp, a full semitone, and its 49th partial is 681 cents sharp. Their fit gives $B = 0.00053$. The curve of @eq:dsp-overtone-ratio follows the points over the whole range, though it lies a little above them at the highest partials.

::: figure fig:dsp-piano-measured {fig=m2-10-piano-measured width=1.0}
The partials of the lowest note of an upright piano, A0 at $\qty{27.5}{Hz}$, measured by Fletcher, Blackham and Stratton [@fletcher1962, Table I]. The curve is @eq:dsp-overtone-ratio with their value of $B$.
:::

## Stretched octaves {#sec:dsp-stretch}

A piano tuner sets an octave by ear. Two notes an octave apart sound clean when no beats are heard between them. The first overtone of the lower note and the fundamental of the upper note are close in frequency, and they beat if they differ. So the tuner sets the upper note to the second partial of the lower note, not to twice its fundamental. For C4, with $B = 3.47 \times 10^{-4}$, the second partial is sharp by $865.6 \times B \times 3 = 0.9$ cent. The tuner sets C5 0.9 cent above twice the frequency of C4. @fig:dsp-piano-stretch shows the partials of the two notes before and after this step.

::: figure fig:dsp-piano-stretch {fig=m2-10-piano-stretch width=1.0}
The partials of C4 and C5 that fall close together, in cents above the exact multiples $2mf_1$ of C4. C4 has $B = 3.47 \times 10^{-4}$ and C5 has $B = 9.8 \times 10^{-4}$, from the rule of Young. (a) C5 tuned to exactly twice C4. (b) C5 raised by 0.9 cent, so that its first partial meets the second partial of C4. The higher pairs still differ by a few cents, and the tuner must choose which pair to make clean.
:::

The tuner then sets C6 from C5 in the same way, and C5 has a larger $B$. So the stretch grows from octave to octave toward the top of the keyboard. In the bass the tuner works downward, and each lower note is set a little flat. A well tuned piano has octaves that are wider than the exact ratio 2. This is not an error of the tuner. It is the correct answer for strings that are not ideal, and a piano tuned to exact octaves has beats in every octave. @exr:dsp-octave-stretch adds up the stretch over three octaves.

::: check chk:dsp-stiff-string
1. On a stiff string, which waves move faster, long waves or short waves? Why?
2. A piano maker doubles the diameter of a plain string and keeps its length and its frequency. By what factor does $B$ change? (The tension changes too.)
3. Why does stiffness change the 10th partial of a string much more than the fundamental?
:::
