---
title: When a barrier is clear as glass
---

What happens above the top of the barrier? A ball that is fast enough always gets across. Electrons of $\qty{2.5}{eV}$ at a barrier of $\qty{2.0}{eV}$ and $\qty{0.50}{nm}$ do not: 43 % of them turn back, because each edge is a step. But at $\qty{3.5}{eV}$ all of them pass, although both edges are still there. This section shows how two reflections can add up to none.

## Over the top

For $E > U_0$ there is a wave inside the barrier, with the $k_2$ of @eq:tnl-wave-numbers. We can take over @eq:tnl-barrier if we write $-ik_2$ in place of $\kappa$. The hyperbolic sine becomes a common sine, $\sinh^2\kappa a = -\sin^2k_2a$, and $U_0 - E$ changes its sign too:
$$ T = \left[1 + \frac{U_0^2}{4E(E - U_0)}\sin^2k_2a\right]^{-1} . $$ {#eq:tnl-over}
The sine goes up and down as the energy grows. Each time that it is zero, $T = 1$. This is so for $k_2a = n\pi$, when a whole number of half waves fits into the barrier:
$$ E_n = U_0 + \frac{n^2h^2}{8ma^2} , \qquad n = 1, 2, 3, \dots $$ {#eq:tnl-clear}
You know the second part. It is the energy of a particle in a box of the width $a$ (@eq:sst-box), counted from the top of the barrier.

For our barrier $h^2/(8ma^2) = \qty{1.504}{eV}$. So it is clear at 3.50 and at $\qty{8.02}{eV}$, @fig:tnl-clear. Between these energies $T$ goes down to 0.94. In a barrier twice as wide, more half waves fit, and the clear energies lie closer together. The dips between them are deepest near the top.

::: figure fig:tnl-clear {fig=q2-03-clear width=1}
(a) Transmission of electrons at barriers of $\qty{2.0}{eV}$, $\qty{0.50}{nm}$ wide (solid) and $\qty{1.0}{nm}$ wide (dashed). The dots are the first two clear energies of the narrow barrier. (b) A well of $\qty{10}{eV}$ and $\qty{0.50}{nm}$ also sends electrons back, except at certain energies (dots).
:::

## Two reflections that cancel

Each edge sends a wave back. How can both together send back nothing? Follow the wave on its way through the barrier, @fig:tnl-echoes.

At the front edge the part $r = (k_1 - k_2)/(k_1 + k_2)$ is reflected at once. At $\qty{3.504}{eV}$ it is 0.208. The rest goes in. At the back edge the wave meets the opposite step, and there the reflected part is $-r$. It goes back to the front edge, and most of it comes out. In doing so it passes the front edge twice, and this gives the factor $1 - r^2$. A small part stays inside and makes the trip again, and again.

::: figure fig:tnl-echoes {fig=q2-03-echoes width=0.75}
The waves that a barrier sends back at a clear energy, $\qty{3.504}{eV}$ for $\qty{2.0}{eV}$ and $\qty{0.50}{nm}$. The incoming wave has the amplitude 1. All paths lie on one line. They are drawn one below the other, so that you can tell them apart.
:::

The way to the back edge and home again is $2a$. At a clear energy this is a whole number of wavelengths. So all the later waves arrive with the same phase, and we may add them up as plain numbers:
$$ r - r(1 - r^2) - r^3(1 - r^2) - r^5(1 - r^2) - \dots = r - \frac{r(1 - r^2)}{1 - r^2} = 0 . $$ {#eq:tnl-echoes}
With our numbers this is $0.208 - 0.199 - 0.009 - \dots = 0$. The wave from the front edge is cancelled by all the others together.

The thin coat on a lens works in the same way (@sec:ifr-films). There the two reflections have the same sign, so the coat must be a quarter of a wavelength thick (@eq:ifr-quarter-wave). Our barrier has two reflections of opposite sign, and it needs half a wavelength. For the light between two mirrors E3 found a formula of the same form as @eq:tnl-over (@eq:fpi-airy-lossless). It is the same sum of paths.

## An atom that electrons do not see

Nothing in this argument needs a barrier. A well also has two edges. Write $-U_0$ for $U_0$ in @eq:tnl-over, and you have the transmission across a well of the depth $U_0$. Slow electrons nearly all turn back, although the well pulls them in. At certain energies all pass, @fig:tnl-clear (b).

In 1921 Carl Ramsauer saw something like this in a gas [@ramsauer1921]. He sent slow electrons through argon and measured how often they hit an atom. One expects that slower electrons are thrown off their way more often. Below some electronvolts the opposite was true. The slower the electrons, the freer their way, as if the atoms were not there. Later measurements put the energy of the clearest view near $\qty{0.25}{eV}$. There an argon atom scatters more than ten times less than at $\qty{1}{eV}$ [@buckman1997]. This is the **Ramsauer-Townsend effect**. Students can see it on a table with a tube full of xenon, at about $\qty{1}{eV}$ [@kukolich1968].

For the slow electron an atom is a small well. In a clear window the wave fits into it so well that it leaves as if there had been no well. A square well on a line is only a rough model of a round atom. It tells you why there is a window, but not where. The energy must come from a calculation in three dimensions.

## Two walls stop less than one

Now put two barriers in a row, with a gap between them. Each lets a few electrons through. A ball that gets through a barrier with the chance $T_1$ has to get through twice, so two barriers must stop more than one. For waves this is wrong at some energies.

::: example ex:tnl-double (A level between two walls)
In a crystal, electrons of the mass $0.067\,m_\mathrm{e}$ meet two barriers of $\qty{0.30}{eV}$. Each is $\qty{3.0}{nm}$ wide, and the gap between them is $\qty{5.0}{nm}$. The energy is $\qty{0.0886}{eV}$. Compare balls and waves.

One barrier has $T_1 = 0.083$ at this energy (@eq:tnl-barrier). A ball in the gap may bounce to and fro many times before it leaves. The chances of all its ways add up to
$$ T_1^2(1 + R_1^2 + R_1^4 + \dots) = \frac{T_1^2}{1 - R_1^2} = \frac{T_1}{2 - T_1} = 0.043 . $$
This is about half of $T_1$. For waves we add amplitudes, not chances. The fit at the four edges, done by a short program, gives $T = 1.000$. At $\qty{0.050}{eV}$ it gives 0.00087, 47 times less than one barrier lets through there.
:::

What is special about $\qty{0.0886}{eV}$? Make the outer walls infinitely thick, and the gap becomes a finite well. The loop of @eq:sst-iterate gives it one low level, at $\qty{0.0896}{eV}$. So the electrons pass when their energy fits the level between the walls, @fig:tnl-double. This is **resonant tunnelling**.

::: figure fig:tnl-double {fig=q2-03-double width=0.8}
Transmission through the two barriers of @ex:tnl-double (solid) and through one of them (dashed). At half its height the peak is $\qty{4.7}{meV}$ wide.
:::

@fig:tnl-inside shows how it works. At the energy of the level, each wave that has gone to and fro in the gap comes back in step with the next one. The wave in the gap grows until its density is 46 times that of the beam. A little of it leaks out on both sides. On the front side the leak cancels the wave that the first barrier sends back, as in @eq:tnl-echoes. On the far side it is as strong as the incoming beam. At another energy the waves in the gap are out of step, and nothing builds up.

::: figure fig:tnl-inside {fig=q2-03-inside width=1}
The density for @ex:tnl-double, with $|A|^2 = 1$ and the barriers in grey. (a) On resonance the wave fills the gap. Mind the scale. (b) Away from it, almost nothing gets into the gap.
:::

In 1974 Leroy Chang, Leo Esaki and Raphael Tsu built this from layers of gallium arsenide and aluminium gallium arsenide [@chang1974]. As they raised the voltage, the current grew to a peak and then fell. The voltage had pulled the level out of reach of the electrons. A part in which more voltage gives less current can drive an oscillator. Diodes with two barriers now make waves of up to $\qty{1.98}{THz}$ at room temperature [@asada2021].

::: check chk:tnl-resonances
1. A barrier is $\qty{2.0}{eV}$ high and $\qty{0.25}{nm}$ wide. Find the lowest energy at which it lets all electrons through.
2. Two equal barriers have $T_1 = 0.10$ each at some energy. Which part of the balls gets through both? What is the largest part that is possible for waves?
3. Electrons of one energy pass a well without reflection. You make the well a little wider. Must the energy go up or down to have a clear way again?
:::
