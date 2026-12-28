---
title: A step
---

A ball that rolls fast enough towards a low step goes up and rolls on. It never turns back. An electron at such a step does something that no ball does. Most of the time it goes on, and sometimes it comes back. This section finds out how often. A single step is the simplest change of a potential, and all the barriers of this chapter are made of steps.

## Three waves

Electrons fly to the right, all with the same energy $E$. In front of the point $x = 0$ their potential energy is zero. Behind it the potential energy is $U_0$, and there it stays, @fig:tnl-step. We begin with $E > U_0$. A ball would slow down at the step and keep going.

The beam is steady, and all electrons have one energy. So we need a solution of @eq:sst-tise, one piece for each side. Where the potential is constant the solutions are waves, with the wave numbers
$$ k_1 = \frac{\sqrt{2mE}}{\hbar} , \qquad k_2 = \frac{\sqrt{2m(E - U_0)}}{\hbar} . $$ {#eq:tnl-wave-numbers}
Behind the step the electron has less kinetic energy. So $k_2$ is smaller than $k_1$, and the wave there is longer.

::: figure fig:tnl-step {fig=q2-03-step width=0.95}
A step of $U_0 = \qty{1.0}{eV}$ and electrons of $E = \qty{1.5}{eV}$. The three waves are drawn above it, each at one moment. The reflected wave $B$ has the wavelength of the incoming wave $A$. The wave $C$ behind the step is 1.73 times as long.
:::

Which waves do we need? One comes in from the left. The step may send a part of it back, and a part may go on. Nobody sends electrons from the right, so behind the step there is only a wave to the right:
$$ \psi = Ae^{ik_1x} + Be^{-ik_1x} \quad (x < 0) , \qquad \psi = Ce^{ik_2x} \quad (x > 0) . $$ {#eq:tnl-step-waves}

A wave that runs along the whole line cannot be normalized. @sec:wfn-current gave it another meaning. It describes a steady beam, and $|A|^2$ is the number of incoming electrons on each metre (@eq:wfn-beam).

## Fit the two sides

At $x = 0$ the function $\psi$ and its slope must be continuous, as at the edge of a well (@sec:sst-finite-well). This gives two equations:
$$ A + B = C , \qquad k_1(A - B) = k_2C . $$
The amplitude $A$ is set by the source of the beam. The two equations fix the other two amplitudes:
$$ \frac{B}{A} = \frac{k_1 - k_2}{k_1 + k_2} , \qquad \frac{C}{A} = \frac{2k_1}{k_1 + k_2} . $$ {#eq:tnl-step-amplitudes}

You have seen this formula before. When a light rope is tied to a heavy one, a wave on the rope splits in the same way (@eq:trw-coefficients). So does light at the surface of glass (@eq:frs-normal). In all three cases a wave comes to a place where its wavelength changes at once, and the two sides must fit. Only the meaning of the wave is new.

As long as $k_1$ and $k_2$ differ, $B$ is not zero. So some electrons turn back, although all of them have enough energy to go on.

## From amplitudes to probabilities

How many turn back? To count electrons we need the currents, the numbers that pass each second. The current of a wave is the density times the speed, $\hbar k/m$ (@eq:wfn-current). In front of the step two waves run against each other, and the total current is the difference of the two (@ex:wfn-two-way).

The **transmission probability** $T$ is the current that goes on, divided by the current that comes in. The reflection probability $R$ is the current that goes back, divided by the same incoming current:
$$ R = \frac{|B|^2}{|A|^2} = \left(\frac{k_1 - k_2}{k_1 + k_2}\right)^2 , \qquad T = \frac{k_2|C|^2}{k_1|A|^2} = \frac{4k_1k_2}{(k_1 + k_2)^2} . $$ {#eq:tnl-step-rt}

In $R$ both waves have the same speed, and it cancels. In $T$ it does not. Behind the step the electrons are slower, and this is where the factor $k_2/k_1$ comes from. If you leave it out, you count electrons on each metre, not electrons that arrive.

The sum is $R + T = 1$, because $(k_1 - k_2)^2 + 4k_1k_2 = (k_1 + k_2)^2$. It must be so. The beam is steady, so electrons do not pile up at the step, and each of them goes one way or the other.

::: example ex:tnl-step (One in fourteen comes back)
Electrons of $E = \qty{1.5}{eV}$ meet a step of $U_0 = \qty{1.0}{eV}$. Which part of them comes back? How dense is the beam behind the step?

The mass cancels in the ratio of the wave numbers. Only the kinetic energies count, $\qty{1.5}{eV}$ in front and $\qty{0.5}{eV}$ behind:
$$ \frac{k_2}{k_1} = \sqrt{\frac{0.5}{1.5}} = 0.577 , \qquad \frac{B}{A} = \frac{1 - 0.577}{1 + 0.577} = 0.268 . $$
So $R = 0.268^2 = 0.072$, about one electron in fourteen, and $T = 0.928$.

Behind the step $C/A = 2/1.577 = 1.268$, and $|C|^2/|A|^2 = 1.61$. There are more electrons on each metre behind the step than in the incoming beam. But they fly at 0.577 of the speed, and $1.61 \times 0.577 = 0.928$. The numbers fit.
:::

@fig:tnl-step-density shows the density for this example. In front of the step the two waves make stripes, half a wavelength apart. Behind it there is one wave, and its density is the same everywhere.

::: figure fig:tnl-step-density {fig=q2-03-step-density width=0.8}
The density for @ex:tnl-step, with $|A|^2 = 1$. The step begins at $x = 0$ (grey). The stripes in front show that a part of the beam comes back.
:::

## A drop sends electrons back too

Now turn the step around, so that the potential energy falls at $x = 0$. A ball gets faster there. No force holds it back, and none pushes it back.

Look at $R$ in @eq:tnl-step-rt. If you exchange $k_1$ and $k_2$, nothing changes. A drop sends back as many electrons as a step up between the same two wavelengths. That answers the first question of the start. For electrons of $\qty{1.0}{eV}$ at a drop of $\qty{10}{eV}$, $R = 0.29$. At $\qty{0.1}{eV}$ it is 0.67, so two slow electrons of three turn back at the edge. The slower they come, the more of them return, @fig:tnl-step-energy.

::: figure fig:tnl-step-energy {fig=q2-03-step-energy width=0.8}
The reflection probability at a step up of the height $U_0$ (solid) and at a drop of the same size (dashed). The red dot is @ex:tnl-step. The black dots are electrons of 0.1 and $\qty{1.0}{eV}$ at a drop of $\qty{10}{eV}$.
:::

Has anybody seen this? In 2001 Fujio Shimizu let neon atoms fall on a surface of silicon at a grazing angle [@shimizu2001]. Towards the surface they moved with only some millimetres a second. An atom near a surface is attracted, so its potential energy drops. A ball would hit the wall. At about $\qty{1}{mm/s}$ more than 30 % of the atoms came back like light from a mirror. Their wavelength in this direction was $\qty{20}{\micro m}$.

## How sharp is a sharp edge?

Something seems wrong here. Neither $\hbar$ nor the mass is left in $R$. By our formula one ball in fourteen should also come back from a step that takes two thirds of its kinetic energy.

The answer is in the word "suddenly". We let the potential change at one point. For a wave this means: over a length much shorter than the wavelength. A smooth step can be seen as many small steps, one behind the other. Each sends back a small wave, but they come back with different phases and cancel.

There is an exact solution for one smooth step, and it shows how fast this happens [@landau1977]. @fig:tnl-smooth gives $R$ for our electrons of $\qty{1.5}{eV}$, whose wavelength is $\qty{1.0}{nm}$. With a rise over $\qty{0.1}{nm}$ almost nothing changes. Over $\qty{0.5}{nm}$ one electron in 240 comes back. Over $\qty{1.0}{nm}$ it is one in 30 000.

::: figure fig:tnl-smooth {fig=q2-03-smooth width=1}
(a) Two smooth steps of $\qty{1.0}{eV}$. The width $w$ is the length over which the potential energy rises from 10 % to 90 %, here $\qty{0.1}{nm}$ (solid) and $\qty{0.5}{nm}$ (dashed). (b) The reflection probability against the width, for electrons of $\qty{1.5}{eV}$. The dots are the two steps of (a).
:::

A ball of $\qty{10}{g}$ at $\qty{1}{m/s}$ has a wavelength of $\qty{7e-32}{m}$. No edge in the world is sharp for it. So the ball always goes on, and our formula does not hold for it. It holds for slow electrons at the edge of a crystal layer. It also holds for cold atoms, if their waves are longer than the reach of the surface.

::: check chk:tnl-step
1. Electrons of $\qty{2.0}{eV}$ meet a sharp step of $\qty{1.5}{eV}$. Find $R$ and $T$.
2. In the first question $|C|^2/|A|^2 = 16/9$. A friend says: "So more electrons go on than come in." What do you answer?
3. Electrons of $\qty{0.50}{eV}$ come to a drop of $\qty{4.0}{eV}$. Find $R$ for a sharp edge. What happens to it when the drop is spread over $\qty{5}{nm}$?
:::
