---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter.

## Two ways to one place

::: exercise exr:wfn-faster-electrons (Faster electrons) {level=1 kind=computation}
The electrons of @ex:wfn-bach get four times the energy, $\qty{2400}{eV}$. The slits stay the same. (a) Find the wavelength. (b) Find the angle between two bright stripes, and the angle of the first dark place. (c) The hump of one slit ends at the angle $\lambda/a$. Does the number of stripes under the hump change?
:::

::: exercise exr:wfn-unequal (Two arrows of different length) {level=1 kind=computation}
At one place on a screen the two amplitudes have the lengths $|\Psi_1| = 3$ and $|\Psi_2| = 1$, @fig:wfn-ex-unequal. (a) Which counts do you get with one slit open? (b) What is the largest and the smallest count with both open? (c) Which count belongs to the angles $90^\circ$ and $60^\circ$ between the arrows? (d) Why is no place fully dark?
:::

::: figure fig:wfn-ex-unequal {fig=q2-01-ex-unequal width=0.8}
Two amplitudes of the lengths 3 and 1. (a) The second arrow starts at the tip of the first, and it can point in any direction on the circle. (b) The arrows at a right angle, with their sum.
:::

::: exercise exr:wfn-third (Where a second slit takes electrons away) {level=2 kind=computation}
Slit 1 is open, and you open slit 2 as well. The two slits are equal. (a) For which relative phases does the count at a place go down? (b) Which part of each stripe is this? (c) Between which angles on the screen does the first such region lie, for the experiment of @ex:wfn-bach? Neglect the slow change of $P_1$.
:::

::: exercise exr:wfn-total (The books balance) {level=2 kind=derivation}
(a) Show that the mean of @eq:wfn-cross-term over one whole turn of $\delta$ is $P_1 + P_2$. (b) A friend finds that five stripes with both slits open hold 6200 electrons in an hour. About how many electrons does one slit send to the same part of the screen in an hour? (c) The bright places get four times the count of one slit. What part of a stripe gets more than the sum $P_1 + P_2$?
:::

::: exercise exr:wfn-phase-voltage (A phase from a voltage) {level=3 kind=computation}
Behind slit 2 the electrons fly through a small tube of the length $l = \qty{1.0}{\micro m}$ at the potential $V_0$, @fig:wfn-ex-tube. The energy of the electrons is $E = \qty{600}{eV}$, and $V_0$ is at most some tens of millivolts. (a) Show that the tube adds the phase $\varphi = eV_0l/(\hbar v)$ to the wave of slit 2. (b) Which $V_0$ makes the centre of the screen dark? (c) You want the stripes to stay in place to a twentieth of their distance. How constant must the potential be? (d) What does the answer say about the walls of the slits?
:::

::: figure fig:wfn-ex-tube {fig=q2-01-ex-tube width=0.8}
Two slits with a short metal tube of the length $l$ behind each. The tube behind slit 2 is at the potential $V_0$, and the tube behind slit 1 is at zero. A scheme, not to scale.
:::

## From a probability to a count

::: exercise exr:wfn-read-density (Read a density) {level=1 kind=computation}
@fig:wfn-ex-density shows the probability density of a particle on a line. (a) Check that it is normalized. (b) Find the probability to find the particle between $\qty{1}{nm}$ and $\qty{2}{nm}$, and between $\qty{2.5}{nm}$ and $\qty{4}{nm}$. (c) Find $|\Psi|$ at $x = \qty{2}{nm}$, with its unit. (d) What does the figure not tell you about $\Psi$?
:::

::: figure fig:wfn-ex-density {fig=q2-01-ex-density width=0.8}
A probability density in three steps: $\qty{0.10}{nm^-1}$ from 0 to $\qty{1}{nm}$, $\qty{0.30}{nm^-1}$ from 1 to $\qty{3}{nm}$, and $\qty{0.15}{nm^-1}$ from 3 to $\qty{5}{nm}$.
:::

::: exercise exr:wfn-strip-scatter (One strip of the screen) {level=1 kind=computation}
The strip at the centre of the screen gets the part $p = 0.0547$ of the electrons, @ex:wfn-strip. You record 5240 electrons. (a) How many do you expect in the strip, and what is the standard deviation? (b) You count 252. How many standard deviations is this from the expected number? (c) You go on until you have twice as many electrons. What do you expect now?
:::

::: exercise exr:wfn-how-many (A dark place that is not dark) {level=3 kind=estimation}
In a real apparatus the strip at the first dark place gets a part $q$ of the count that it would get without interference, with $q$ between 0 and 1. (a) Derive the number of electrons that you need to see the dip with five standard deviations. (b) Find it for $q = 0.25$, 0.5 and 0.9, with $p_0 = 0.0265$. (c) How long does each take at one electron a second? (d) You can also use the other three dark places between the five bright stripes. By what factor does this help, if all four are alike?
:::

::: exercise exr:wfn-cryo (A picture with few electrons) {level=2 kind=context}
An electron microscope takes pictures of proteins in ice. Each electron that hits a protein can break it, so a picture may use only about 20 electrons on each square of $\qty{0.1}{nm} \times \qty{0.1}{nm}$. (a) What is the scatter of the count in one square, as a number and in percent? (b) The protein changes the count of a square by about 5 percent. Can you see it in one picture? (c) The computer adds up the pictures of $M$ equal molecules that lie in the same direction. How many does it need until the scatter is 1 percent?
:::

## The particle is somewhere

::: exercise exr:wfn-tent (A tent) {level=2 kind=computation}
A wave function has the shape of a tent, @fig:wfn-ex-tent: $\Psi = N(1 - |x|/b)$ for $|x| < b$ and zero outside. (a) Find $N$ as a formula, and for $b = \qty{2.0}{nm}$. (b) Find the probability to find the particle with $|x| < b/2$. (c) A friend takes the area under $\Psi$ instead of $|\Psi|^2$ and gets 75 percent. Which mistake is this, and why is the true answer larger?
:::

::: figure fig:wfn-ex-tent {fig=q2-01-ex-tent width=1}
(a) The wave function of @exr:wfn-tent, a tent of half-width $b$. (b) Its probability density. The shaded part is the probability of $|x| < b/2$.
:::

::: exercise exr:wfn-behind-slits (Directly behind two slits) {level=2 kind=derivation}
Directly behind two open slits of the width $a = \qty{62}{nm}$ the wave function is $N$ over the opening of slit 1, $Ne^{i\varphi}$ over the opening of slit 2, and zero elsewhere, @fig:wfn-ex-two-boxes. (a) Find $N$ as a formula and in numbers. (b) What is the probability to find the electron at slit 2, and how does it depend on $\varphi$? (c) Why does $\varphi$ have no effect here, and a large effect on the screen?
:::

::: figure fig:wfn-ex-two-boxes {fig=q2-01-ex-two-boxes width=0.8}
The probability density directly behind the two slits. The openings are $a$ wide, and their centres are $d$ apart. The numbers are those of the experiment.
:::

::: exercise exr:wfn-tails (How fast must a tail fall?) {level=2 kind=derivation}
(a) Show that $f = 1/\sqrt{x^2 + b^2}$ can be normalized, and find $N$. Use $\int \mathrm{d}x/(x^2 + b^2) = \frac{1}{b}\arctan(x/b)$. (b) Find the probability of $|x| < b$. (c) For large $|x|$ a wave function falls as $|x|^{-n}$. For which $n$ can it be normalized? (d) It is not enough that $\Psi$ goes to zero far away. Give an example.
:::

::: exercise exr:wfn-beam-current (The electrons in a microscope) {level=1 kind=estimation}
The beam of an electron microscope carries $\qty{1.0}{nA}$. Its electrons have $\qty{100}{keV}$ and move at $\qty{1.64e8}{m/s}$. (a) How many electrons arrive each second? (b) How many are there on each metre of the beam, and how far apart are they on average? (c) The sample is $\qty{100}{nm}$ thick. Do two electrons meet in it often?
:::

## Is it a square?

::: exercise exr:wfn-two-counters (Two results become one) {level=1 kind=data}
Two of the results in @tbl:wfn-kappa come from photon counters: $0.0034 \pm 0.0038$ and $0.0064 \pm 0.0119$ [@sinha2010]. (a) Combine them into one mean. Give each result the weight $1/u^2$, where $u$ is its standard deviation. (b) The standard deviation of this mean is one over the root of the sum of the weights. Find it. (c) Near the square, $\kappa = 0.26\,(s - 2)$ for a power $s$. Which power do the two counters give, with its standard deviation? (d) Why did the second result change so little?
:::

::: exercise exr:wfn-eight-runs (Eight counts) {level=2 kind=computation}
A class repeats the test with three slits. The counts of this table are invented, all for the same time. (a) Compute $\varepsilon$, and subtract the count with all slits closed. (b) Find the standard deviation of $\varepsilon$. Each count $n$ scatters by $\sqrt{n}$, and the variances add. (c) Find $\kappa$ with its standard deviation. Is it in agreement with Born's rule? (d) The class wants the standard deviation of $\kappa$ to be 0.001. How much longer must it measure?

| Open slits | none | $A$ | $B$ | $C$ | $A$, $B$ | $B$, $C$ | $A$, $C$ | $A$, $B$, $C$ |
|---|---|---|---|---|---|---|---|---|
| Counts | 52 | 1040 | 1012 | 1061 | 4028 | 4110 | 4133 | 9330 |

: Invented counts for @exr:wfn-eight-runs. {#tbl:wfn-eight-runs}
:::

::: exercise exr:wfn-dead-time (A counter that is blind for a moment) {level=3 kind=derivation}
After each photon a counter is blind for a short time $\tau$. If photons arrive at the rate $r$, it shows about $r(1 - r\tau)$. (a) Explain this formula. (b) The rate at the centre with one slit open is $r_1$. Show that the counter gives $\kappa = -6r_1\tau$ although Born's rule holds. (c) Find $\kappa$ for $\tau = \qty{50}{ns}$ and $\qty{1.0e5}{s^-1}$ with all three slits open. (d) Which rate may the bright place have at most, if this error must stay below 0.001?
:::

## The mean of many measurements

::: exercise exr:wfn-read-mean (Two numbers from a graph) {level=1 kind=computation}
Take the density of @fig:wfn-ex-density again. (a) Find $\langle x \rangle$. Each step of the graph balances at its middle. (b) Find $\langle x^2 \rangle$ and $\Delta x$. (c) How many particles must you measure until the mean of the results scatters by only $\qty{0.10}{nm}$? (d) A friend measures one particle and finds it at $\qty{4.4}{nm}$. Has something gone wrong?
:::

::: exercise exr:wfn-exponential-mean (A state with long tails) {level=2 kind=computation}
A particle is in the state $\Psi = e^{-|x|/b}/\sqrt{b}$ of @sec:wfn-normalization. (a) Find $\langle x \rangle$ and $\Delta x$. Use $\int_0^{\infty} x^2e^{-2x/b}\,\mathrm{d}x = b^3/4$. (b) Find the probability to find the particle within $\Delta x$ of the mean. (c) For a Gaussian this probability is 0.683. Why is it larger here, although the tails are longer?
:::

## Where the probability goes

::: exercise exr:wfn-marks (Keep the books) {level=1 kind=computation}
@fig:wfn-ex-marks shows the current of a wave packet at four marks at one moment. (a) In which stretches does the probability grow, in which does it fall, and how fast? (b) Find the change for the whole stretch from $A$ to $D$ in two ways. (c) By about how much does the probability between $B$ and $C$ change in the next $\qty{2.0}{fs}$? (d) At $D$ the current is negative. What does this mean?
:::

::: figure fig:wfn-ex-marks {fig=q2-01-ex-marks width=0.8}
Four marks on a line, with the probability current at each, in $\unit{fs^-1}$. An arrow to the right is a positive current.
:::

::: exercise exr:wfn-mirror (Stripes in front of a mirror) {level=2 kind=computation}
Electrons of $\qty{10}{eV}$ meet a thin foil at a right angle. Some come back. In front of the foil the density has stripes, and it swings between 0.36 and 1.96 in units of the density of the incoming beam. (a) Which part of the electrons comes back? (b) What is the current, compared with the current of the incoming beam? (c) How far apart are two bright stripes? (d) What do the density and the current look like if all the electrons come back?
:::

::: exercise exr:wfn-spreading-current (The current of a packet that only spreads) {level=3 kind=derivation}
A Gaussian packet has its centre at $x = 0$ and stays there. Its width $\sigma(t)$ grows. The density is $\rho = e^{-x^2/(2\sigma^2)}/(\sqrt{2\pi}\,\sigma)$. (a) Show that the current is $j = \rho\,x\,\dot{\sigma}/\sigma$, where $\dot{\sigma} = \mathrm{d}\sigma/\mathrm{d}t$. (b) In which directions does it flow? (c) The probability between $-\sigma$ and $\sigma$ is 0.683 at every moment, but the current at $\sigma$ is not zero. How do these two go together? (d) An electron starts with the width $s = \qty{1.0}{nm}$, and $\sigma = s\sqrt{1 + (t/\tau)^2}$ with $\tau = 2ms^2/\hbar$. Find $\tau$. Find the velocity $j/\rho$ at the place $x = \sigma$ at a time much later than $\tau$, and compare it with $\Delta p/m$.
:::

## Momentum from a wave function

::: exercise exr:wfn-squeeze (Squeeze an electron, squeeze a proton) {level=1 kind=estimation}
(a) An electron is in a Gaussian state with $\Delta x = \qty{0.050}{nm}$. Find $\Delta p$ and the mean kinetic energy in one dimension. (b) A proton is held in an atomic nucleus, with $\Delta x = \qty{1.0}{fm}$. Find the same two numbers. (c) What do you get for the energy of an electron in the nucleus, with $\Delta x = \qty{1.0}{fm}$ as well? Why can you not trust the formula here? (d) People once thought that electrons live in the nucleus. What speaks against it?
:::

::: exercise exr:wfn-screen-momentum (Read momenta from the screen) {level=2 kind=computation}
Take the two slits of @ex:wfn-bach, with electrons of the momentum $p = \qty{1.323e-23}{kg m/s}$. (a) Which sideways momentum belongs to the bright stripe next to the centre? Which belongs to the first dark place? (b) Write the sideways momenta of the bright stripes as a formula with $h$ and $d$. Does the energy of the beam appear in it? (c) What is the mean sideways momentum? (d) Directly behind the slits the density is two boxes. Where do you see the relative phase $\varphi$ of the two slits, in $|\Psi|^2$ or in $|\Phi|^2$?
:::

::: exercise exr:wfn-boost (Set a wave in motion) {level=2 kind=derivation}
Let $f(x)$ be a real, normalized wave function with the kinetic energy $K_0$. Multiply it by a phase that grows evenly with the place: $\Psi = f(x)\,e^{ik_0x}$. (a) Show that the density stays the same, and find the current. (b) Find $\langle p \rangle$. (c) Show that $\langle K \rangle = \hbar^2k_0^2/(2m) + K_0$. (d) The packet of @fig:wfn-flow is an electron with $s = \qty{1.0}{nm}$ and $\hbar^2k_0^2/(2m) = \qty{1.0}{eV}$. Which part of its mean energy is $K_0$?
:::

## When an electron moves like a ball

::: exercise exr:wfn-neutron-fall (Neutrons that fall) {level=2 kind=context}
Neutrons fly through a level tube $\qty{180}{m}$ long, with $\qty{1000}{m/s}$ [@dabbs1965]. Take $g = \qty{9.80}{m/s^2}$. (a) How far does the centre of the beam fall on the way? (b) Each neutron starts as a packet with $\Delta x = \qty{1.0}{\micro m}$ up and down. How broad is it at the end of the tube? (c) Does the spreading change the answer to (a)? (d) The experiment counts 10 000 neutrons. How well do they fix the mean height, if the spreading is the only scatter?
:::

::: exercise exr:wfn-quartic (The mean force is not the force at the mean) {level=3 kind=derivation}
A particle has the potential energy $U = Cx^4$. Its packet is symmetric about its centre $X = \langle x \rangle$ and has the width $\Delta x$. (a) Show that the mean force is the force at the centre times $1 + 3(\Delta x)^2/X^2$. (b) How narrow must the packet be, compared with $X$, if a ball at the centre is to feel the same force to 1 percent? (c) Do the same for $U = \frac12m\omega^2x^2$. (d) What is the mean force when the centre passes $X = 0$?
:::

## Lab: close one slit, then the other

::: exercise exr:wfn-lab-data (Another pair of slits) {level=2 kind=data}
A second group puts a piece of paper between the two blades. The readings are simulated. Their wall is $\qty{4.20}{m}$ away, and the label of the laser says $\qty{650}{nm}$. The third bright stripe above the centre and the third one below are $\qty{82}{mm}$ apart. The wide patch ends $\qty{68}{mm}$ above and below the centre. (a) Find the distance of the slits. How thick is the paper, if a blade is $\qty{0.10}{mm}$ thick? (b) Find the width of a slit. (c) How many bright stripes are in the patch? (d) At the centre the sensor shows 10.2 lux with slit 1, 12.6 lux with slit 2, and 0.4 lux with the laser covered. What do you expect with both slits open, at the centre and at the first dark place?
:::
