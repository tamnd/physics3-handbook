---
title: Solutions
---

## Check yourself

::: answer chk:sst-one-energy
1. One turn takes $h/E = \qty{4.14}{fs}/2.0 = \qty{2.1}{fs}$. The places of the electrons tell you nothing about it. Their density is the same at all times, because the phase is common to all places.
2. $E_1$ grows by the factor 4, because it goes as $1/a^2$. The period $h/E_1$ becomes a quarter.
3. The first part is right: the density stands still. But the kinetic energy is not zero. In a box it is the whole energy $E$. The mean momentum is zero because both directions are equally probable, and this is not the same as rest.
:::

::: answer chk:sst-many-states
1. The squares must add up to 1, so $|c_2|^2 = 1 - 0.64 = 0.36$ and $|c_2| = 0.6$. Its phase stays open: 0.6, $-0.6$ and $0.6i$ are all possible.
2. The start is $\psi_3$ itself. So $c_3 = 1$, and all the others are zero.
3. The new energies are $n^2E_1/9$, so $E_1$ belongs to $n = 3$. Three half waves of the old length fit into the new box.
:::

::: answer chk:sst-motion
1. The possible results are $E_1 = \qty{0.376}{eV}$, with the probability 0.36, and $E_3 = \qty{3.384}{eV}$, with 0.64. The mean is $0.36 \times 0.376 + 0.64 \times 3.384 = \qty{2.30}{eV}$.
2. The difference of the energies is $8E_1 = \qty{3.008}{eV}$. The period is $h/(8E_1) = \qty{1.37}{fs}$.
3. The third term of @eq:sst-beat changes its sign. The electron then starts on the right side instead of the left. The motion is the same, half a period later.
:::

::: answer chk:sst-finite-well
1. $2z_0/\pi = 3.82$, so $N = 1 + 3 = 4$. The states alternate and begin with an even one, so the fourth is odd.
2. $z_0$ goes as $a\sqrt{U_0}$. Twice the width and a quarter of the depth leave it unchanged, so the number stays the same. The energies are all four times smaller.
3. With $n = 3$ the right side is $4.712 - \arcsin(z/4.050)$. From 3.5 you get 3.669, then 3.579, then 3.629. The values jump above and below the result 3.611 and close in on it. A state near the top of the well needs more steps than a deep one.
:::

::: answer chk:sst-shape
1. The state number $n$ has $n - 1$ nodes, so this is number 5. The lowest state is even, and the parity alternates, so number 5 is even too.
2. Where $U > E$ the curve bends away from the axis. Below the axis this means that it bends down.
3. Its bump is on the side with the lower floor. There $E - U$ is larger, and the curve bends more strongly. Over the higher floor the lowest state has little or no kinetic energy, and it falls off as a tail.
:::

## States with one energy

::: answer exr:sst-scale
(a) $a = \sqrt{\qty{0.376}{eV.nm^2}/\qty{1.0}{eV}} = \qty{0.61}{nm}$. (b) At the same energy the width goes as $1/\sqrt{m}$, so it is $\sqrt{1836} = 42.8$ times smaller: $\qty{0.0143}{nm}$. (c) The box of the electron is about two or three atoms wide, so electrons in solid matter have levels some electronvolts apart. The box of the proton is much narrower than the space between two atoms. In a space of atomic size the levels of a proton lie 1836 times closer together than those of an electron.
:::

::: solution exr:sst-scale
In (c) you can put numbers to the last sentence. In a box of $\qty{0.25}{nm}$ an electron has $E_1 = 0.376/0.25^2 = \qty{6.0}{eV}$, and a proton has $6.0/1836 = \qty{3.3}{meV}$. The heat motion at room temperature has an energy of about $\qty{25}{meV}$. It can lift the proton to the next levels, at 13 and $\qty{30}{meV}$, but it cannot lift the electron.
:::

::: answer exr:sst-floor
(a) $-\frac{\hbar^2}{2m}\psi_n'' + (U + W)\psi_n = E_n\psi_n + W\psi_n$. So $\psi_n$ solves the equation with the energy $E_n + W$. (b) It changes from $h/E_n$ to $h/(E_n + W)$. (c) Every term of the sum gets the same extra factor $e^{-iWt/\hbar}$. It stands in front of the whole $\Psi$, and its absolute value is 1. So $|\Psi|^2$ is unchanged. (d) It cannot be done. The rate depends on the zero of the energy, and this is a free choice. Only differences between two rates can be measured.
:::

::: solution exr:sst-floor
You can see (c) in @eq:sst-beat as well. Only $E_2 - E_1$ appears there, and $(E_2 + W) - (E_1 + W)$ is the same difference. A negative $W$ can even make $E_1 + W$ zero. Then the clock of this state stands still altogether, and nothing else in the world has changed.
:::

::: answer exr:sst-push
(a) When the wall moves out by $\mathrm{d}a$, the electron does the work $F\,\mathrm{d}a$, and its energy falls by this work. So $F = -\mathrm{d}E_1/\mathrm{d}a$. With $E_1 \propto 1/a^2$ this is $2E_1/a = \qty{1.2e-10}{N}$. (b) Each hit changes the momentum by $2mv$, and there is one hit in the time $2a/v$. The mean force is $mv^2/a = 2K/a$. (c) $E_1$ falls to a quarter, so the loss is $\tfrac34 \times \qty{0.376}{eV} = \qty{0.28}{eV}$. (d) There the wall is gone before the wave function can change. It has zero density at the wall, so nothing pushes on the wall during the jump, and no work is done.
:::

::: solution exr:sst-push
Check (c) with the force: $\int_a^{2a} (2E_1a^2/a'^3)\,\mathrm{d}a' = E_1a^2\left(\frac{1}{a^2} - \frac{1}{4a^2}\right) = \tfrac34E_1$, where $a'$ is the width during the motion. "Slowly" means that the wall needs much longer than one turn of the clock, $\qty{11}{fs}$. Every motion that a machine can make is slow in this sense.
:::

## Any state from the states of a box

::: answer exr:sst-mix
(a) Yes: $0.36 + 0.64 = 1$. The factor $i$ has the absolute value 1. (b) 0.36, 0.64 and 0. (c) $0.36 \times 0.376 + 0.64 \times 1.504 = \qty{1.10}{eV}$. (d) None. A phase common to the whole state changes no probability.
:::

::: solution exr:sst-mix
The mean energy of (c) is not a possible result. If you measure 1000 electrons, about 360 give $\qty{0.376}{eV}$ and about 640 give $\qty{1.504}{eV}$. A factor $i$ in front of one term only, as in $0.8i\,\psi_2$, is another matter. It is a relative phase, and it decides where the electron is at $t = 0$, as @exr:sst-phase-start shows.
:::

::: answer exr:sst-half-box
(a) The square of the height times $a/2$ must be 1, so the height is $\sqrt{2/a}$. (b) $c_n = \frac{2}{a}\int_0^{a/2}\sin\frac{n\pi x}{a}\,\mathrm{d}x$, and the integral gives the formula. (c) 0.405, 0.405, 0.045 and 0. (d) For every odd $n$ it is $4/\pi^2 = 0.405$. So each odd term adds the same amount $0.405\,E_1$ to the mean energy, and the sum has no limit. (e) The two jumps, at $x = 0$ and at $x = a/2$. An infinitely steep edge needs waves of any shortness.
:::

::: solution exr:sst-half-box
The cosine in the formula takes the values 0, $-1$, 0, 1 and then repeats. So $c_n$ is $2/(n\pi)$ for odd $n$, $4/(n\pi)$ for $n = 2, 6, 10, \dots$, and 0 for $n = 4, 8, 12, \dots$ The first eight squares add up to 0.925. The rest is spread over infinitely many states of high energy. In a real start the edges have some width $s$. Then the amplitudes fall fast as soon as a half wave $a/n$ is shorter than $s$, and the mean energy is finite.
:::

::: answer exr:sst-orthogonal
(a) The derivative of the bracket is $\psi_m\psi_n'' - \psi_m''\psi_n$. Put in @eq:sst-curvature for both. The terms with $U$ cancel, and $\frac{2m}{\hbar^2}(E_m - E_n)\psi_m\psi_n$ is left. (b) It is the bracket at $+\infty$ minus the bracket at $-\infty$. Bound states and their slopes go to zero there, so it is zero. (c) $(E_m - E_n)\int\psi_m\psi_n\,\mathrm{d}x = 0$, so the overlap is zero. (d) Nowhere. The potential cancels in (a), so the result holds for every well.
:::

::: solution exr:sst-orthogonal
For a box with hard walls, integrate from wall to wall instead. Both functions are zero at the walls, so the bracket is zero there too, although the slopes are not. The letter $m$ stands for the mass in front and for a number as an index. The mass cancels at the end.
:::

## Motion from states at rest

::: answer exr:sst-narrow
(a) All energies grow by the factor 4, so the period is a quarter: $\qty{0.92}{fs}$. (b) By $0.18a = \qty{0.090}{nm}$ to each side. (c) The swing is half as long and four times as fast, so the speed doubles, to $\qty{6.2e5}{m/s}$. (d) The wavelength is $cT = \qty{275}{nm}$. This is ultraviolet light and not visible.
:::

::: solution exr:sst-narrow
Part (c) fits the lowest energy: four times the kinetic energy means twice the speed. In (d) you can also divide the $\qty{1.10}{\micro m}$ of the wide box by 4. A little wider than $\qty{0.50}{nm}$, and the light of the swing enters the visible range. A width of $\qty{0.70}{nm}$ gives $\qty{540}{nm}$, which is green.
:::

::: answer exr:sst-phase-start
(a) The product of the two terms has now the extra factor $i$. With $\omega = (E_2 - E_1)/\hbar$ it is $\tfrac12\psi_1\psi_2\left(ie^{-i\omega t} - ie^{i\omega t}\right) = \psi_1\psi_2\sin\omega t$. (b) The sine is zero, so the mean is in the middle. Then the sine grows, and the density grows on the left: the electron moves to the left. (c) $\langle x \rangle = \frac{a}{2} - \frac{16a}{9\pi^2}\sin\omega t$. The speed at $t = 0$ is $\qty{-3.1e5}{m/s}$, and $\langle p \rangle = m\,\mathrm{d}\langle x \rangle/\mathrm{d}t = \qty{-2.8e-25}{kg m/s}$. (d) The energies and their probabilities are the same. The relative phase tells you at which point of its swing the electron is.
:::

::: solution exr:sst-phase-start
A pendulum makes the same point. Its energy says how far it swings. Only the phase says whether it is now at the end of its path or passes the middle, and in which direction. The electron is farthest to the left after a quarter of a period, $\qty{0.92}{fs}$.
:::

::: answer exr:sst-odd-pair
(a) $E_3 - E_1 = 8E_1$, so $T = h/(8E_1) = \qty{1.37}{fs}$. (b) In the middle $\psi_1 = \sqrt{2/a}$ and $\psi_3 = -\sqrt{2/a}$. The density is $\frac12\,\frac{2}{a} + \frac12\,\frac{2}{a} - \frac{2}{a}\cos\frac{2\pi t}{T}$. (c) Both states look the same in a mirror at the middle, and so does every sum of them. The density always has equal halves. (d) No. The centre of the charge stands still. An antenna of this simple kind needs a charge whose centre swings.
:::

::: solution exr:sst-odd-pair
At the start the density in the middle is zero, and the electron is in two humps near the walls. Half a period later the density in the middle is $4/a$, twice the largest density of the lowest state. The electron runs to the middle from both sides, and out again. Part (d) is your first selection rule. An electron in a box does not change from $\psi_3$ to $\psi_1$ by the light of a simple antenna. Chapter 13 studies such rules.
:::

::: hint exr:sst-mirror
Find the factor $e^{-iE_nt/\hbar}$ at the two times, for even and for odd $n$. Then compare $\psi_n(a - x)$ with $\psi_n(x)$. For (b), write the start as a part with odd $n$ and a part with even $n$. Each part is half the sum or half the difference of $\Psi(x,0)$ and $\Psi(a - x,0)$.
:::

::: answer exr:sst-mirror
(a) At half the time the factor is $e^{-i\pi n^2} = (-1)^n$, and $\psi_n(a - x) = (-1)^{n+1}\psi_n(x)$. So each term is $-c_n\psi_n(a - x)$. (b) At a quarter of the time the factor is 1 for even $n$ and $-i$ for odd $n$. The part with odd $n$ is $\tfrac12[\Psi(x,0) + \Psi(a - x,0)]$, the part with even $n$ is $\tfrac12[\Psi(x,0) - \Psi(a - x,0)]$. Add them with their factors. (c) At its first place and at the mirror image of it, each with the probability $1/2$. The two parts add no third term to the density, because they do not overlap. (d) One. Every measurement finds one electron, in one of the two places.
:::

## The finite well by hand

::: answer exr:sst-read-circle
(a) The circle meets the axes at $z_0 = 5.0$. From @eq:sst-circle, $U_0 = \frac{4z_0^2\hbar^2}{2ma^2} = 4 \times 25 \times \qty{0.106}{eV} = \qty{10.6}{eV}$. (b) There are four crossings, and $1 + \lfloor 3.18 \rfloor = 4$. (c) $z_1 = 1.31$ gives $E_1 = U_0(1.31/5.0)^2 = \qty{0.73}{eV}$, and $z_4 = 4.91$ gives $E_4 = \qty{10.2}{eV}$. (d) The fifth state needs $z_0 = 2\pi = 6.28$, so the depth must be $(6.28/5.0)^2 = 1.58$ times as large: $\qty{16.7}{eV}$, or $\qty{6.1}{eV}$ more.
:::

::: solution exr:sst-read-circle
The natural unit is $\varepsilon_0 = \hbar^2/(2ma^2) = 0.0381/0.60^2 = \qty{0.106}{eV}$. The highest state lies only $\qty{0.4}{eV}$ below the edge of the well, so its tail is long. A small error in $z_4$ matters little for $E_4$ itself, but it matters much for this distance.
:::

::: answer exr:sst-single
(a) The second state appears at $z_0 = \pi/2$. Below it $\frac{a}{2\hbar}\sqrt{2mU_0} < \frac{\pi}{2}$, which gives $a < \pi\hbar/\sqrt{2mU_0}$. (b) $\qty{0.19}{nm}$ and $\qty{0.61}{nm}$. (c) $E_1 = \frac{\pi^2\hbar^2}{2ma^2}$. Put in $a^2 = \pi^2\hbar^2/(2mU_0)$, and you get $U_0$.
:::

::: solution exr:sst-single
Part (c) is a rule that you can keep in your head: a second state fits as soon as half a wave with the energy $U_0$ fits into the well. The width for $\qty{1.0}{eV}$ is the one of @exr:sst-scale, for this reason.
:::

::: answer exr:sst-tail
(a) One side gives $\cos^2 z\int_0^\infty e^{-2\kappa s}\,\mathrm{d}s = \cos^2 z/(2\kappa)$. (b) $\int_{-a/2}^{a/2}\cos^2 kx\,\mathrm{d}x = \frac{a}{2} + \frac{\sin ka}{2k}$, and $\sin 2z = 2\sin z\cos z$. (c) With $k = \kappa\cos z/\sin z$ the second term is $\sin^2 z/\kappa$. Together with $\cos^2 z/\kappa$ it gives $1/\kappa$. (d) $P_\mathrm{out} = \frac{\cos^2 z/\kappa}{a/2 + 1/\kappa} = \frac{\cos^2 z}{\kappa a/2 + 1} = \frac{E/U_0}{1 + \zeta}$.
:::

::: solution exr:sst-tail
In (d), $\cos^2 z = z^2/z_0^2 = E/U_0$ comes from the line above @eq:sst-iterate. The odd states give the same formula, with sine and cosine exchanged. The whole area $a/2 + 1/\kappa$ is the area of a half wave, or of several, in a box of the width $a + 2/\kappa$. This is the reason for the fast estimate in the text.
:::

::: hint exr:sst-deuteron
A full well of the width $2R$ has $z = kR$ and $\zeta = \kappa R$. Which of its states are zero in the middle? For (c), the binding energy gives you $\kappa$ at once. Then look for the $z$ on the branch $\zeta = -z\cot z$, a little above $\pi/2$.
:::

::: answer exr:sst-deuteron
(a) The odd ones, because they are zero in the middle. (b) The first odd branch starts at $\pi/2$, so $z_0 = \frac{R}{\hbar}\sqrt{2mU_0} > \frac{\pi}{2}$, and $U_0 > \frac{\pi^2\hbar^2}{8mR^2} = \qty{23}{MeV}$. (c) $\kappa = \sqrt{2mB}/\hbar$ gives $1/\kappa = \qty{4.3}{fm}$ and $\zeta = 0.486$. The solution of $-z\cot z = 0.486$ is $z = 1.83$. Then $U_0 = \frac{\hbar^2}{2mR^2}(z^2 + \zeta^2) = \qty{34}{MeV}$. (d) The tail is $\qty{4.3}{fm}$ long, twice the range of the force. The two particles are outside the range of their own force for more than half of the time.
:::

## Reading a wave function from a potential

::: answer exr:sst-sketches
Drawing (c) is right. It has two nodes, and its waves are longer and higher on the right, where the electron is slower. In (a) all waves are equally long and high, as if the floor were flat. Drawing (b) has three nodes, so it is the fourth state. In (d) the long waves are on the left, where the electron is fast.
:::

::: solution exr:sst-sketches
Count the nodes first. This rules out (b) without any physics. Then compare the two halves. At the step the curve must go on without a jump and without a corner, and all four drawings obey this. Only the place where the bending changes is different.
:::

::: answer exr:sst-neutron
(a) $E/(mg) = 1.41/0.1025 = \qty{13.8}{\micro m}$. (b) Both start at zero on the plate with a corner, and end in a tail above their turning point. The lowest has one bump and no node. The second has one node and reaches higher. Its upper bump is the longer and higher one. (c) $v = \sqrt{2E/m} = \qty{1.64e-2}{m/s}$, less than two centimetres a second, and $\lambda = h/(mv) = \qty{24}{\micro m}$. (d) No state fits. The lowest state reaches from the plate to about $\qty{14}{\micro m}$, and its tail goes higher. If the ceiling is lower than this, every neutron touches it and is swallowed.
:::

::: solution exr:sst-neutron
A ball could bounce a millimetre high or a thousandth of that, so some balls would pass through every gap. The gap without neutrons is the sign of a lowest state. Its energy is about a millionth of a millionth of an electronvolt. The energies come from the zeros of a function that Chapter 12 introduces.
:::
