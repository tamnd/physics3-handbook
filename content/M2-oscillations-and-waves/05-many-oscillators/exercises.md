---
title: Problems
---

Take $g = \const{g}$. The springs obey Hooke's law, the strings and cords have no mass, and there is no friction unless the problem says so. The ends of a chain are fixed unless the problem says otherwise. Give each answer with the number of significant figures of the data.

## The modes of a chain

::: exercise exr:chn-two-check {level=1 kind=computation}
Two blocks of \qty{0.20}{kg} are joined to each other and to two walls by three springs of \qty{20}{N/m}. (a) Find $f_1$ and $f_2$ with @eq:chn-omega-n for $N = 2$. (b) Find them again with @eq:cpl-mode-1 and @eq:cpl-mode-2, and compare.
:::

::: exercise exr:chn-four {level=2 kind=derivation}
A chain has four blocks. (a) Write its stiffness matrix. (b) Write the shape of mode 2 with @eq:chn-sine-shape to three digits, and show with the matrix that it is an eigenvector. Find its eigenvalue. (c) Find all four $\omega_n/\omega_0$, and compare two of them with the golden ratio $(1 + \sqrt5)/2$.
:::

::: exercise exr:chn-tension {level=1 kind=computation}
The cord of @ex:chn-ten-nuts has its lowest mode at \qty{6.41}{Hz}. (a) To what tension must you stretch it to move the lowest mode to \qty{10.0}{Hz}? (b) Does the ratio $f_{10}/f_1$ change? Explain with @eq:chn-omega-n.
:::

::: exercise exr:chn-shape-read {level=1 kind=data}
@fig:chn-exr-shape is a photograph of seven beads on a cord, at the instant of the largest swing of a mode. (a) Which mode is it? (b) Find $\omega/\omega_0$. (c) The beads have the mass \qty{5.0}{g}, and they are \qty{10}{cm} apart on a cord with the tension \qty{5.0}{N}. Find the frequency of the mode in hertz.
:::

::: figure fig:chn-exr-shape {fig=m2-05-exr-shape width=0.8}
Seven beads on a cord between two posts, at the largest swing of one mode (@exr:chn-shape-read). The grid lines are \qty{1}{cm} apart.
:::

::: exercise exr:chn-spectrum {level=2 kind=data}
A student ties six nuts of \qty{8.0}{g} on a cord, \qty{12}{cm} apart. With a phone the student finds the frequencies of the six modes: 4.6, 8.9, 12.7, 16.2, 18.4 and \qty{20.1}{Hz}, each to $\pm\qty{0.2}{Hz}$ (@fig:chn-exr-spectrum). (a) Show that the data do not follow $f_n = nf_1$. (b) Plot $f_n$ against $\sin(n\pi/14)$, and find $\omega_0$ from the slope of a line through the origin. (c) Find the tension of the cord.
:::

::: figure fig:chn-exr-spectrum {fig=m2-05-exr-spectrum width=0.75}
The six measured frequencies of @exr:chn-spectrum against the mode number, with their error bars.
:::

::: exercise exr:chn-heavy-middle {level=2 kind=derivation}
Three beads sit a distance $a$ apart on a cord with the tension $F_\mathrm{T}$ between two posts. The outer beads have the mass $m$, and the middle bead has the mass $2m$ (@fig:chn-exr-heavy-middle). Let $\kappa = F_\mathrm{T}/a$ and $\omega_0 = \sqrt{\kappa/m}$. (a) Show that a swing of beads 1 and 3 in opposite phase, with bead 2 at rest, is a mode, and find its frequency. (b) Use the mirror symmetry of @sec:chn-symmetry to find the two other modes and their frequencies. (c) Compare the three frequencies with those of three equal beads of mass $m$. Explain why one of them does not change.
:::

::: figure fig:chn-exr-heavy-middle {fig=m2-05-exr-heavy-middle width=0.75}
Three beads on a cord between two posts, a distance $a$ apart (@exr:chn-heavy-middle). The middle bead has twice the mass of the outer beads.
:::

## The dispersion relation

::: exercise exr:chn-metal {level=1 kind=estimation}
Sound moves along a metal rod at about \qty{4}{km/s}, and the atoms are about \qty{0.25}{nm} apart. Treat a line of atoms as a chain, and estimate the highest frequency of sound in the metal. Compare it with the highest frequency you can hear.
:::

::: exercise exr:chn-alias {level=1 kind=computation}
Beads sit \qty{5.0}{cm} apart on a cord with $\omega_0 = \qty{50}{rad/s}$. A drawing shows a sine wave with the wavelength \qty{6.0}{cm} through the beads. (a) Find the wavelength longer than \qty{10}{cm} that gives the same displacements at the beads. (b) Find the angular frequency of this motion.
:::

::: exercise exr:chn-evanescent {level=3 kind=derivation}
The end of a long chain is shaken at $\omega = 2.1\,\omega_0$, a little above the cut-off. (a) Find the ratio $r$ of the swings of two neighbours. (b) How many blocks from the end does the swing fall to \qty{1}{\%} of the swing of the end? (c) Show that $r$ tends to 1 as $\omega$ tends to the cut-off from above, and explain what happens to a drive a little above the cut-off.
:::

::: exercise exr:chn-dispersion-read {level=2 kind=data}
A teaching lab has eleven gliders on an air track, \qty{0.20}{m} apart, joined by twelve equal springs. The two end springs are fixed to the ends of the track, $L = \qty{2.40}{m}$ apart. @fig:chn-exr-dispersion-read shows the measured angular frequencies of the eleven modes against $k_n = n\pi/L$. (a) Find the speed $v$ of long waves from the first two points. (b) Find $\omega_0$ from $v$ and @eq:chn-long-wave. Predict the cut-off and the wave number at which it lies. (c) Find $\omega_6$ from @eq:chn-dispersion, and compare it with the plot.
:::

::: figure fig:chn-exr-dispersion-read {fig=m2-05-exr-dispersion-read width=0.75}
The angular frequencies of the eleven modes of a chain of gliders against the wave number, with their error bars (@exr:chn-dispersion-read).
:::

::: exercise exr:chn-pendulum-row {level=2 kind=context}
A wave machine in a museum is a row of ten pendulums of length \qty{0.50}{m} with bobs of \qty{0.10}{kg}, joined by weak springs of \qty{0.50}{N/m}. The end bobs are joined by the same springs to two fixed posts. (a) Show that each bob obeys @eq:chn-chain with the extra force $-(mg/\ell)\,y_j$, where $\ell$ is the length. (b) Show that the sine shapes are still the modes, with $\omega_n^2 = g/\ell + \omega_n'^2$, where $\omega_n'$ is the frequency of @eq:chn-omega-n. (c) Find the range of frequencies of the waves of the machine in hertz. What happens if you shake one end at \qty{0.5}{Hz}?
:::

## Sums of modes

::: exercise exr:chn-struck {level=2 kind=computation}
A chain of four masses is at rest at equilibrium when block 1 is struck and starts with the velocity $v_0$. (a) Find $\dot q_n(0)$ for each mode. (b) Find the share of the energy in each mode. Which modes share equally, and why?
:::

::: exercise exr:chn-energy-read {level=2 kind=data}
A chain of seven masses starts at rest with one block displaced and the others at zero. @fig:chn-exr-energy shows the share of the energy in each mode. (a) Mode 4 has no energy. Which blocks could have been displaced? (b) Use the other shares to decide between them. Can the shares tell two blocks that are mirror images apart?
:::

::: figure fig:chn-exr-energy {fig=m2-05-exr-energy width=0.75}
The share of the energy in each of the seven modes of a chain, after a start with one block displaced (@exr:chn-energy-read).
:::

::: exercise exr:chn-ring-four {level=2 kind=derivation}
Four equal blocks on a circular track are joined in a ring by four springs. (a) Find the allowed wave numbers and the four frequencies from @eq:chn-dispersion. (b) Draw the shape of each mode as arrows on the ring. (c) Check the highest frequency with Newton's law for one block.
:::

::: exercise exr:chn-building {level=3 kind=context}
A tall building sways like a chain of floors. Model a building of ten floors as ten masses of \qty{1.0e6}{kg} joined by springs of \qty{2.0e9}{N/m}, with the lowest spring fixed to the ground and the top floor free. (a) Write the equation of the top floor, and show that a free end acts as $y_{N+1} = y_N$. (b) Show that the sine shapes fit when $\theta = (2n - 1)\pi/(2N + 1)$, and find $\omega_n$. (c) Find the frequency of the lowest mode, and compare it with the rule of engineers, about $10/N$ hertz for $N$ floors.
:::

## The lab

::: exercise exr:chn-ringdown {level=1 kind=data}
A student films the free swing of mode 2 of four beads on a cord, as in the lab of @sec:chn-beaded-string. The beads have the mass \qty{15}{g} and sit \qty{15}{cm} apart. @fig:chn-exr-ringdown shows the track of bead 1. (a) Find $f_2$ from the two marked maxima, which are 10 swings apart. (b) Find $\omega_0$ with @eq:chn-omega-n for $N = 4$. (c) Find the tension of the cord.
:::

::: figure fig:chn-exr-ringdown {fig=m2-05-exr-ringdown width=1}
The track of bead 1 in the free swing of mode 2 of four beads (@exr:chn-ringdown). The two marked maxima are 10 swings apart.
:::

::: exercise exr:chn-hand-drive {level=3 kind=context}
Suppose your hand cannot drive the cord of @sec:chn-beaded-string faster than \qty{5.0}{Hz}, so mode 5, at \qty{7.5}{Hz}, is out of reach. (a) To what tension must you lower the cord, so that $f_5 = \qty{5.0}{Hz}$? (b) Find the angle $mg/F_\mathrm{T}$ and the sag of the middle bead at this tension with @eq:chn-lab-sag. Does the chain model still hold? (c) Show that $mg/F_\mathrm{T} = g/(a\omega_0^2)$. Use it to design a chain of the same five beads with $f_5 = \qty{5.0}{Hz}$ and the angle of the lab, \qty{0.081}{rad}.
:::
