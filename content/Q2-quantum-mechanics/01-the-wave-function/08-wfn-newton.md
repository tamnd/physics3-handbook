---
title: When an electron moves like a ball
---

An electron is described by a wave, and a tennis ball moves on a path. Yet the ball is made of electrons and nuclei. So the wave has to know Newton's laws in some way. In 1927 Paul Ehrenfest found how, in a paper of three pages [@ehrenfest1927].

## The laws of the means

Follow the mean position $\langle x \rangle$ of a wave packet in time, and its mean momentum $\langle p \rangle$. The force on the particle is $F = -\partial U/\partial x$. **Ehrenfest's theorem** says
$$ \frac{\mathrm{d}\langle x \rangle}{\mathrm{d}t} = \frac{\langle p \rangle}{m} , \qquad \frac{\mathrm{d}\langle p \rangle}{\mathrm{d}t} = \langle F \rangle . $$ {#eq:wfn-ehrenfest}
These look like Newton's laws, with means in place of numbers. They follow from the Schrödinger equation without any approximation.

::: derivation der:wfn-ehrenfest (The laws of the means)
*The first law.* Differentiate @eq:wfn-mean under the integral, and use the balance @eq:wfn-continuity:
$$ \frac{\mathrm{d}\langle x \rangle}{\mathrm{d}t} = \int_{-\infty}^{\infty} x\,\frac{\partial |\Psi|^2}{\partial t}\,\mathrm{d}x = -\int_{-\infty}^{\infty} x\,\frac{\partial j}{\partial x}\,\mathrm{d}x = \int_{-\infty}^{\infty} j\,\mathrm{d}x . $$
The last step is an integration by parts, and the ends give nothing because $j$ is zero far out. By @eq:wfn-current the integral of $j$ is $\hbar/m$ times the imaginary part of $\int \Psi^*(\partial\Psi/\partial x)\,\mathrm{d}x$. By @eq:wfn-mean-p-operator that is $\langle p \rangle/m$.

*The second law.* Differentiate $\langle p \rangle = -i\hbar\int \Psi^*(\partial\Psi/\partial x)\,\mathrm{d}x$. Integrate the part with $\partial^2\Psi/\partial t\,\partial x$ by parts, so that no derivative stands on $\partial\Psi/\partial t$:
$$ \frac{\mathrm{d}\langle p \rangle}{\mathrm{d}t} = -i\hbar\int_{-\infty}^{\infty}\left(\frac{\partial \Psi^*}{\partial t}\frac{\partial \Psi}{\partial x} - \frac{\partial \Psi^*}{\partial x}\frac{\partial \Psi}{\partial t}\right)\mathrm{d}x . $$
Now put in the Schrödinger equation @eq:wfn-schrodinger and its complex conjugate. The terms with $U$ give
$$ \int_{-\infty}^{\infty} U\left(\Psi^*\frac{\partial \Psi}{\partial x} + \Psi\frac{\partial \Psi^*}{\partial x}\right)\mathrm{d}x = \int_{-\infty}^{\infty} U\,\frac{\partial |\Psi|^2}{\partial x}\,\mathrm{d}x = -\int_{-\infty}^{\infty} \frac{\partial U}{\partial x}\,|\Psi|^2\,\mathrm{d}x = \langle F \rangle . $$
The terms with second derivatives combine to $-\hbar^2/(2m)$ times the derivative of $|\partial\Psi/\partial x|^2$. Its integral is the difference of the values at the two ends, which is zero.
:::

## Is this Newton's second law?

Nearly. Look at the right side with care. It is the mean of the force over the whole packet. A ball at the place $\langle x \rangle$ would feel the force at that one place. The two are equal if the force is the same everywhere, or if it grows evenly with $x$. In these cases the forces on the left and the right half of the packet average to the force at the middle. So the centre of a packet moves exactly like a ball in three cases:

- with no force, $U$ flat;
- with a constant force, $U$ a straight slope;
- with the force of a spring, $U = \frac12m\omega^2x^2$.

It does not matter how broad the packet is, or what shape it has. @fig:wfn-slope shows the second case. The packet of a falling neutron grows broader all the time, and its centre follows the path of a stone.

::: figure fig:wfn-slope {fig=q2-01-slope width=0.8}
A neutron that is let go at rest, computed for a packet with $\Delta x = \qty{0.2}{\micro m}$ at the start. The curve is the centre of the packet, $\langle x \rangle$, and the band is $\langle x \rangle \pm \Delta x$. The dots are the places of a stone, let go at the same moment. After $\qty{0.1}{s}$ the packet has fallen $\qty{49}{mm}$, and $\Delta x$ has grown to $\qty{16}{mm}$.
:::

That neutrons fall like stones is a measured fact. In 1965 a group at Oak Ridge let slow neutrons fly through an empty tube $\qty{180}{m}$ long. On the way they fell by 12.7 to $\qty{15.5}{cm}$, depending on their speed. The better of the two results for their acceleration was $\qty{9.754(30)}{m/s^2}$. Stones at the same place fall with $\qty{9.797}{m/s^2}$ [@dabbs1965]. The difference is 1.4 standard deviations.

## Where Newton fails

Now let the force change strongly within the width of the packet. @fig:wfn-hill shows an electron of $\qty{1.0}{eV}$ that meets a thin hill of potential energy, $\qty{1.2}{eV}$ high. A ball with this energy would always turn back. The packet splits. Half of it goes on, and half of it comes back.

::: figure fig:wfn-hill {fig=q2-01-hill width=1}
A packet of $\qty{1.0}{eV}$ that meets a thin hill of $\qty{1.2}{eV}$, computed from the Schrödinger equation. (a) The density before and $\qty{30}{fs}$ after the start, with the hill in grey. (b) The mean position against time (solid), and the path of a ball with the same energy (dashed).
:::

What does the centre do? Before the hill it moves like a ball. Then it slows down, and it stays near the hill, @fig:wfn-hill (b). The theorem holds at every moment: the mean force on the packet is what stops the centre. But no ball moves like this. And if you look for the electron, you never find it near the centre. You find it far to the left or far to the right.

So Ehrenfest's theorem is always true, and it is useful only under a condition. The packet must be narrow compared with the distance over which the force changes. Then the mean of the force is close to the force at the mean, and Newton's laws hold for the centre.

## How long does a packet stay narrow?

Q1 found in Chapter 12 how a free Gaussian packet spreads. After a time $t$ its width is $s\sqrt{1 + (\hbar t/2ms^2)^2}$. It has doubled when the bracket under the root is 4:
$$ t_2 = \frac{2\sqrt{3}\,m s^2}{\hbar} . $$ {#eq:wfn-doubling}
The mass stands on top. @tbl:wfn-doubling compares four particles that all start with $s = \qty{0.1}{\micro m}$.

| Particle | Mass (kg) | Time to double its width |
|---|---|---|
| electron | $9.11 \times 10^{-31}$ | $\qty{0.30}{ns}$ |
| neutron | $1.67 \times 10^{-27}$ | $\qty{0.55}{\micro s}$ |
| rubidium atom | $1.44 \times 10^{-25}$ | $\qty{47}{\micro s}$ |
| dust grain, $\qty{1}{\micro m}$ across | $1.05 \times 10^{-15}$ | 4 days |

: The time in which a free packet with $\Delta x = \qty{0.1}{\micro m}$ doubles its width, by @eq:wfn-doubling. The dust grain has the density $\qty{2000}{kg/m^3}$. {#tbl:wfn-doubling}

A dust grain keeps its place to a ten-thousandth of a millimetre for days. And that is for a grain in perfect emptiness. In air, molecules hit it all the time, and each hit measures its place again. For a tennis ball the time is longer than the age of the universe. You may use Newton's laws for it with an easy mind.

For an electron it depends. In the beam of @ex:wfn-bach the force is zero, and the slits are as narrow as the packet: there you need the wave. In an old television tube the electron flies through fields that change over centimetres, and its packet stays below a millimetre. Its engineers used Newton's laws, and the picture was sharp.

::: check chk:wfn-newton
1. For which of these potential energies does the centre of every packet move exactly like a ball: $U = 0$, $U = mgx$, $U = \frac12m\omega^2x^2$, $U = Cx^4$?
2. A packet has split into two equal halves, one near $x = \qty{-10}{nm}$ and one near $\qty{10}{nm}$. Where is $\langle x \rangle$? What do you find when you look for the particle?
3. How does the time in @eq:wfn-doubling change if the grain has ten times the diameter and the same $s$?
:::
