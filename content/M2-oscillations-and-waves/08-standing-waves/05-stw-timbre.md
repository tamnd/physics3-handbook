---
title: Timbre
---

A guitar and a [piano]{.idx} can play the same note, at the same [loudness]{.idx}, and a listener still knows which is which. The [pitch]{.idx} is the same because both sounds repeat with the same period. What differs is the share of each harmonic in the sound. This section finds those shares for a plucked string and a struck string, and answers the question of @fig:stw-predict.

## The motion of a plucked string {#sec:stw-pluck-motion}

@sec:stw-fourier-series gave the coefficients of the shape of a pluck. Each mode moves at its own frequency $\omega_n = n\omega_1$, so the string moves as
$$ y(x, t) = \sum_{n=1}^{\infty} b_n\sin\frac{n\pi x}{L}\cos(n\omega_1 t) , $$ {#eq:stw-pluck-motion}
with $b_n$ from @eq:stw-pluck-coefficients. Every term repeats after the period $T_1 = 2\pi/\omega_1 = 2L/v$ of the fundamental, so the whole motion repeats after $T_1$. The string sounds one pitch, at $f_1$, even though it moves in many modes at once.

The sum looks complicated, but the motion it describes is simple. @fig:stw-pluck-motion shows it. At the release the corner splits into two corners. They run in opposite directions at the speed $v$, and the string between them is straight. Each corner reflects at a fixed end, comes back upside down, and after a time $T_1$ the triangle is back. This is the solution of d'Alembert, a shape moving to the right plus a shape moving to the left, which Chapter 6 builds from the wave equation. The series and the two running corners describe the same motion, and the program that draws the figure checks that the two agree.

::: figure fig:stw-pluck-motion {fig=m2-08-pluck-motion width=1 interactive=stw-pluck-motion}
A string plucked at one fifth of its length, at eight times an eighth of a period $T_1$ apart, computed from @eq:stw-pluck-motion with 400 modes. Grey: the shape at release. Follow the two corners as they run apart, reflect at the ends and meet again.
:::

::: simulation sim:stw-string (The plucked string, step by step) {sim=string}
The program `sims/M2/string` solves the wave equation of Chapter 6 by the leapfrog scheme, on a string cut into 200 cells. The new height of each node comes from its two neighbours and its own last two heights. When the time step is the length of a cell divided by $v$, the scheme moves a shape by exactly one cell in each step. For a pluck at one fifth of the length it then agrees with the two running corners of @fig:stw-pluck-motion to $2.8 \times 10^{-15}$ of the height over a whole period. The series @eq:stw-pluck-motion with 200 terms is within $3.2 \times 10^{-3}$ of the height, with the largest error at the corners. The program also finds the share of the energy in each mode. For the fundamental it gives $0.8106$ for a pluck at the middle, $0.5404$ at a quarter and $0.4376$ at a fifth, the values of @eq:stw-energy-share. The modes 1 to 12 agree with the formula to $5 \times 10^{-5}$. A pluck at the middle puts no energy in the even modes, and a pluck at a fifth none in the modes 5 and 10. Change the pluck point with the flag `-pluck` and the number of cells with `-n`.
:::

## Where the string is plucked {#sec:stw-pluck-point}

The factor $\sin(n\pi d/L)$ in @eq:stw-pluck-coefficients is zero when $nd/L$ is a whole number, that is, when the mode $n$ has a node at the pluck point. A pluck at a node cannot start that mode. A pluck at the middle starts no even modes, because each of them has a node at the middle. A pluck at a quarter of the length misses the modes $4, 8, 12, \dots$.

::: example ex:stw-quarter-pluck (A pluck at a quarter)
A string is plucked at $d = L/4$ to the height $h = \qty{3.0}{mm}$. Then $d(L - d) = 3L^2/16$, and @eq:stw-pluck-coefficients gives $b_n = (32h/(3\pi^2 n^2))\sin(n\pi/4)$. The factor $32h/(3\pi^2)$ is $\qty{3.24}{mm}$, so
$$ b_1 = \qty{2.29}{mm}, \qquad b_2 = \qty{0.811}{mm}, \qquad b_3 = \qty{0.255}{mm}, \qquad b_4 = 0 . $$
The second harmonic has $b_2/b_1 = 0.354$ of the amplitude of the fundamental. At the middle it would have none. The next part shows that the energy of a mode goes as $n^2 b_n^2$, so the second harmonic carries $4(b_2/b_1)^2 = 0.50$ of the energy of the fundamental.
:::

@fig:stw-pluck-point compares three pluck points. The closer the pluck is to an end, the more slowly the coefficients fall at first, and the more of the sound is in the high harmonics.

::: figure fig:stw-pluck-point {fig=m2-08-pluck-point width=1}
The coefficients $\lvert b_n\rvert / h$ of the first 12 modes for a pluck at (a) $L/2$, (b) $L/4$ and (c) $L/5$. Open circles mark the missing modes, which have a node at the pluck point. Compare the heights of the harmonics 2 to 6 in the three panels.
:::

## The energy in each mode {#sec:stw-mode-energy}

How loud is each harmonic? To answer, we need the energy of each mode. At the time when the mode $n$ passes its line of rest, its energy is all kinetic. With the kinetic energy per length $\tfrac12\mu(\partial y/\partial t)^2$ of @sec:stw-energy, and the integral of $\sin^2(n\pi x/L)$ over the string equal to $L/2$,
$$ E_n = \frac12\mu\omega_n^2 b_n^2\int_0^L \sin^2\frac{n\pi x}{L}\,\mathrm{d}x = \frac14\mu L\omega_n^2 b_n^2 . $$ {#eq:stw-mode-energy}
The energies of the modes add, with no cross terms, by the orthogonality of @eq:stw-orthogonality. Since $\omega_n = n\omega_1$, the energy goes as $n^2 b_n^2$. For a pluck, $b_n$ falls as $1/n^2$, so $E_n$ falls as $1/n^2$.

The total energy is the work done to pull the string aside. A string under the tension $F_\mathrm{T}$ that leans at a small slope $\partial y/\partial x$ stores $\tfrac12 F_\mathrm{T}(\partial y/\partial x)^2$ per length (@sec:stw-energy). The two straight pieces of the pluck have the slopes $h/d$ and $h/(L - d)$, so
$$ E = \frac12 F_\mathrm{T}\left(h^2/d + h^2/(L - d)\right) = \frac{F_\mathrm{T} h^2 L}{2d(L - d)} . $$ {#eq:stw-pluck-energy}
Divide @eq:stw-mode-energy by @eq:stw-pluck-energy, with $\mu\omega_n^2 = F_\mathrm{T}(n\pi/L)^2$ and the $b_n$ of @eq:stw-pluck-coefficients. Write $\theta = \pi d/L$ for the pluck point as an angle. The share of the mode $n$ is
$$ \frac{E_n}{E} = \frac{2\sin^2(n\theta)}{n^2\,\theta(\pi - \theta)} . $$ {#eq:stw-energy-share}
The shares add up to one, because the energies of the modes add with no cross terms. So the sum of $\sin^2(n\theta)/n^2$ over all $n$ must be $\theta(\pi - \theta)/2$, a known sum of Fourier series (math3:N8).

For a pluck at the middle, $\theta = \pi/2$ and the fundamental has the share $8/\pi^2 = 0.811$. For a pluck at a tenth of the length, $\theta = \pi/10$ and the share drops to $0.215$. Most of the energy is then in the harmonics, and the sound is bright and thin. This answers @fig:stw-predict: the two plucks give the same pitch, but the one near the end has more of its sound in the high harmonics.

::: example ex:stw-pluck-energy (The energy of a pluck)
A guitar string with $L = \qty{0.65}{m}$ under the tension $F_\mathrm{T} = \qty{70}{N}$ is plucked at $d = \qty{0.13}{m}$, a fifth of the length, to the height $h = \qty{3.0}{mm}$. By @eq:stw-pluck-energy,
$$ E = \frac{F_\mathrm{T} h^2 L}{2d(L - d)} = \qty{3.03}{mJ} . $$
The pluck point is at $\theta = \pi/5$. By @eq:stw-energy-share the fundamental has the share $0.438$, so its energy is $E_1 = \qty{1.33}{mJ}$. The rest, $\qty{1.70}{mJ}$, is in the harmonics. Only a small part of this energy becomes sound each second: the string moves little air, and the body of the guitar does most of the radiating.
:::

## Timbre {#sec:stw-timbre-def}

::: definition def:stw-timbre (Timbre)
The **timbre** of a musical sound is the quality that tells two sounds of the same pitch and loudness apart. For a steady note it is set mostly by the shares of the harmonics in the sound; the way the sound starts and dies away also plays a part.
:::

The ear hears a periodic sound as one note at the pitch $f_1$, not as a chord, and it hears the shares of the harmonics as the colour of the note. A sound with most of its energy in the fundamental sounds soft and round, like a flute or a pluck at the middle of a string. A sound with strong high harmonics sounds bright, like a pluck with a pick near the bridge.

A piano string is struck, not plucked. Before the [hammer]{.idx key="piano!hammer"} hits, the string is straight and at rest; the hammer gives a short push near one point. For a narrow hammer the speeds of the modes after the push follow the factor $\sin(n\pi d/L)$, with no factor $1/n^2$, so $E_n$ follows $\sin^2(n\pi d/L)$ and does not fall with $n$. A real hammer is covered with felt and stays in contact for about a millisecond. It cannot push the string in modes whose period is much shorter than the contact time, and the highest modes stay weak. @fig:stw-pluck-strike compares the shares of a pluck and of a narrow strike at the same point. [Helmholtz]{.idx key="Helmholtz, Hermann von"} noted that piano makers placed the hammer at one seventh to one ninth of the length, so that the seventh and ninth harmonics, which do not fit the musical scale, are weak [@helmholtz1885; @fletcher1998].

::: figure fig:stw-pluck-strike {fig=m2-08-pluck-strike width=1}
The share $E_n/E$ of the first 16 modes for (a) a pluck and (b) a narrow strike, both at $d = L/7$. A narrow strike gives the high modes as much energy as the low ones, so for it the shares are of the energy in these 16 modes. Open circles mark the missing modes 7 and 14. Compare how fast the shares fall in the two panels.
:::

@sim:stw-series puts numbers on this for a pluck and a strike at $d = L/5$, with a hammer $0.02L$ wide. The pluck has $0.4376$ of its energy in the mode 1 and $0.0626$ above the mode 10. The strike has only $0.0138$ in the mode 1 and $0.802$ above the mode 10, and its shares are nearly flat up to about the mode 50. Neither has any energy in the modes 5, 10, 15 and 20.

The strings of a real piano are stiff steel wires, and their high modes are a little sharp of $nf_1$; @sec:dsp-stiff-string works this out. In this chapter the string stays ideal.

The string sets the harmonics, but it does not play them as they are. A string is thin and moves little air. On a guitar, the string pulls on the bridge, the bridge shakes the top plate, and the plate radiates the sound. The plate has its own modes and passes some harmonics better than others, so the same string sounds different on two guitars. Chapter 9 measures such sounds and splits them into their harmonics.

::: check chk:stw-timbre
1. Which harmonics are missing when a string is plucked at one third of its length?
2. By @eq:stw-energy-share, what share of the energy is in the fundamental for a pluck at a quarter of the length?
3. Two plucks start with the same height $h$, one at the middle and one at a tenth of the length. Which one stores more energy, and by what factor?
:::
