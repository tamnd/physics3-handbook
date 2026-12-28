---
title: A step that is too high
---

Make the step higher than the energy of the electrons. Now every electron comes back, and so would every ball. Yet the two do not do the same thing. The ball turns at the edge. The electron goes in first, and it comes back a little late.

## A tail instead of a wave

With $E < U_0$ the equation behind the edge is $\psi'' = \kappa^2\psi$, with
$$ \kappa = \frac{\sqrt{2m(U_0 - E)}}{\hbar} . $$ {#eq:tnl-kappa}
You know its solutions from the finite well (@sec:sst-finite-well). One grows as $e^{\kappa x}$ and the other falls as $e^{-\kappa x}$. The step has no end on the right, so the growing one would become as large as you like. It is out. What stays is $\psi = Ce^{-\kappa x}$.

We do not have to fit the edge again. The old wave $e^{ik_2x}$ becomes the tail $e^{-\kappa x}$ if we write $i\kappa$ in place of $k_2$. The two conditions at the edge do not ask whether $k_2$ is real. So @eq:tnl-step-amplitudes still holds, with this one change:
$$ \frac{B}{A} = \frac{k_1 - i\kappa}{k_1 + i\kappa} , \qquad \frac{C}{A} = \frac{2k_1}{k_1 + i\kappa} . $$ {#eq:tnl-under-amplitudes}

Above and below the line of $B/A$ stand two complex numbers of the same length. So $|B/A| = 1$ and $R = 1$. All electrons return, as they should.

## How far in

And $C$ is not zero. Behind the edge there is a density, @fig:tnl-under. At the edge it is $|C|^2$, and @eq:tnl-under-amplitudes gives
$$ \frac{|C|^2}{|A|^2} = \frac{4k_1^2}{k_1^2 + \kappa^2} = \frac{4E}{U_0} . $$ {#eq:tnl-edge}
From there the density goes down as $e^{-2\kappa x}$. It falls by the factor $e$ over the depth
$$ \delta = \frac{1}{2\kappa} . $$ {#eq:tnl-depth}
For an electron $\qty{1.0}{eV}$ below the top this is $\qty{0.098}{nm}$, less than the size of an atom. After $\qty{0.225}{nm}$ the density is ten times smaller, and after $\qty{0.45}{nm}$ a hundred times. A proton with the same missing energy goes in 43 times less far, because $\kappa$ grows with the square root of the mass.

::: figure fig:tnl-under {fig=q2-03-under width=0.8}
Electrons of $\qty{1.0}{eV}$ at a step of $\qty{2.0}{eV}$ (grey), with $|A|^2 = 1$. In front, the two waves are equally strong, and between the stripes the density goes down to zero. The dotted line marks the depth $1/(2\kappa)$.
:::

Does a current flow into the step? The tail is a real function times one constant. Its phase is the same at all places, and then the current is zero (@eq:wfn-current-phase). On average as many electrons go in as come out. In front it is the same. The two waves carry equal currents in opposite directions, and nothing is left.

So electrons are behind the edge, where their kinetic energy would have to be negative. No measurement ever finds such a kinetic energy. To catch the electron in the tail, you must find its place to about $1/\kappa$. That spreads its momentum by about $\hbar\kappa$, and so its kinetic energy by about the amount $U_0 - E$ that was missing. After the measurement it is another state, with another energy.

## The wall behind the wall

All electrons come back, so $R$ tells us nothing about the step. But the reflected wave keeps a trace of it in its phase. Let us find it.

::: derivation der:tnl-hard-wall (Where the wave seems to turn)
Write the complex number $k_1 + i\kappa$ with its length and its angle $\theta$, where $\tan\theta = \kappa/k_1$. Then $k_1 - i\kappa$ has the angle $-\theta$, and @eq:tnl-under-amplitudes says $B/A = e^{-2i\theta}$. In front of the step
$$ \psi = Ae^{ik_1x} + Ae^{-2i\theta}e^{-ik_1x} = 2Ae^{-i\theta}\cos(k_1x + \theta) . $$
Carry this cosine on to the right, as if there were no step. It has its first zero where $k_1x + \theta = \pi/2$. Now $\pi/2 - \theta$ is the angle whose tangent is $k_1/\kappa$. So the zero lies at
$$ x_0 = \frac{1}{k_1}\arctan\frac{k_1}{\kappa} . $$ {#eq:tnl-hard-wall}
:::

A wave in front of an infinitely high wall has a zero at the wall. So our step acts on the wave in front like a hard wall at $x_0$, a little behind the edge, @fig:tnl-hard-wall. For slow electrons $x_0 \approx 1/\kappa$. This is why a finite well has nearly the levels of a box that is wider by $1/\kappa$ on each side. You used this in @sec:sst-finite-well, and @exr:tnl-well-again gets all the levels of the well from the angle $\theta$.

::: figure fig:tnl-hard-wall {fig=q2-03-hard-wall width=1}
The wave at a step of $\qty{2.0}{eV}$ for three energies, at one moment. The dashed curve carries the wave of the left side on to its first zero (dot). A hard wall there would do the same. It lies 0.14, 0.15 and $\qty{0.18}{nm}$ behind the edge. The tail is $1/\kappa$ long: 0.15, 0.20 and $\qty{0.44}{nm}$.
:::

The trace in the phase can be measured as a delay. A packet that meets the step comes back later than from a hard wall at the edge, by the time
$$ \tau = \frac{\hbar}{\sqrt{E(U_0 - E)}} . $$ {#eq:tnl-delay}
@exr:tnl-delay derives it. For $E = \qty{1.0}{eV}$ and $U_0 = \qty{2.0}{eV}$ it is $\qty{0.66}{fs}$. In this time the electron would fly $\qty{0.39}{nm}$, which is the way to the depth $1/\kappa$ and back.

Light does the same thing. Glass can reflect it totally at the inside of its surface. Then a tail of the light reaches into the air (@eq:frs-evanescent), and no energy flows away. In the lab of this chapter you catch this tail with a second piece of glass.

::: check chk:tnl-under-the-step
1. Electrons of $\qty{3.0}{eV}$ meet a step of $\qty{4.0}{eV}$. Over which depth does the density fall by the factor $e$? How large is the density at the edge, compared with $|A|^2$?
2. For which energy below the top is the density at the edge largest: a small one or a large one? And the depth?
3. All electrons come back, so $R = 1$. Still you can find electrons behind the edge. Explain to a friend why this is no contradiction.
:::
