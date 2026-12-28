---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. Use $h^2/8m_\mathrm{e} = \qty{0.376}{eV.nm^2}$ for an electron in a box.

## States with one energy

::: exercise exr:sst-scale (One electronvolt) {level=1 kind=computation}
(a) How wide is a box in which the lowest state of an electron has the energy $\qty{1.0}{eV}$? (b) A proton is 1836 times as heavy. How wide is its box for the same lowest energy? (c) Compare both widths with the distance between two atoms in a crystal, about $\qty{0.25}{nm}$. Which of the two particles shows separate energy levels of this size inside solid matter?
:::

::: exercise exr:sst-floor (Raise the floor) {level=2 kind=derivation}
Somebody adds the same constant $W$ to the potential energy everywhere. (a) Show that each $\psi_n$ is still a solution of @eq:sst-tise, and find its new energy. (b) What happens to the period of each clock? (c) An electron is in a superposition of two states. Show that its density at every time is the same as before. (d) A friend wants to measure the rate of the clock of one stationary state. What do you answer?
:::

::: exercise exr:sst-push (The push on a wall) {level=2 kind=computation}
An electron is in the lowest state of a box of $a = \qty{1.0}{nm}$. You move the right wall outward slowly, over many turns of the clock. The electron then stays in the lowest state all the time. (a) The energy falls as the box grows. Show that the electron pushes on the wall with the force $F = 2E_1/a$, and find it. (b) A ball with the kinetic energy $K$ flies to and fro between the walls. Show that its mean push on one wall is also $2K/a$. (c) How much energy has the electron lost when the box is $\qty{2.0}{nm}$ wide? (d) In @ex:sst-doubled the box also grows from $a$ to $2a$, and the electron loses nothing. Explain the difference.
:::

## Any state from the states of a box

::: exercise exr:sst-mix (Two amplitudes) {level=1 kind=computation}
An electron in the box of $\qty{1.0}{nm}$ has the wave function $\Psi(x,0) = 0.6\,\psi_1 + 0.8i\,\psi_2$. (a) Is it normalized? (b) With which probabilities does a measurement of the energy give $E_1$, $E_2$ and $E_3$? (c) Find the mean energy. (d) Somebody multiplies the whole wave function by $i$. Which of your answers change?
:::

::: exercise exr:sst-half-box (An electron in the left half) {level=2 kind=computation}
At $t = 0$ an electron is spread evenly over the left half of a box, and the right half is empty, @fig:sst-ex-half-box. (a) Find the height of $\Psi$. (b) Show that $c_n = \frac{2}{n\pi}\left(1 - \cos\frac{n\pi}{2}\right)$. (c) Find $|c_n|^2$ for $n = 1$ to 4. (d) Find $n^2|c_n|^2$ for the odd $n$. What does this say about the mean energy? (e) Which feature of the start is to blame?
:::

::: figure fig:sst-ex-half-box {fig=q2-02-ex-half-box width=0.8}
The start of @exr:sst-half-box (dashed), and the sum of its first eight terms.
:::

::: exercise exr:sst-orthogonal (Different energies, no overlap) {level=2 kind=derivation}
Two bound states $\psi_m$ and $\psi_n$ of the same well, both real, have the energies $E_m$ and $E_n$. (a) Show from @eq:sst-tise that $\frac{\mathrm{d}}{\mathrm{d}x}\left(\psi_m\psi_n' - \psi_m'\psi_n\right) = \frac{2m}{\hbar^2}(E_m - E_n)\,\psi_m\psi_n$. (b) Integrate both sides over the whole line. What is the left side? (c) What follows for the overlap of the two states when $E_m \ne E_n$? (d) Where did you use the shape of the well?
:::

## Motion from states at rest

::: exercise exr:sst-narrow (Half the width) {level=1 kind=computation}
The box of @ex:sst-slosh is made half as wide, $\qty{0.50}{nm}$, and the electron is again in an equal sum of the two lowest states. (a) Find the new period without computing the energies again. (b) How far does the mean position swing now? (c) How does the largest speed change? (d) Find the wavelength of the light that belongs to this swing. Is it visible?
:::

::: exercise exr:sst-phase-start (The same energies, another start) {level=2 kind=derivation}
An electron in the box of $\qty{1.0}{nm}$ has $\Psi(x,0) = (\psi_1 + i\psi_2)/\sqrt{2}$. (a) Show that its density is $\tfrac12\psi_1^2 + \tfrac12\psi_2^2 + \psi_1\psi_2\sin(2\pi t/T)$. (b) Where is the mean position at $t = 0$, and which way does it move first? (c) Find the mean momentum at $t = 0$, with its sign. (d) Compare the results of energy measurements with those for the state of @ex:sst-slosh. What do the phases of the amplitudes tell you that the probabilities $|c_n|^2$ do not?
:::

::: exercise exr:sst-odd-pair (A state that breathes) {level=2 kind=computation}
An electron in the box of $\qty{1.0}{nm}$ is in the state $\Psi(x,0) = (\psi_1 + \psi_3)/\sqrt{2}$, @fig:sst-ex-odd-pair. (a) Find the period of its density. (b) Show that the density in the middle of the box is $\frac{2}{a}\left(1 - \cos\frac{2\pi t}{T}\right)$. (c) Why does the mean position not move? (d) Does a charge that moves in this way act as an antenna like the one of @ex:sst-slosh?
:::

::: figure fig:sst-ex-odd-pair {fig=q2-02-ex-odd-pair width=1}
The density of the state of @exr:sst-odd-pair at the start, after a quarter of a period and after half a period.
:::

::: exercise exr:sst-mirror (The image in the mirror) {level=3 kind=derivation}
A packet starts in a box with the wave function $\Psi(x,0)$. (a) Show that after half the revival time the wave function is $-\Psi(a - x, 0)$. (b) Show that after a quarter of the revival time it is
$$ \Psi\left(x, \tfrac14 T_\mathrm{rev}\right) = \frac{1 - i}{2}\,\Psi(x,0) - \frac{1 + i}{2}\,\Psi(a - x,0) . $$
(c) The packet at the start is narrow and lies in the left half. Where do you find the electron at the quarter time, and with which probabilities? (d) Is there one electron at the quarter time, or are there two?
:::

## The finite well by hand

::: exercise exr:sst-read-circle (Read a circle) {level=1 kind=data}
@fig:sst-ex-circle shows the circle of a well for an electron. The well is $\qty{0.60}{nm}$ wide. (a) Read $z_0$, and find the depth of the well. (b) How many bound states are there? Check @eq:sst-count. (c) Read $z$ of the lowest and of the highest state, and find both energies. (d) By how much must you raise the depth to get a fifth state?
:::

::: figure fig:sst-ex-circle {fig=q2-02-ex-circle width=0.8}
The circle of the well of @exr:sst-read-circle with the branches of the even states (solid) and of the odd states (dashed).
:::

::: exercise exr:sst-single (Room for one) {level=1 kind=computation}
(a) Show that a well of the depth $U_0$ has exactly one bound state if it is narrower than $a = \pi\hbar/\sqrt{2mU_0}$. (b) Find this width for an electron and $U_0 = \qty{10}{eV}$, and for $U_0 = \qty{1.0}{eV}$. (c) Show that a box of this width with infinite walls has $E_1 = U_0$.
:::

::: exercise exr:sst-tail (The part outside) {level=2 kind=derivation}
Take an even state of a finite well, $\cos kx$ inside and $\cos(ka/2)\,e^{-\kappa(x - a/2)}$ outside on the right. (a) Show that the area under $\psi^2$ outside, on both sides together, is $\cos^2 z/\kappa$. (b) Show that the area inside is $\frac{a}{2} + \frac{\sin z\cos z}{k}$. (c) Use $\kappa = k\tan z$ to show that the two areas add up to $\frac{a}{2} + \frac{1}{\kappa}$. (d) Derive @eq:sst-outside. Use $\cos^2 z = E/U_0$.
:::

::: exercise exr:sst-deuteron (The nucleus that is barely there) {level=3 kind=computation}
The deuteron is a proton and a neutron bound together with only $B = \qty{2.22}{MeV}$. A simple model has one coordinate, the distance $r$ of the two. The function $u(r)$ obeys @eq:sst-tise with half the mass of a nucleon, $m = \qty{8.37e-28}{kg}$, and $u = 0$ at $r = 0$, @fig:sst-ex-half-well. The force between the two acts only for $r < R = \qty{2.1}{fm}$. There the potential energy lies $U_0$ below its value outside. (a) Which states of a full well of the width $2R$ fit the condition at $r = 0$? (b) How deep must the half well be to hold any state at all? (c) Find the $U_0$ that gives the measured $B$. (d) How long is the tail, and what does it say about the size of the deuteron?
:::

::: figure fig:sst-ex-half-well {fig=q2-02-ex-half-well width=0.8}
The model of @exr:sst-deuteron: a hard wall at $r = 0$, a well of the depth $U_0$ up to $r = R$, and the function $u(r)$ of the bound state.
:::

## Reading a wave function from a potential

::: exercise exr:sst-sketches (Three wrong pictures) {level=1 kind=data}
A box has a floor with a step: the right half lies higher than the left half. Four students draw the third state from the bottom, @fig:sst-ex-sketches. The energy lies above the step. Only one drawing can be right. Find it, and say what is wrong with each of the others.
:::

::: figure fig:sst-ex-sketches {fig=q2-02-ex-sketches width=1}
Four drawings of the third state in a box with a step in its floor. The grey block is the raised part of the floor.
:::

::: exercise exr:sst-neutron (A neutron above a mirror) {level=2 kind=context}
Slow neutrons bounce on a polished glass plate as a ball bounces on a floor. Above the plate the potential energy is $mgy$, with $mg = \qty{0.1025}{peV/\micro m}$, @fig:sst-ex-neutron. The lowest state has the energy $\qty{1.41}{peV}$. (a) From which height does a ball with this energy fall? (b) Sketch the lowest two states with the rules of @sec:sst-shape. (c) Find the speed of a neutron with this energy at the plate, and its wavelength there. The mass is $\qty{1.675e-27}{kg}$. (d) In 2002 a group in Grenoble let neutrons fly between the plate and a rough ceiling that swallows them [@nesvizhevsky2002]. With a gap below about $\qty{15}{\micro m}$ no neutrons came through. Why?
:::

::: figure fig:sst-ex-neutron {fig=q2-02-ex-neutron width=0.8}
The potential energy of a neutron above a hard plate, and the energy of the lowest state.
:::
