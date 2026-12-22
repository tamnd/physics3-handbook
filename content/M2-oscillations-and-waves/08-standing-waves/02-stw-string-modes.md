---
title: The modes of a string
---

Look closely at a guitar string after a pluck. In the middle it is a blur, but at the [nut]{.idx key="guitar!nut"} and at the bridge it stays still. Neither end can move, so each end must be a node of any standing wave on the string. Only certain wavelengths fit this condition, and so only certain frequencies are possible. In this section we find them, and they turn out to be whole-number multiples of the lowest one.

## The condition at the two ends {#sec:stw-fixed-ends}

Put the ends of a string at $x = 0$ and $x = L$. Look for a motion in which every point of the string swings with the same angular frequency and the same phase, as the normal modes of Chapters 4 and 5 do.

::: derivation der:stw-string-modes (The modes of a string with fixed ends)
Try $y(x, t) = X(x)\cos(\omega t - \varphi)$ in the wave equation of Chapter 6, $\partial^2 y/\partial t^2 = v^2\,\partial^2 y/\partial x^2$. The time derivative gives $-\omega^2 X\cos(\omega t - \varphi)$, and the space derivative gives $(\mathrm{d}^2X/\mathrm{d}x^2)\cos(\omega t - \varphi)$. So the shape must satisfy
$$ \frac{\mathrm{d}^2X}{\mathrm{d}x^2} = -k^2 X, \qquad k = \frac{\omega}{v} . $$
This is the equation of the oscillator of Chapter 1, with $x$ in place of $t$, so $X(x) = A_1\cos kx + A_2\sin kx$. The end at $x = 0$ does not move, so $X(0) = A_1 = 0$. The end at $x = L$ does not move, so $A_2\sin kL = 0$. With $A_2 = 0$ the string does not move at all. So $\sin kL = 0$, and $kL$ is a whole number times $\pi$:
$$ k_n = \frac{n\pi}{L}, \qquad \lambda_n = \frac{2\pi}{k_n} = \frac{2L}{n}, \qquad n = 1, 2, 3, \dots $$ {#eq:stw-string-wavelengths}
The angular frequency is $\omega_n = vk_n$, so the frequency $f_n = \omega_n/(2\pi)$ is
$$ f_n = \frac{nv}{2L} = \frac{n}{2L}\sqrt{\frac{F_\mathrm{T}}{\mu}} . $$ {#eq:stw-string-frequencies}
:::

The mode $n$ of the string moves as
$$ y_n(x, t) = A_n\sin\left(\frac{n\pi x}{L}\right)\cos(\omega_n t - \varphi_n) , $$ {#eq:stw-mode}
where the amplitude $A_n$ and the phase constant $\varphi_n$ are free, as for the oscillator of Chapter 1. The shape of the mode is half a sine wave for $n = 1$, a whole sine wave for $n = 2$, and $n$ half waves in general. The mode $n$ has $n - 1$ nodes between the ends and $n$ antinodes. @fig:stw-string-modes shows the first four modes. The condition "a whole number of half wavelengths fits between the ends" is all the physics of the result: a node at each end, and nodes half a wavelength apart.

::: figure fig:stw-string-modes {fig=m2-08-string-modes width=1}
The first four modes of a string fixed at $x = 0$ and $x = L$, each drawn at its two extreme positions (ink and grey), with the nodes as open circles and the antinodes as filled circles. Count the half waves in each mode, and compare with the frequency written beside it.
:::

## Harmonics {#sec:stw-harmonics}

The lowest mode has the frequency $f_1 = v/(2L)$, the **fundamental frequency** of the string. The mode $n$ has the frequency $f_n = nf_1$, a whole number times the fundamental. These frequencies $nf_1$ are the **harmonics** of the string. The first harmonic is the fundamental itself, the second harmonic has $2f_1$, and so on. Musicians also call the modes above the first the overtones, so the second harmonic is the first overtone. On a graph of $f_n$ against $n$ the points lie on a straight line through the origin, as in @fig:stw-harmonic-ladder. This straight line holds because the wave speed $v$ is the same for every wavelength; a string with this property has no dispersion. A real wire also resists bending, and Chapter 10 shows that its high modes then lie a little above the line.

::: example ex:stw-guitar (The top string of a guitar)
A guitar string has the length $L = \qty{0.65}{m}$ between the nut and the bridge, the tension $F_\mathrm{T} = \qty{70}{N}$ and the mass per length $\mu = \qty{0.40}{g/m}$. Estimate first: $70/(4\times10^{-4}) \approx 2\times10^5$, so $v$ is a little over $\qty{400}{m/s}$, and $f_1 \approx \qty{400}{m/s}/\qty{1.3}{m} \approx \qty{300}{Hz}$. In detail, with $\mu = \qty{4.0e-4}{kg/m}$,
$$ v = \sqrt{\frac{F_\mathrm{T}}{\mu}} = \qty{418}{m/s}, \qquad f_1 = \frac{v}{2L} = \qty{322}{Hz} . $$
The units check: $\sqrt{\mathrm{N}/(\mathrm{kg/m})} = \sqrt{\mathrm{m^2/s^2}} = \mathrm{m/s}$, and $(\mathrm{m/s})/\mathrm{m} = \mathrm{Hz}$. The note is close to the E at $\qty{330}{Hz}$ of the top string; a little more tension tunes it. The next harmonics are at $f_2 = 2f_1 = \qty{644}{Hz}$ and $f_3 = 3f_1 = \qty{965}{Hz}$.
:::

@eq:stw-string-frequencies holds three rules for the fundamental, which Mersenne found by experiment in 1636. Halve the length and the pitch goes up an octave, a factor 2. Make the tension four times larger and the pitch goes up an octave. Make the string four times heavier per length and the pitch goes down an octave. This is why the low strings of a guitar are thick and wound with wire. A heavier string gives a low note at a tension close to that of the high strings, so the neck is pulled evenly. @fig:stw-tension-family shows the fundamental against the tension for three strings.

::: figure fig:stw-tension-family {fig=m2-08-tension-family width=0.9}
The fundamental frequency $f_1$ against the tension $F_\mathrm{T}$ for three strings of length \qty{0.65}{m}, with the mass per length $\mu$, $4\mu$ and $16\mu$, $\mu = \qty{0.40}{g/m}$. Read along a dashed line at one tension: each step to a string four times heavier halves the frequency.
:::

::: figure fig:stw-harmonic-ladder {fig=m2-08-harmonic-ladder width=0.8}
The frequency of the mode $n$ divided by the fundamental, for a string (line) and for a chain of nine beads with the same length and mass (points). Look at where the points leave the line.
:::

## The chain becomes a string {#sec:stw-chain-limit}

Chapter 5 found the modes of a chain of $N$ beads, each of mass $m$, held a distance $a$ apart on a string with fixed ends. For a transverse motion each piece of string between two beads acts as a spring: the tension $F_\mathrm{T}$ times the slope $\Delta y/a$ gives a spring constant $\kappa = F_\mathrm{T}/a$. In the mode $n$ the bead $j$ moves in proportion to $\sin(nj\pi/(N + 1))$, with the angular frequency
$$ \omega_n = 2\sqrt{\frac{\kappa}{m}}\,\sin\frac{n\pi}{2(N + 1)} . $$
Now spread the same mass along the string. The chain has the length $L = (N + 1)a$ and the mass per length $\mu = m/a$. The bead $j$ sits at $x = ja$, so its displacement is $\sin(nj\pi/(N + 1)) = \sin(n\pi x/L)$. That is the mode $n$ of the string, @eq:stw-mode, read at the beads. For the frequency, $\sqrt{\kappa/m} = \sqrt{F_\mathrm{T}/(\mu a^2)} = v/a$, so
$$ \omega_n = \frac{2v}{a}\sin\frac{n\pi a}{2L} \approx \frac{2v}{a}\cdot\frac{n\pi a}{2L} = \frac{n\pi v}{L} \quad \text{when } n \ll N , $$ {#eq:stw-chain-limit}
which is $2\pi f_n$ of @eq:stw-string-frequencies. When the wavelength $2L/n$ is long compared with the spacing $a$, it makes no difference that the chain is made of beads. For the high modes of the chain the sine bends below the straight line, as @fig:stw-harmonic-ladder shows for nine beads: at $n = 9$ the chain is 30 percent below the string. A string is a chain whose beads are so close that every mode we can hear is a long-wave mode. @fig:stw-chain-string sets the modes of the two side by side.

::: figure fig:stw-chain-string {fig=m2-08-chain-string width=1}
The first three modes of a chain of five beads (dots, joined by straight pieces of string) and of a string with the same length (curves). The beads sit on the curves. Compare the shapes, then the frequencies written beside each mode.
:::

## Frets and natural harmonics {#sec:stw-frets}

A guitarist changes the note by pressing the string against a [fret]{.idx key="fret"}, which makes the moving part of the string shorter. The tension and the mass per length stay the same, so $f_1$ is proportional to $1/L$. Western music divides the [octave]{.idx key="octave"}, the factor 2, into twelve equal steps called semitones, so each step multiplies the frequency by $2^{1/12} = 1.0595$. To raise the note by $m$ semitones the moving length must be $L_m = L\,2^{-m/12}$.

::: example ex:stw-frets (Where the frets go)
A guitar has the length $L = \qty{0.650}{m}$ from the nut to the bridge. Estimate first: each [semitone]{.idx key="semitone"} shortens the string by about 6 percent, so the first fret is about \qty{40}{mm} from the nut. In detail, the moving lengths for one, seven and twelve semitones are
$$ L_1 = L\,2^{-1/12} = \qty{0.6135}{m}, \qquad L_7 = L\,2^{-7/12} = \qty{0.4338}{m}, \qquad L_{12} = L\,2^{-12/12} = \qty{0.3250}{m} . $$
So the first fret is \qty{36.5}{mm} from the nut, the seventh fret \qty{216.2}{mm}, and the twelfth fret \qty{325.0}{mm}, half way to the bridge. The spaces between the frets shrink by the same factor $2^{-1/12}$ at each step, which @fig:stw-frets shows to scale.
:::

::: figure fig:stw-frets {fig=m2-08-frets width=1}
The neck of a guitar with the length \qty{0.650}{m} from the nut to the bridge, with the first twelve frets to scale. The arrows show the moving length for the open string, the seventh fret and the twelfth fret. Look at how the spaces between the frets change along the neck.
:::

The seventh fret gives the ratio $2^{7/12} = 1.498$, close to $3/2$. The note there, a [fifth]{.idx key="fifth (music)"} above the open string, has its second harmonic at $2 \times 1.498 f_1 \approx 3f_1$, on the third harmonic of the open string. Two notes whose harmonics fall on each other sound smooth together, and this is the reason why the fifth is the most common step in music after the octave.

A guitarist can also play a note without pressing the string to a fret. Touch the string lightly at its middle and pluck it. The finger stops any motion at the middle, so only the modes with a node at $x = L/2$ go on: $n = 2, 4, 6, \dots$. The note is an octave above the open string and sounds pure. A light touch at $L/3$ leaves the modes $3, 6, 9, \dots$, a note at $3f_1$. These notes are the [natural harmonics]{.idx key="harmonic!natural"} of the string, and @fig:stw-natural shows how the finger picks them.

::: figure fig:stw-natural {fig=m2-08-natural width=1}
A light touch at $L/3$ (the finger mark). The mode 1 must move at the finger, so the touch stops it (dashed). The modes 3 and 6 have a node at the finger and keep swinging. Find the next mode that survives.
:::

::: check chk:stw-string-modes
1. A string \qty{0.80}{m} long has its fundamental at \qty{110}{Hz}. Find the speed of waves on it, and the positions of the nodes of the mode 3.
2. A guitarist raises the tension of a string by 21 percent. By what factor does the fundamental change?
3. By what percent is the mode 10 of a chain of 99 beads below the string formula? Compare with the mode 9 of a chain of nine beads. Use @eq:stw-chain-limit.
:::
