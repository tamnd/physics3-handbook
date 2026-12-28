---
title: Solutions
---

## Check yourself

::: answer chk:tnl-step
1. The kinetic energies are 2.0 and $\qty{0.5}{eV}$, so $k_2/k_1 = 1/2$. Then $R = (1/3)^2 = 1/9$ and $T = 8/9$.
2. More electrons are on each metre behind the step, but they fly half as fast. In each second $\frac{16}{9} \times \frac12 = \frac89$ of the incoming number passes. It is the current that counts, not the density.
3. The kinetic energies are 0.50 and $\qty{4.5}{eV}$, so $k_2/k_1 = 3$ and $R = (2/4)^2 = 0.25$. The wavelength in front is $\qty{1.7}{nm}$. A drop that is spread over $\qty{5}{nm}$ is smooth for such a wave, and almost nothing comes back.
:::

::: answer chk:tnl-under-the-step
1. They are $\qty{1.0}{eV}$ below the top, so the depth is again $\qty{0.098}{nm}$. At the edge the density is $4E/U_0 = 3.0$ times $|A|^2$ (@eq:tnl-edge).
2. For a small one. $4E/U_0$ is close to 4 near the top, and the depth $1/(2\kappa)$ grows without limit when $E$ comes close to $U_0$.
3. Each electron that goes in comes out again, as a ball thrown up comes down. At any moment some are inside. $R$ counts how many come back in the end, and the density says where they are on the way. The two numbers answer different questions.
:::

::: answer chk:tnl-barrier
1. $e^{-2\kappa\,\Delta a} = 1/10$, so $\Delta a = \ln 10/(2\kappa) = 2.303/\qty{10.25}{nm^{-1}} = \qty{0.225}{nm}$.
2. $T = 0.15^2 = 0.0225$, because the speed is the same on both sides. The electrons still have $\qty{0.80}{eV}$.
3. No more electrons can come out than go in, so $T$ is never above 1. The short form needs a thick barrier, and here $\kappa a$ is only 0.5. With $4E(U_0 - E) = U_0^2$ the exact value is $1/(1 + \sinh^2 0.5) = 1/1.272 = 0.79$.
:::

::: answer chk:tnl-resonances
1. $h^2/(8ma^2) = 0.376/0.25^2 = \qty{6.02}{eV}$, so the energy is $2.0 + 6.0 = \qty{8.0}{eV}$.
2. For balls $0.10/(2 - 0.10) = 0.053$. For waves all can pass, $T = 1$, at an energy that fits a level between the walls.
3. Down. A whole number of half waves must fit into the well. If the well is wider, the wave inside may be longer, and a longer wave has less energy.
:::

## A step

::: answer exr:tnl-both-ways
(a) The kinetic energies are 4.0 and $\qty{1.0}{eV}$, so $k_2/k_1 = 1/2$. $R = 1/9$, $T = 8/9$, $|C|^2/|A|^2 = (4/3)^2 = 16/9$. (b) Now $k_2/k_1 = 2$. $R = 1/9$, $T = 8/9$, $|C|^2/|A|^2 = (2/3)^2 = 4/9$. (c) $R$ and $T$ compare currents, and they do not change when you exchange $k_1$ and $k_2$. $|C|^2/|A|^2$ compares densities. Behind the step up the electrons are slow and close together, and behind the drop they are fast and far apart.
:::

::: solution exr:tnl-both-ways
Multiply the density by the ratio of the speeds as a test. Up: $\frac{16}{9} \times \frac12 = \frac89$. Down: $\frac49 \times 2 = \frac89$. The same energy $E$, counted from the lower floor, belongs to both parts. For one pair of regions and one energy the way across is equally easy in both directions. This holds for every potential on a line, not only for a step.
:::

::: answer exr:tnl-stripes
(a) The density goes from 0.36 to 1.96, in units of $\qty{1e6}{m^{-1}}$. The roots are $|A| - |B| = 0.6$ and $|A| + |B| = 1.4$, in units of $\qty{1e3}{m^{-1/2}}$. So $|A| = 1.0$ and $|B| = 0.4$. (b) $R = 0.4^2/1.0^2 = 0.16$. (c) The stripes are $\qty{0.50}{nm}$ apart, which is half a wavelength. So $\lambda = \qty{1.0}{nm}$, and $E = 0.0381 \times (2\pi/1.0)^2 = \qty{1.50}{eV}$. (d) A step up of $\qty{1.23}{eV}$.
:::

::: solution exr:tnl-stripes
For (d) look at the edge. The density has a maximum there, so $B/A$ is positive: $B/A = +0.4$. By @eq:tnl-step-amplitudes $k_1 > k_2$, and this is a step up. With $k_2/k_1 = (1 - 0.4)/(1 + 0.4) = 0.429$ the kinetic energy behind the edge is $0.429^2 \times 1.50 = \qty{0.28}{eV}$. The rest, $\qty{1.23}{eV}$, is the height of the step. A step higher than $E$ would send everything back, and the minima would go down to zero.
:::

::: answer exr:tnl-half
(a) $k_2/k_1 = (\sqrt2 - 1)/(\sqrt2 + 1) = 0.172$. (b) $E/U_0 = 1.030$. (c) With a small $U_0/E$, $k_2/k_1 = \sqrt{1 - U_0/E} \approx 1 - U_0/(2E)$. Then $k_1 - k_2 \approx k_1U_0/(2E)$ and $k_1 + k_2 \approx 2k_1$. The ratio is $U_0/(4E)$. (d) The approximation gives 0.00063 and the exact formula 0.00069, so it is 10 % too small.
:::

::: solution exr:tnl-half
For (a), $R = 1/2$ means $(k_1 - k_2)/(k_1 + k_2) = 1/\sqrt2$. For (b), $k_2^2/k_1^2 = 1 - U_0/E = 0.0294$, so $E/U_0 = 1/0.9706 = 1.030$. The electrons must be only 3 % above the top of the step. A little higher and most of them go on. For a beam splitter you would need electrons of a sharp energy.
:::

::: answer exr:tnl-neon
(a) $\lambda = h/(mv) = \qty{2.0e-5}{m} = \qty{20}{\micro m}$, and $K = \frac12mv^2 = \qty{1.68e-32}{J} = \qty{1.05e-13}{eV}$. (b) $\sqrt{0.30} = 0.548$, so $k_2/k_1 = 1.548/0.452 = 3.42$. The kinetic energy behind the drop is $3.42^2 = 11.7$ times $K$, and the drop is $10.7K = \qty{1.1e-12}{eV}$. (c) $k_1/k_2 = \sqrt{1.05 \times 10^{-13}/0.10} = 1.0 \times 10^{-6}$. Then $R \approx 1 - 4k_1/k_2$, less than 1 by only $4 \times 10^{-6}$. (d) The drop is not sharp, even for a wave of $\qty{20}{\micro m}$. The potential energy falls over a long way, and only a part of the wave comes back.
:::

::: solution exr:tnl-neon
For (c) write $R = \left(\frac{1 - s}{1 + s}\right)^2$ with the small number $s = k_1/k_2$. For a small $s$ this is $1 - 4s$. The attraction between an atom and a surface reaches far out, and it gets weaker step by step. An atom that comes in more slowly has a longer wave, and the same drop is then sharper for it. So $R$ must grow as the speed goes to zero. That is what the experiment found [@shimizu2001].
:::

## A step that is too high

::: answer exr:tnl-metal-tail
(a) $\kappa = 5.123\sqrt{4.5} = \qty{10.9}{nm^{-1}}$, so $1/(2\kappa) = \qty{0.0460}{nm}$. (b) $e^{-2\kappa x} = 10^{-6}$ gives $x = 13.82 \times 0.0460 = \qty{0.64}{nm}$. (c) This is only two or three atoms away. A second piece of metal must come closer than a nanometre to catch any of these electrons.
:::

::: solution exr:tnl-metal-tail
$\ln 10^6 = 13.82$. The electrons outside are the reason why a tunnelling microscope works, and also why its tip must be moved with great care. For each factor of ten the distance is $2.303 \times 0.0460 = \qty{0.106}{nm}$. Section 7 comes back to this number.
:::

::: hint exr:tnl-well-again
In one round the wave crosses the well twice and is reflected twice.
:::

::: answer exr:tnl-well-again
(a) By $2ka - 4\theta$. (b) The phase must be a multiple of $2\pi$, so $ka - 2\theta = (n - 1)\pi$ with $n = 1, 2, 3, \dots$ (c) $\cos\theta = k/\sqrt{k^2 + \kappa^2} = z/z_0$. Then $z = (n - 1)\frac\pi2 + \arccos\frac{z}{z_0} = \frac{n\pi}{2} - \arcsin\frac{z}{z_0}$.
:::

::: solution exr:tnl-well-again
The sum of the squares is $k^2 + \kappa^2 = 2mU_0/\hbar^2$, and half the width times its root is $z_0$ (@eq:sst-circle). In (c) we used $\arccos u = \frac\pi2 - \arcsin u$. The first level has $n = 1$, because $\theta$ is between 0 and $\pi/2$ and the wave must turn by a positive angle. In a box with hard walls $\theta = \pi/2$ at every energy, and $ka = n\pi$. The fit of four amplitudes in Chapter 2 and the round trip here are two ways to say one thing: the wave must agree with itself.
:::

::: hint exr:tnl-delay
In (a), $k_1$ depends on $E$ too. From $E = \hbar^2k_1^2/(2m)$ you get $\mathrm{d}k_1/\mathrm{d}E = 1/(\hbar v)$.
:::

::: answer exr:tnl-delay
(a) The derivative of the phase by $E$ is $-2\,\frac{\mathrm{d}\theta}{\mathrm{d}E} - \frac{x}{\hbar v} - \frac t\hbar$. It is zero for $x = -v(t - \tau)$ with $\tau = -2\hbar\,\mathrm{d}\theta/\mathrm{d}E$. (b) $\cos\theta = k_1/\sqrt{k_1^2 + \kappa^2} = \sqrt{E/U_0}$. Its derivative gives $\mathrm{d}\theta/\mathrm{d}E = -1/\big(2\sqrt{E(U_0 - E)}\big)$, and @eq:tnl-delay follows. (c) $\frac{2}{\kappa v} = \frac{2m}{\hbar\kappa k_1} = \frac{\hbar}{\sqrt{E(U_0 - E)}}$. (d) For $E \to 0$ the electron is slow, and even a short way takes long. For $E \to U_0$ it goes in deeper and deeper.
:::

::: solution exr:tnl-delay
For (b) take the derivative of both sides of $\cos\theta = \sqrt{E/U_0}$. The left side gives $-\sin\theta\,\frac{\mathrm{d}\theta}{\mathrm{d}E}$ and the right side $\frac{1}{2\sqrt{EU_0}}$. With $\sin\theta = \sqrt{(U_0 - E)/U_0}$ the result follows. For (c) use $\hbar k_1 = \sqrt{2mE}$ and $\hbar\kappa = \sqrt{2m(U_0 - E)}$, so that $k_1\kappa = 2m\sqrt{E(U_0 - E)}/\hbar^2$. The time $\tau$ compares the packet with one that turns at the edge at once. A clock in the forbidden region would be another matter, and Section 8 says more about it. The delay is a statement about long packets only. A packet that is short in time has many energies, and each part of it has its own delay.
:::

## A square barrier

::: answer exr:tnl-width
(a) From 0.025 at $\qty{0.3}{nm}$ to $8 \times 10^{-6}$ at $\qty{0.8}{nm}$ are 3.5 powers of ten. So one power of ten takes $\qty{0.14}{nm}$. (b) $2\kappa = 2.303/0.142 = \qty{16.2}{nm^{-1}}$, so $\kappa = \qty{8.1}{nm^{-1}}$ and $U_0 - E = 0.0381 \times 8.1^2 = \qty{2.5}{eV}$. (c) About 3.3. This fits $E = \qty{1.0}{eV}$ and $U_0 = \qty{3.5}{eV}$, and also $E = \qty{6.3}{eV}$ and $U_0 = \qty{8.8}{eV}$. (d) No. At this width the short form gives 1.45, and the true $T$ is below 1.
:::

::: solution exr:tnl-width
For (c), $0.025 \times e^{16.2 \times 0.3} = 3.2$, and the exact number is 3.27. Now solve $16u(1 - u) = 3.27$ for $u = E/U_0$. The two solutions are $u = 0.286$ and 0.714. With $U_0 - E = \qty{2.5}{eV}$ they give the two pairs. The points of one energy cannot decide between them, and a second measurement with other electrons can. The reading of the factor in front is uncertain: a small error of the slope becomes a large one at $a = 0$. The slope is what such a plot measures well.
:::

::: answer exr:tnl-hydrogen
(a) $\kappa = 5.123 \times \sqrt{1836 \times 0.40} = \qty{139}{nm^{-1}}$ and $2\kappa a = 13.9$. So $e^{-2\kappa a} = 9.3 \times 10^{-7}$. (b) About $10^8$ times a second. (c) $2\kappa a$ grows by $\sqrt2$ to 19.6, and $e^{-19.6} = 3.0 \times 10^{-9}$. This is 310 times less. (d) Compare the rates of the reaction with common hydrogen and with deuterium. If the particle goes over the top of the barrier with the help of heat, the two rates differ much less.
:::

::: solution exr:tnl-hydrogen
The chemistry of the two is the same, because the electrons see the same charge. Only the mass differs. So a large ratio of the two rates speaks for tunnelling. A second test is the temperature. A rate that needs heat to lift the particle over the barrier falls steeply in the cold, and tunnelling goes on. Our square barrier is a rough model, and the numbers show only the order of magnitude. A thickness of $\qty{0.045}{nm}$ in place of 0.050 would already make (b) four times larger.
:::

::: answer exr:tnl-top
(a) For a small $\kappa a$, $\sinh^2\kappa a \approx \kappa^2a^2 = 2m(U_0 - E)a^2/\hbar^2$. The difference $U_0 - E$ cancels, and with $E = U_0$ the second term is $mU_0a^2/(2\hbar^2) = z_0^2$. (b) $z_0 = \frac12 \times 0.50 \times 5.123 \times \sqrt2 = 1.81$, so $T = 1/(1 + 3.28) = 0.23$. (c) $z_0 = 1$ needs $a = 2/(5.123\sqrt2) = \qty{0.276}{nm}$. (d) It is a straight line, because $\psi'' = 0$.
:::

::: solution exr:tnl-top
More exactly, the real and the imaginary part of $\psi$ are each a straight line. With the wave $\psi_ae^{ik_1(x - a)}$ behind the barrier, the solution inside is $\psi_a[1 + ik_1(x - a)]$. At the front edge it has the size $|\psi_a|\sqrt{1 + k_1^2a^2}$. You can fit it there, and this gives (a) in a second way. A ball that arrives with exactly the energy of the top would creep up and never arrive. The wave takes no notice of this special case. $T$ goes smoothly through $E = U_0$, as @fig:tnl-clear shows.
:::

::: hint exr:tnl-sheet
In (a), show first that $\kappa a$ goes to zero although $U_0$ goes to infinity. In (c), use @eq:sst-tise over the thin barrier.
:::

::: answer exr:tnl-sheet
(a) $\kappa^2a^2 \approx 2mU_0a^2/\hbar^2 = 2mSa/\hbar^2$ goes to zero with $a$. So $\sinh^2\kappa a \approx 2mU_0a^2/\hbar^2$, and the second term of @eq:tnl-barrier is $\frac{U_0^2}{4EU_0} \cdot \frac{2mU_0a^2}{\hbar^2} = \frac{mS^2}{2\hbar^2E}$. (b) $T = 1/(1 + 6.56) = 0.13$. (c) See the solution. (d) Nothing in $T$: it contains only $S^2$.
:::

::: solution exr:tnl-sheet
(b) $mS^2/(2\hbar^2E) = S^2/(4 \times 0.0381 \times E) = 1/0.1524 = 6.56$. (c) Inside the thin barrier $\psi'' = 2m(U_0 - E)\psi/\hbar^2$. Over the short width $a$ the slope changes by $2mU_0a\,\psi(0)/\hbar^2$, and the part with $E$ vanishes with $a$. Now fit: $A + B = F$ and $ik_1F - ik_1(A - B) = (2mS/\hbar^2)F$. Put $B = F - A$ into the second equation. It gives $A/F = 1 + imS/(\hbar^2k_1)$, and $|A/F|^2 = 1 + m^2S^2/(\hbar^4k_1^2)$. With $\hbar^2k_1^2 = 2mE$ this is (a). (d) $R$ and $T$ are the same for a sheet that pushes and one that pulls. The difference is that the thin well has one bound state besides (@eq:sst-shallow).
:::

## When a barrier is clear as glass

::: answer exr:tnl-windows
(a) $h^2/(8ma^2) = \qty{0.376}{eV}$, so $E_n = 2.0 + 0.376n^2$: 2.38, 3.50 and $\qty{5.38}{eV}$. (b) $\qty{3.50}{eV}$. There one half wave fits into $\qty{0.50}{nm}$, so two fit into $\qty{1.0}{nm}$. (c) Inside, the electrons have $\qty{0.50}{eV}$ of kinetic energy and a wavelength of $\qty{1.73}{nm}$. The barrier must be $\qty{0.87}{nm}$ thick, or a multiple of this.
:::

::: solution exr:tnl-windows
Every clear energy of the narrow barrier is also one of the wide barrier, namely with an even $n$. In (c) you can use $E - U_0 = 0.376/a^2$ with $a$ in nanometres, which gives $a = \sqrt{0.376/0.50} = \qty{0.867}{nm}$. Without the barrier the electrons would also all pass. But the barrier is not without effect: the wave behind it has another phase.
:::

::: hint exr:tnl-coat
Both edges are steps up. Which sign do the two reflected waves have?
:::

::: answer exr:tnl-coat
(a) $\frac{k_1 - k_\mathrm{m}}{k_1 + k_\mathrm{m}} = \frac{k_\mathrm{m} - k_2}{k_\mathrm{m} + k_2}$ gives $k_\mathrm{m}^2 = k_1k_2$. (b) The two waves have the same sign, so the second one needs an extra way of half a wavelength. The layer is a quarter of a wavelength thick, $a = \pi/(2k_\mathrm{m})$. (c) $k_\mathrm{m}^2$ goes with the kinetic energy, so $1.5 - U_\mathrm{m} = \sqrt{1.5 \times 0.5} = 0.866$. So $U_\mathrm{m} = \qty{0.634}{eV}$, $k_\mathrm{m} = \qty{4.77}{nm^{-1}}$ and $a = \qty{0.329}{nm}$. (d) No. Neither the sizes nor the phases fit at another energy.
:::

::: solution exr:tnl-coat
Write (a) with $s = k_1/k_\mathrm{m}$ and $u = k_\mathrm{m}/k_2$. Then both sides have the form $(s - 1)/(s + 1)$ and $(u - 1)/(u + 1)$, and they are equal only for $s = u$. We left out the waves that go to and fro more than once in the layer. If you add all of them, the result stays the same: $R$ is exactly zero. This is the rule for the coat of a lens, whose index should be the root of the index of the glass (@eq:ifr-coating-r). There, too, the coat is right for one colour only.
:::

::: answer exr:tnl-argon
(a) A half wave fits if $E + U_0 = 0.376n^2/0.40^2 = 2.35n^2$ in electronvolts. So $U_0 = \qty{2.10}{eV}$ for $n = 1$ and $\qty{9.15}{eV}$ for $n = 2$. (b) With $k_2 = 5.123\sqrt{3.10} = \qty{9.02}{nm^{-1}}$, $\sin k_2a = -0.449$. The second term is $\frac{2.10^2}{4 \times 1.0 \times 3.10} \times 0.202 = 0.072$, and $T = 0.93$. (c) With the next $n$: $4 \times 2.35 - 2.10 = \qty{7.3}{eV}$ and $9 \times 2.35 - 9.15 = \qty{12.0}{eV}$. (d) An atom is round and has no sharp edge, and the electron can pass beside it.
:::

::: solution exr:tnl-argon
One window cannot fix the depth, because each whole number of half waves gives another well. That is a common trap when a model is fitted to one number. Even with the right depth, the model has no answer to the next question: how large does the atom seem to the beam? On a line every electron meets the atom. In space most of them pass beside it, and the scattered wave runs out in all directions.
:::

::: answer exr:tnl-peaks
(a) 0.068 and $\qty{0.275}{eV}$. (b) The ratio is 4.0. In a box $E_2/E_1 = 4$. (c) With $0.376/0.067 = \qty{5.61}{eV.nm^2}$, $a = \sqrt{5.61/0.068} = \qty{9.1}{nm}$. (d) At this energy $\kappa = 5.123\sqrt{0.067 \times 0.232} = \qty{0.64}{nm^{-1}}$, so $1/\kappa = \qty{1.57}{nm}$. The gap is $9.1 - 3.1 = \qty{6.0}{nm}$. (e) Close to the top of the barriers $\kappa$ is small. The wave leaks out fast, and it cannot build up as sharply.
:::

::: solution exr:tnl-peaks
The figure was computed with a gap of $\qty{6.0}{nm}$, so the estimate is good. For the second peak the same correction fails: there $1/\kappa = \qty{4.8}{nm}$ is more than the barrier is thick. It is an accident that the ratio is so close to 4. A finite well has its levels closer together than a box, but the second peak is not held by a thick wall any more. For (e) you can also think in times. A narrow peak belongs to an electron that stays long in the gap, and a wide one to an electron that is soon gone.
:::
