---
title: Where the probability goes
---

A wave packet moves. Now the electron is probably on the left, and a little later it is probably on the right. In between, the probability must have passed. This section follows it on its way. It finds how much probability passes a mark each second, and it pays a debt: the reason why a wave function stays normalized.

## A balance between two marks

Think of a road with two counters, one at each end of a stretch. The first counts 20 cars a minute going in, and the second counts 15 going out. You do not have to look at the road to know that the number of cars on it grows by 5 each minute. Cars do not appear out of nothing, and they do not vanish.

Do the same for probability. Put two marks on the line, at $x_1$ and at $x_2$. Let $P$ be the probability to find the particle between them, @eq:wfn-interval. Write $j(x,t)$ for the probability that passes the place $x$ each second, counted positive to the right. If probability behaves like the cars, then
$$ \frac{\mathrm{d}P}{\mathrm{d}t} = j(x_1,t) - j(x_2,t) . $$ {#eq:wfn-books}
What comes in at the left mark adds to $P$, and what leaves at the right mark takes away from it. The quantity $j$ is the **probability current**. A probability is a pure number, so in one dimension $j$ has the unit $\unit{s^-1}$.

@fig:wfn-flow shows a packet on its way through two marks. It belongs to an electron of $\qty{1.0}{eV}$, and the marks are at 3 and $\qty{6}{nm}$. After $\qty{4.0}{fs}$ the front of the packet has come in. The probability between the marks is 0.27, and it grows by 0.19 each femtosecond. After $\qty{7.5}{fs}$ the two currents are nearly equal, and $P$ stands at its highest value, 0.83. After $\qty{10}{fs}$ the packet is leaving, at the rate of 0.20 each femtosecond.

::: figure fig:wfn-flow {fig=q2-01-flow width=1 interactive=wfn-current}
The density of a packet that passes two marks, at three times. The shaded area is the probability $P$ between the marks. The arrows at the marks show the current $j$ there. The electron has the mean energy $\qty{1.0}{eV}$, and the packet starts at $x = 0$ with $\Delta x = \qty{1.0}{nm}$.
:::

Let the two marks move close together, to $x$ and $x + \mathrm{d}x$. Then $P = |\Psi|^2\,\mathrm{d}x$, and the difference of the currents is $-(\partial j/\partial x)\,\mathrm{d}x$. The balance becomes a statement about one place:
$$ \frac{\partial |\Psi|^2}{\partial t} = -\frac{\partial j}{\partial x} . $$ {#eq:wfn-continuity}
Where more flows out than in, the density falls.

## The current from the Schrödinger equation

So far this is a hope. Does the Schrödinger equation keep such books, and what is $j$? The equation for a particle of mass $m$ in the potential energy $U(x)$ is
$$ i\hbar\frac{\partial \Psi}{\partial t} = -\frac{\hbar^2}{2m}\frac{\partial^2 \Psi}{\partial x^2} + U(x)\Psi . $$ {#eq:wfn-schrodinger}
It tells you how $\Psi$ changes. We need to know how $|\Psi|^2 = \Psi^*\Psi$ changes.

::: derivation der:wfn-current (The change of the density is a difference of currents)
By the product rule,
$$ \frac{\partial |\Psi|^2}{\partial t} = \Psi^*\frac{\partial \Psi}{\partial t} + \Psi\frac{\partial \Psi^*}{\partial t} . $$
Divide @eq:wfn-schrodinger by $i\hbar$ to get the first derivative. Take the complex conjugate to get the second one, which turns each $i$ into $-i$:
$$ \frac{\partial \Psi}{\partial t} = \frac{i\hbar}{2m}\frac{\partial^2 \Psi}{\partial x^2} - \frac{i}{\hbar}U\Psi , \qquad \frac{\partial \Psi^*}{\partial t} = -\frac{i\hbar}{2m}\frac{\partial^2 \Psi^*}{\partial x^2} + \frac{i}{\hbar}U\Psi^* . $$
Multiply the first by $\Psi^*$ and the second by $\Psi$, and add. The two terms with $U$ are opposite and cancel, because $U$ is real. What remains is
$$ \frac{\partial |\Psi|^2}{\partial t} = \frac{i\hbar}{2m}\left(\Psi^*\frac{\partial^2 \Psi}{\partial x^2} - \Psi\frac{\partial^2 \Psi^*}{\partial x^2}\right) = \frac{\partial}{\partial x}\left[\frac{i\hbar}{2m}\left(\Psi^*\frac{\partial \Psi}{\partial x} - \Psi\frac{\partial \Psi^*}{\partial x}\right)\right] . $$
To check the last step, carry out the derivative: the products of two first derivatives appear with opposite signs and cancel.

Compare with @eq:wfn-continuity. The square bracket is $-j$. The two terms in it are complex conjugates of each other, so their difference is $2i$ times the imaginary part of the first. With $i \times 2i = -2$,
$$ j = \frac{\hbar}{m}\,\mathrm{Im}\left(\Psi^*\frac{\partial \Psi}{\partial x}\right) . $$ {#eq:wfn-current}
:::

The comparison leaves one thing open. You could add to $j$ a number that is the same at all places, and @eq:wfn-continuity would still hold. We leave it out: where the wave is zero, nothing should flow.

Now the debt. In @sec:wfn-normalization you read that a wave function has to be normalized only once. Move the marks of @eq:wfn-books far out to both sides, where the wave is zero. Then $P$ is the probability to find the particle anywhere. No current passes the marks, so $\mathrm{d}P/\mathrm{d}t = 0$. If the area under the density is 1 today, it is 1 for ever. The proof used one property of the potential energy: it is a real number.

## The phase does the moving

The formula for $j$ becomes a picture when you write the wave as an arrow at each place, with the length $|\Psi|$ and the angle $\alpha(x,t)$: $\Psi = |\Psi|e^{i\alpha}$. The derivative has two parts, one from the length and one from the angle:
$$ \Psi^*\frac{\partial \Psi}{\partial x} = |\Psi|\frac{\partial |\Psi|}{\partial x} + i|\Psi|^2\frac{\partial \alpha}{\partial x} . $$
The first part is real and drops out. So
$$ j = |\Psi|^2 \times \frac{\hbar}{m}\frac{\partial \alpha}{\partial x} . $$ {#eq:wfn-current-phase}
This is a density times a velocity, as for cars. The velocity is large where the arrow turns fast from one place to the next. @fig:wfn-packet shows such a wave.

::: figure fig:wfn-packet {fig=q2-01-packet width=0.8}
A packet that moves to the right. (a) The real part of $\Psi$ (solid) and the imaginary part (dashed). The imaginary part runs a quarter of a wave ahead, and this order of the two tells the direction. (b) The density (thin) and the current (thick, with the scale chosen so that the two can be compared). Here they have almost the same shape.
:::

Four cases show how much the formula says.

*A plane wave.* In @eq:wfn-plane the angle is $\alpha = kx - \omega t$, so $\partial\alpha/\partial x = k$. With $\hbar k = p = mv$ you get $j = |A|^2v$. That is the number of particles that arrive each second in a beam, @eq:wfn-beam, now without the picture of a train.

*A common phase.* Multiply the whole wave by $e^{i\beta}$. All arrows turn by the same angle, $\partial\alpha/\partial x$ stays the same, and so does $j$.

*A real wave.* If $\Psi$ is real, or real times one common phase, the arrow does not turn from place to place. Then $j = 0$ everywhere. The states of a box in Q1 are of this kind. An electron in the lowest state of a box has kinetic energy, and still no probability flows, and its density stands still.

*The other direction.* Replace $\Psi$ by $\Psi^*$. Every $\alpha$ changes its sign, and the current runs backwards. The density is the same as before. So a picture of $|\Psi|^2$ does not tell you which way a particle goes.

::: example ex:wfn-two-way (Two beams against each other)
Electrons of $\qty{10}{eV}$ move to the right at $v = \qty{1.876e6}{m/s}$ and meet a wall that sends a part of them back. The wave in front of the wall is $\Psi = Ae^{ikx} + Be^{-ikx}$, times a common phase. Find the current.

The derivative is $ik(Ae^{ikx} - Be^{-ikx})$. Multiply by $\Psi^* = A^*e^{-ikx} + B^*e^{ikx}$:
$$ \Psi^*\frac{\partial \Psi}{\partial x} = ik\left(|A|^2 - |B|^2 + AB^*e^{2ikx} - A^*Be^{-2ikx}\right) . $$
The last two terms are complex conjugates with opposite signs, so together they are imaginary. Times $ik$ they are real, and they drop out of $j$. So
$$ j = \frac{\hbar k}{m}\left(|A|^2 - |B|^2\right) = v\left(|A|^2 - |B|^2\right) : $$
the current of the one beam minus that of the other. Let there be a million electrons for each metre on the way in, and a quarter of a million on the way back. Then
$$ j = v \times \frac{3}{4} \times \qty{1e6}{m^-1} = \qty{1.41e12}{s^-1} . $$
Three quarters of the electrons go through the wall.
:::

In this example the density has stripes. The amplitudes of the two directions add, so $|\Psi|^2$ swings between $(|A| - |B|)^2$ and $(|A| + |B|)^2$, which are 0.25 and 2.25 million for each metre. The current has no stripes, @fig:wfn-two-way. It cannot have any. The density does not change in time, so by @eq:wfn-books as much flows out of each stretch as flows in.

::: figure fig:wfn-two-way {fig=q2-01-two-way width=0.8}
The density (solid) and the current divided by the speed (dashed) for the two beams of @ex:wfn-two-way. The two waves make stripes in the density. The current is the same at every place.
:::

::: check chk:wfn-current
1. The probability between two marks falls by 0.025 in each femtosecond. At the left mark the current is $\qty{0.010}{fs^-1}$. How large is it at the right mark?
2. A friend says: "The electron in the lowest state of a box flies to and fro between the walls, so there must be a current." What does the formula say?
3. Two particles have the same density $|\Psi|^2$ at this moment. Will their densities be the same one second later?
:::
