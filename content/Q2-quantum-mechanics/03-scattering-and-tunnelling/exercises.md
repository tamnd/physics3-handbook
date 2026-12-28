---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. For an electron, $\hbar^2/2m_\mathrm{e} = \qty{0.0381}{eV.nm^2}$, and $\sqrt{2m_\mathrm{e} \times \qty{1}{eV}}/\hbar = \qty{5.123}{nm^{-1}}$.

## A step

::: exercise exr:tnl-both-ways (Up and down) {level=1 kind=computation}
(a) Electrons of $\qty{4.0}{eV}$ meet a step of $\qty{3.0}{eV}$. Find $R$, $T$ and $|C|^2/|A|^2$. (b) Now electrons come from the other side, with $\qty{1.0}{eV}$ in front of a drop of $\qty{3.0}{eV}$. Find the same three numbers. (c) Two of the three are equal in (a) and (b). Why is the third one not?
:::

::: exercise exr:tnl-stripes (Read a beam) {level=2 kind=data}
@fig:tnl-ex-stripes shows the density of an electron beam in front of a sharp edge at $x = 0$. (a) Read the largest and the smallest density. Find $|A|$ and $|B|$ from them. (b) Which part of the beam comes back? (c) Find the wavelength in front of the edge and the energy of the electrons. (d) Is the edge a step up or a drop? How high is it?
:::

::: figure fig:tnl-ex-stripes {fig=q2-03-ex-stripes width=0.8}
The density in front of an edge at $x = 0$, for @exr:tnl-stripes.
:::

::: exercise exr:tnl-half (A step that splits a beam in halves) {level=2 kind=derivation}
You want a step that sends half of the electrons back. (a) Find the ratio $k_2/k_1$ that you need. (b) Find $E/U_0$. (c) Now let the energy be much larger than the step. Show that $R \approx (U_0/4E)^2$. (d) By how much is this wrong at $E = 10\,U_0$?
:::

::: exercise exr:tnl-neon (Neon at a wall) {level=2 kind=computation}
A neon atom has the mass $\qty{3.35e-26}{kg}$. It comes to a surface at $\qty{1.0}{mm/s}$. (a) Find its wavelength and its kinetic energy in electronvolts. (b) Suppose that the surface were a sharp drop, and that 30 % of the atoms came back. How large would the drop be? (c) The attraction near a surface lowers the energy of an atom by far more than this. Find $R$ for a sharp drop of $\qty{0.10}{eV}$. (d) In the experiment more than 30 % came back, not nearly all. What does this tell you about the shape of the drop?
:::

## A step that is too high

::: exercise exr:tnl-metal-tail (The tail outside a metal) {level=1 kind=computation}
An electron in a metal needs $\qty{4.5}{eV}$ more to leave it. Treat the surface as a step. (a) How deep is its tail in the empty space outside, $1/(2\kappa)$? (b) At which distance from the surface has the density of the tail fallen by a factor of a million? (c) Compare this with the distance between two atoms in the metal, about $\qty{0.25}{nm}$.
:::

::: exercise exr:tnl-well-again (All levels of a well from one phase) {level=2 kind=derivation}
A particle runs to and fro in a well of the width $a$ and the depth $U_0$. At each wall it is reflected with the factor $e^{-2i\theta}$, where $\tan\theta = \kappa/k$. (a) By which phase has the wave changed after one full round? (b) In a stationary state the wave must fit onto itself. Write this as an equation for $ka$ and $\theta$. (c) Show that $\cos\theta = z/z_0$ with $z = ka/2$, and find @eq:sst-iterate again.
:::

::: exercise exr:tnl-delay (Late by less than a femtosecond) {level=3 kind=derivation}
A long packet comes to a step that is too high. It is a sum of waves with energies close to one value $E$. (a) The top of a packet is where the phases of its waves agree. There the phase does not change with $E$. Use this for the reflected wave $e^{-2i\theta - ik_1x - iEt/\hbar}$. Show that the packet moves as if it had left $x = 0$ with the delay $\tau = -2\hbar\,\mathrm{d}\theta/\mathrm{d}E$. (b) Show that $\cos\theta = \sqrt{E/U_0}$, and derive @eq:tnl-delay. (c) Show that $\tau$ is also the time for the way to the depth $1/\kappa$ and back at the speed $v = \hbar k_1/m$. (d) The delay grows without limit when $E$ goes to zero, and also when $E$ goes to $U_0$. Give a reason for each.
:::

## A square barrier

::: exercise exr:tnl-width (A barrier from six points) {level=2 kind=data}
@fig:tnl-ex-width shows the transmission of electrons of one energy through barriers of one height and six widths. (a) How much thicker must the barrier be to make $T$ ten times smaller? (b) Find $\kappa$, and how far the energy lies below the top. (c) Carry the line on to $a = 0$, and read the factor in front of the exponential function. Which values of $E$ and $U_0$ fit? (d) Would a dot at $a = \qty{0.05}{nm}$ lie on the line?
:::

::: figure fig:tnl-ex-width {fig=q2-03-ex-width width=0.8}
Transmission against the width of the barrier, for @exr:tnl-width.
:::

::: exercise exr:tnl-hydrogen (Proton or deuteron) {level=2 kind=computation}
In a hydrogen bond a proton can change its place between two atoms. As a simple model, take a barrier that is $\qty{0.050}{nm}$ thick, with its top $\qty{0.40}{eV}$ above the energy of the proton. (a) Find $e^{-2\kappa a}$ for a proton. (b) The proton knocks at the barrier about $10^{14}$ times a second. How often does it get through each second, if you leave out the factor in front? (c) Replace the proton by a deuteron, with twice the mass. By which factor does $e^{-2\kappa a}$ fall? (d) How could an experiment use this to show that a reaction goes by tunnelling?
:::

::: exercise exr:tnl-top (Level with the top) {level=2 kind=derivation}
The energy is equal to the height of the barrier, $E = U_0$. (a) Take the limit $\kappa \to 0$ in @eq:tnl-barrier, and show that $T = 1/(1 + z_0^2)$ with the $z_0$ of @eq:sst-circle. (b) Find $T$ for the barrier of $\qty{2.0}{eV}$ and $\qty{0.50}{nm}$. (c) At which width does half of the beam pass? (d) What does $\psi$ look like inside the barrier at this energy?
:::

::: exercise exr:tnl-sheet (A barrier as thin as a sheet) {level=3 kind=derivation}
Make a barrier higher and thinner, so that the product $S = U_0a$ stays the same. (a) Show that $T$ goes to
$$ T = \left[1 + \frac{mS^2}{2\hbar^2E}\right]^{-1} . $$
(b) Compute it for electrons of $\qty{1.0}{eV}$ and $S = \qty{1.0}{eV.nm}$. (c) Get the same result without the barrier. In the limit $\psi$ is continuous at the sheet, and its slope jumps by $2mS\psi(0)/\hbar^2$. Show why it jumps, and fit the two sides. (d) What changes for a thin well, with $-S$ in place of $S$?
:::

## When a barrier is clear as glass

::: exercise exr:tnl-windows (Clear energies) {level=1 kind=computation}
(a) Find the three lowest energies at which electrons pass a barrier of $\qty{2.0}{eV}$ and $\qty{1.0}{nm}$ without loss. (b) One of them is also a clear energy of the barrier of $\qty{0.50}{nm}$. Why? (c) You have electrons of $\qty{2.5}{eV}$. How thick must a barrier of $\qty{2.0}{eV}$ be to let all of them pass?
:::

::: exercise exr:tnl-coat (A coat for a step) {level=2 kind=derivation}
A lens gets a coat so that it reflects less light. Do the same for the step of @ex:tnl-step. Between $U = 0$ and $U_0 = \qty{1.0}{eV}$ you put a layer with the potential energy $U_\mathrm{m}$ and the wave number $k_\mathrm{m}$. (a) The two edges must reflect equal parts. Show that $k_\mathrm{m} = \sqrt{k_1k_2}$, if you count only the first reflection at each edge. (b) How thick must the layer be so that the two cancel? (c) Find $U_\mathrm{m}$ and the thickness for electrons of $\qty{1.5}{eV}$. (d) Do electrons of $\qty{1.2}{eV}$ also pass without loss?
:::

::: exercise exr:tnl-argon (Argon on a line) {level=2 kind=computation}
Describe an argon atom by a square well of the width $\qty{0.40}{nm}$ on a line. Electrons of $\qty{0.25}{eV}$ pass it without loss. (a) How deep is the well, if one half wave fits into it? And if two half waves fit? (b) For the first of the two, find $T$ at $\qty{1.0}{eV}$. (c) At which higher energy does each of the two wells have its next clear window? (d) Name two reasons why you should not take these numbers as facts about argon.
:::

::: exercise exr:tnl-peaks (Two peaks) {level=2 kind=data}
@fig:tnl-ex-peaks shows the transmission through two equal barriers of $\qty{0.30}{eV}$, each $\qty{2.0}{nm}$ wide, for electrons of the mass $0.067\,m_\mathrm{e}$. The width of the gap is not known. (a) Read the energies of the two peaks. (b) Compare their ratio with the levels of a box. (c) How wide would a box with hard walls be, if its lowest level were the first peak? (d) The waves reach into the walls. Correct your result with $1/\kappa$ on each side, and find the gap. (e) Why is the second peak so much wider than the first?
:::

::: figure fig:tnl-ex-peaks {fig=q2-03-ex-peaks width=0.8}
Transmission through two barriers against the energy, for @exr:tnl-peaks.
:::
