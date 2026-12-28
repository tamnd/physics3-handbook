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

## Any well with a matrix

::: exercise exr:sst-three-points (Three points) {level=1 kind=computation}
Take the box of $\qty{1.0}{nm}$ with only three points inside it, so $h = \qty{0.25}{nm}$. (a) Find $\varepsilon$ for an electron. (b) Write the matrix. (c) The even states have the values $(u, v, u)$. Find the two even levels. (d) Which level belongs to $(1, 0, -1)$? (e) Compare the three levels with the real ones, 0.376, 1.504 and $\qty{3.384}{eV}$.
:::

::: exercise exr:sst-grid-test (Trust in digits) {level=2 kind=data}
The potential $U = F|x|$ with $F = \qty{10}{eV/nm}$ looks like the letter V, @fig:sst-ex-vee. For an electron the program gives these values of $E_1$: $\qty{1.5882}{eV}$ with $h = \qty{0.02}{nm}$, then $\qty{1.5905}{eV}$ with $\qty{0.01}{nm}$, and $\qty{1.5910}{eV}$ with $\qty{0.005}{nm}$. (a) Do the errors fall with $h$ or with $h^2$? (b) Estimate the value for a step of zero. (c) Where are the turning points of the first state? (d) Combine $F$ and $\hbar^2/2m$ to an energy. (e) Use (d) to find $E_1$ for a slope that is 8 times steeper, without the program.
:::

::: figure fig:sst-ex-vee {fig=q2-02-ex-vee width=0.8}
The potential of @exr:sst-grid-test with its first three states.
:::

::: exercise exr:sst-spring-steps (A spring in the program) {level=2 kind=data}
A student puts $U_j = Kx_j^2$ into the list `u`. For an electron and $K = \qty{5}{eV/nm^2}$ the program gives the levels 0.4364, 1.3092, 2.1819 and $\qty{3.0545}{eV}$. For $K = \qty{20}{eV/nm^2}$ it gives 0.873, 2.619, 4.364 and $\qty{6.110}{eV}$. (a) What do you notice in the first list? (b) How does the distance between two levels depend on $K$? (c) A ball on this spring swings with $\omega = \sqrt{2K/m}$. Compare $\hbar\omega$ with the distance for $K = \qty{5}{eV/nm^2}$. (d) An electron starts in any sum of these states. When is its density the same as at the start?
:::

::: exercise exr:sst-chain (All the levels of a grid) {level=3 kind=derivation}
A box of the width $a$ has $N$ points inside, so $a = (N + 1)h$. (a) Show that $\psi_j = \sin(jkh)$ solves @eq:sst-grid with $U = 0$, and find $E(k)$. (b) Which $k$ fit the box? How many different states are there? (c) Derive @eq:sst-grid-error from your $E(k)$. (d) What is the largest energy that a grid can have? Which wave does it belong to? (e) A particle without a grid has levels up to any energy. What does the program do with a state whose half wave is shorter than $h$?
:::

## Two wells side by side

::: exercise exr:sst-read-split (Read a splitting) {level=1 kind=data}
Two wells of $\qty{0.4}{nm}$ and $\qty{5}{eV}$ stand next to each other. @fig:sst-ex-split shows the splitting $\Delta$ of the lowest pair for four barriers. One well has the level $\qty{1.11}{eV}$. (a) Read $\Delta$ for the barriers of 0.2 and $\qty{0.5}{nm}$. (b) Find $\kappa$ from these two values. (c) Compare it with the $\kappa$ that follows from the level. (d) Predict $\Delta$ for a barrier of $\qty{0.6}{nm}$. (e) How long does an electron need there for the way over?
:::

::: figure fig:sst-ex-split {fig=q2-02-ex-split width=0.8}
The splitting of the lowest pair for two wells of $\qty{0.4}{nm}$ and $\qty{5}{eV}$, on a logarithmic scale.
:::

::: exercise exr:sst-nd3 (Heavier hydrogen) {level=1 kind=computation}
In $\mathrm{ND_3}$ each hydrogen atom of ammonia is replaced by deuterium. The line lies near $\qty{1.6}{GHz}$ and not near $\qty{23.87}{GHz}$. (a) Find the splitting. (b) Find the time for the way over. (c) The potential energy is the same in both molecules, because it comes from the electrons and the charges. Why is the splitting so much smaller?
:::

::: exercise exr:sst-warm (A warm gas on two steps) {level=2 kind=context}
In a gas of the temperature $T$, the numbers of molecules on two levels have the ratio $e^{-\Delta/k_\mathrm{B}T}$. (a) Compare $k_\mathrm{B}T$ at $\qty{300}{K}$ with the splitting of ammonia. (b) Of 1000 molecules in the lower state, how many partners are there in the upper one? (c) A wave of $\qty{23.87}{GHz}$ lifts a molecule from the lower state, or it brings one down from the upper state. Both are equally probable. Which part of the molecules in the pair is of use for the absorption? (d) What would the wave do in a gas in which most of the molecules are in the upper state?
:::

::: exercise exr:sst-three-wells (Three in a row) {level=3 kind=derivation}
Three equal wells stand in a row, @fig:sst-ex-three. In a simple model a state is given by its amplitudes $u$, $v$, $w$ in the three wells. One well has the level $E_1$. Each barrier joins two neighbours. For two wells the model must give the levels $E_1 \mp \Delta/2$. (a) Show that the matrix $\begin{pmatrix} E_1 & -\Delta/2 \\ -\Delta/2 & E_1 \end{pmatrix}$ does this. (b) Write the matrix for three wells. (c) Find its levels and states. Use the mirror. (d) For three wells of $\qty{0.5}{nm}$ and $\qty{10}{eV}$ with barriers of $\qty{0.2}{nm}$ the program gives 0.9374, 0.9605 and $\qty{0.9839}{eV}$. Compare with your model. (e) In a crystal there are $10^8$ wells in a row. What do you expect for the levels?
:::

::: figure fig:sst-ex-three {fig=q2-02-ex-three width=0.8}
The three wells of @exr:sst-three-wells, with the amplitudes $u$, $v$ and $w$ of the bumps.
:::

## Wells made of crystal

::: exercise exr:sst-layer (Order a colour) {level=1 kind=data}
@fig:sst-ex-thickness shows the energy of the first line of a GaAs layer at $\qty{2}{K}$. (a) A maker wants light of $\qty{780}{nm}$. Find the energy of its photons, and read the thickness of the layer. (b) One sheet of atoms more makes the layer $\qty{0.28}{nm}$ thicker. About how much does the wavelength change? (c) Can a GaAs layer give a first line at $\qty{850}{nm}$?
:::

::: figure fig:sst-ex-thickness {fig=q2-02-ex-thickness width=0.8}
The photon energy of the first line against the thickness of the layer, from @eq:sst-photon. Dashed: the energy that a thick crystal needs.
:::

::: exercise exr:sst-one-level (One level for the electron) {level=2 kind=computation}
An electron in a GaAs layer has the mass $0.067\,m_\mathrm{e}$ and the depth $\qty{0.155}{eV}$. For the hole the values are $0.38\,m_\mathrm{e}$ and $\qty{0.095}{eV}$. (a) Below which thickness has the electron only one bound state? (b) How many states has the hole at this thickness? (c) How many lines do you expect from such a layer? (d) Why can no thickness remove the last level?
:::

::: exercise exr:sst-grain (A grain that shines) {level=2 kind=context}
A tiny cube of the crystal cadmium selenide holds an electron and a hole in all three directions. Each direction adds the energy of a box with hard walls. The gap is $E_\mathrm{g} = \qty{1.74}{eV}$, and the masses are $0.13\,m_\mathrm{e}$ and $0.45\,m_\mathrm{e}$. (a) Show that the lowest photon energy is $E_\mathrm{g} + C/L^2$ for a cube of the side $L$, with $C = \qty{11.2}{eV.nm^2}$. (b) Which $L$ gives red light of $\qty{620}{nm}$? Which gives blue light of $\qty{480}{nm}$? (c) The grains of a real batch differ in size by 5 percent. How much does the wavelength of the blue light differ? (d) Real walls have a finite height. Must a real grain be larger or smaller than your result, for the same colour?
:::

## Lab: two pipes that share a sound

::: exercise exr:sst-find-hole (Find the hole) {level=2 kind=data}
A friend joins two closed pipes of $\qty{250}{mm}$ through a washer and does not tell you the size of the hole. The inner diameter of the pipes is $\qty{36.4}{mm}$, the washer is $\qty{1.5}{mm}$ thick, and $v = \qty{343}{m/s}$. You find peaks at 686 and $\qty{853}{Hz}$. (a) Which peak tells you nothing about the hole? What can you check with it? (b) Find $k$ and $kL$ for the other peak. (c) Find $A/l$ from @eq:sst-lab-hole. (d) The friend owns washers with holes of 6, 7, 8 and $\qty{9}{mm}$. Which one is it? Use $l = \qty{1.5}{mm} + 1.7\,r\,(1 - 1.25\,r/R)$.
:::
