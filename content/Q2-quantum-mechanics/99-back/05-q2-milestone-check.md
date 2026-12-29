---
title: The milestone check
---

The milestone of this book has two halves. In the first you solve the hydrogen atom, from an empty sheet to its $n^2$ states. In the second you correct the red line of hydrogen until it agrees with the measurement. On this page you check both. Then come four problems that join chapters.

## Hydrogen from an empty sheet

Take a sheet of paper and close the book. Write down the energy of a proton and an electron, and go on until you have the levels and the number of states. The table has the stations on the way. Look at a line only when you are stuck, and then go on without the book.

| Station | What must stand on your sheet | Look at |
| --- | --- | --- |
| 1 | Two particles become one, with the reduced mass $\mu$ | @eq:hyd-split |
| 2 | The angles are done: $\psi = (u/r)\,Y_l^{m_l}$, and an equation for $u(r)$ | @eq:agm-u, @eq:agm-radial |
| 3 | Length and energy in units of the atom, $a$ and $E_\mathrm{R}$ | @eq:hyd-units, @eq:hyd-unitless |
| 4 | The two ends: $u$ starts as $\rho^{l+1}$ and dies as $e^{-\kappa\rho}$ | @eq:hyd-series |
| 5 | The rule from one coefficient to the next | @eq:hyd-recursion |
| 6 | The chain must break off, so $\kappa = 1/n$ with $n = k + l + 1$ | @eq:hyd-n |
| 7 | $E_n = -E_\mathrm{R}/n^2$ | @eq:hyd-levels |
| 8 | $n$ values of $l$, each with $2l + 1$ states: $n^2$, and $2n^2$ with the spin | @eq:hyd-squares |

: The way from two particles to the states of hydrogen. {#tbl:q2-stations}

Say aloud why the chain has to break off. This is the place where the levels come from, and the one that readers most often pass over. If the chain never ends, $u$ grows as $e^{+\kappa\rho}$ far away, and no atom looks like that.

## The red line

Now the numbers. Calculate the wavelength of the light from $n = 3$ to $n = 2$. The value of NIST is $\qty{656.279}{nm}$ in air, with a standard uncertainty of $\qty{0.003}{nm}$ [@kramida2026].

| Step | H-alpha in air (nm) | Calculated minus measured (nm) |
| --- | --- | --- |
| the nucleus stands still | 655.9311 | $-0.348$ |
| the nucleus moves too: reduced mass | 656.2883 | $+0.009$ |
| speed and spin of the electron: centre of the fine structure | 656.2793 | $+0.0003$ |

: The red line of hydrogen in three steps. {#tbl:q2-red-line}

The second line is the result of Bohr's model in Q1. It is too long by three standard uncertainties, and Q1 had to leave it there. The third line closes the gap. The red line has seven parts, close together (@fig:ptb-red-line), and a lamp without a fine instrument shows only their centre. In the centre each part counts with its brightness.

What does the last number say? The gap that is left is a tenth of the uncertainty of the measurement. So this measurement sees no difference between the calculation and nature. It does not prove that the calculation is right to $\qty{0.0003}{nm}$. For a sharper test you must separate the parts of the line. The lab of Chapter 11 does that. There four of six lines agree within three parts in a hundred million (@tbl:ptb-rests). The other two keep a rest of one gigahertz, the shift found by Lamb.

## A wrong turn

Suppose that your last step gives $\qty{656.461}{nm}$, and not $\qty{656.279}{nm}$. The gap is $\qty{0.18}{nm}$. What now?

*Look at the size.* The gap is 280 parts in a million of the wavelength. The corrections for speed and spin are of the size $\alpha^2$, which is 53 parts in a million, times a number below one. No mistake in them can make a gap five times as large as $\alpha^2$.

*Look at the other lines.* Calculate the blue-green, the blue and the violet line in the same way. All of them are too long, and all by nearly the same share, 280 parts in a million. A mistake in one level would change one line more than the others. So something multiplies all the wavelengths by the same factor.

*Find the factor.* It is 1.00028, the refractive index of air. The formula gives the wavelength in vacuum, and the table of NIST for visible lines gives it in air. Divide by the index, and the gap is gone.

Two habits have found the mistake: ask how large each correction can be, and test an idea on more than one line. The number 656.461 is not wrong. It answers another question.

## What the two halves share

The first half needs no measured spectrum. It starts with one equation and the demand that the wave function fades far away. The second half needs no new equation. It asks what the first one left out, how large that is, and in which order to put it in. Most of physics is done in this way: an exact solution of a simple problem, then the corrections, the largest first, and after each one a look at the data.

## Problems that join the chapters

Solve each problem on paper before you read its answer.

1. *A line beside the red line.* An ion $\mathrm{He^+}$ is a nucleus of charge $2e$ with one electron. (a) Show that its light from $n = 6$ to $n = 4$ would have exactly the wavelength of H-alpha, if both nuclei stood still. (b) The helium nucleus has $m_\mathrm{e}/m_\alpha = 1.371 \times 10^{-4}$, the proton $m_\mathrm{e}/m_\mathrm{p} = 5.446 \times 10^{-4}$. Which line is shorter, and by how much? (Chapter 8)
2. *Can a lamp show it?* Atoms of hydrogen at $\qty{300}{K}$ fly toward you and away from you. The Doppler effect makes the red line $\Delta f = f\sqrt{8\ln 2\;k_\mathrm{B}T/(Mc^2)}$ wide at half its height, with $f = \qty{4.567e14}{Hz}$ and $Mc^2 = \qty{938.8}{MeV}$. (a) Calculate the width. (b) Compare it with the fine splitting of the level $n = 2$, $\qty{10.95}{GHz}$, the Lamb shift of $\qty{1.06}{GHz}$ and the natural width of $\qty{0.1}{GHz}$. Which of them can you see in the light of a lamp? (c) Does it help to cool the lamp with liquid nitrogen, at $\qty{77}{K}$? (Chapters 11 and 13)
3. *A look in between.* An atom is in state 1. A pulse at resonance turns it by 180°. (a) What is the probability of state 2 at the end? (b) Now cut the pulse into two halves, and measure between them in which state the atom is. What is the probability of state 2 at the end? (c) Cut the pulse into three equal parts and measure after each of them. (Chapters 5, 9 and 13)
4. *A leaking well.* An electron is in a well $\qty{1.00}{nm}$ wide. On the left the wall is hard. On the right stands a barrier, $\qty{1.00}{eV}$ high and $\qty{1.00}{nm}$ thick, and beyond it the electron is free. (a) Find the lowest level as if the barrier had no end. (b) Find the probability $T$ to pass the barrier at one hit. (c) How many hits are there in a second, and how long does the electron stay in the mean? (d) How wide is the level? (Chapters 2, 3 and 6)

### Answers

1. (a) The levels of $\mathrm{He^+}$ are $-4E_\mathrm{R}/n^2 = -E_\mathrm{R}/(n/2)^2$ (@sec:hyd-relatives). So $n = 6$ and $n = 4$ lie where hydrogen has $n = 3$ and $n = 2$. (b) The wavelength goes with $1/\mu$, so with $1 + m_\mathrm{e}/M$. The heavier nucleus moves less, and its line is shorter, by the share $5.446 \times 10^{-4} - 1.371 \times 10^{-4} = 4.075 \times 10^{-4}$. That is $\qty{0.267}{nm}$ of $\qty{656.5}{nm}$. A lamp with both gases shows two red lines side by side, and the gap between them weighs the nuclei.
2. (a) With $k_\mathrm{B}T = \qty{0.02585}{eV}$ the root is $1.236 \times 10^{-5}$, so $\Delta f = \qty{5.6}{GHz}$. (b) The splitting of the level $n = 2$ is about twice the width, so the line shows two halves. The Lamb shift and the natural width are hidden. (c) The width goes with $\sqrt T$, and falls to $\qty{2.9}{GHz}$. The fine structure gets clearer, but the Lamb shift is still hidden. For this reason Lamb and Retherford did not use light. They used microwaves, whose frequency is so low that the Doppler effect hardly matters (@sec:ptb-fine).
3. (a) $P_2 = \sin^2 90° = 1$ (@eq:tdp-rabi). (b) After half the pulse both states have the probability $\frac12$. The measurement puts the atom into one of them (@sec:brk-measurement). From either one the second half pulse leads to state 2 with the probability $\frac12$. So $P_2 = \frac12$. (c) Each part turns by 60° and changes the state with the probability $\sin^2 30° = \frac14$. From $P$ before a part you get $\frac34P + \frac14(1 - P) = \frac14 + \frac12P$ after it. This gives $\frac14$, $\frac38$ and $\frac7{16}$. Without the looks the amplitudes add up to 1. With them you add probabilities, and never reach more than one half.
4. (a) Inside $u = \sin kx$, outside a wave that dies as $e^{-\kappa x}$. The condition at the edge is $k\cot ka = -\kappa$, the odd case of @eq:sst-branches. With $k^2 = E/0.0381$ and $\kappa^2 = (1 - E)/0.0381$, in nanometres and electronvolts, trial and error gives $E = \qty{0.259}{eV}$, $k = \qty{2.61}{nm^{-1}}$ and $\kappa = \qty{4.41}{nm^{-1}}$. (b) @eq:tnl-barrier gives $T = 4.5 \times 10^{-4}$. (c) The speed is $v = \sqrt{2E/m_\mathrm{e}} = \qty{3.0e5}{m/s}$. The way there and back is $\qty{2.00}{nm}$, so the electron hits the barrier $1.5 \times 10^{14}$ times in a second. The rate is $1.5 \times 10^{14} \times 4.5 \times 10^{-4} = \qty{6.8e10}{s^{-1}}$, and the mean stay is $\qty{15}{ps}$. (d) $\Gamma = \hbar/\tau = \qty{45}{\micro eV}$ (@eq:cmt-line). The picture of hits is only good for the size. A full calculation gives $\qty{18}{ps}$, because the wave reaches $1/\kappa = \qty{0.23}{nm}$ into the barrier, and its way is longer than the well.
