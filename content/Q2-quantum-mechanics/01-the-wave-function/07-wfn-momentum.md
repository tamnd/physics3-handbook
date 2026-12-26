---
title: Momentum from a wave function
---

The density tells you where the particle may be found. Where in the wave does the momentum hide? Not in the density: the last section ended with two waves that have the same density and run in opposite directions. The momentum is in the ripples, in how fast the arrow turns from place to place. This section reads it out in two ways.

## A sum of plane waves

A plane wave $e^{ipx/\hbar}$ has one exact momentum $p$. Q1 built wave packets by adding many such waves, in Chapter 12. The reverse is possible too: each packet can be taken apart into plane waves (math3:N8). Write $\Phi(p)$ for the amplitude with which the wave of momentum $p$ takes part. At one moment of time,
$$ \Psi(x) = \frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty} \Phi(p)\,e^{ipx/\hbar}\,\mathrm{d}p . $$ {#eq:wfn-from-momentum}
To find $\Phi$ from a given $\Psi$, compare $\Psi$ with each plane wave in turn. That is what the integral
$$ \Phi(p) = \frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty} \Psi(x)\,e^{-ipx/\hbar}\,\mathrm{d}x $$ {#eq:wfn-to-momentum}
does. The second factor turns the arrows of $\Psi$ back by $px/\hbar$. If $\Psi$ has ripples of the momentum $p$, all the arrows then point the same way, and they add up to a long one. If not, they point in all directions, and the sum is small.

The function $\Phi(p)$ is the **momentum-space wave function**. It holds the same facts as $\Psi(x)$, because you can compute each from the other. And Born's rule holds for it too. The probability to find a momentum between $p$ and $p + \mathrm{d}p$ is
$$ \mathrm{d}P = |\Phi(p)|^2\,\mathrm{d}p . $$ {#eq:wfn-momentum-density}
The factors in front of the integrals are chosen so that the area under $|\Phi|^2$ is 1 when the area under $|\Psi|^2$ is 1.

## The far screen measures momentum

This is less strange than it looks, for you have seen a $|\Phi|^2$ already. An electron leaves a slit with the forward momentum $p$ and a small sideways momentum $p_x$. It flies on in a straight line, on average. On a screen far away it lands at the angle $\theta = p_x/p$, @fig:wfn-far-screen. The slit is then tiny compared with the pattern, so the place on the screen tells the sideways momentum. The pattern on a far screen is a graph of $|\Phi(p_x)|^2$.

::: figure fig:wfn-far-screen {fig=q2-01-far-screen width=0.8}
A far screen as a momentum meter. An electron that leaves the slits with the sideways momentum $p_x$ lands at the angle $p_x/p$. So the pattern on the screen shows the probability of each sideways momentum. A scheme, not to scale.
:::

::: example ex:wfn-slit-momentum (The sideways momentum behind one slit)
Directly behind a slit of width $a = \qty{62}{nm}$ the wave is even, $\Psi = 1/\sqrt{a}$ from $-a/2$ to $a/2$. Find $\Phi$, and the smallest sideways momentum that never occurs.

By @eq:wfn-to-momentum, with $p$ for the sideways momentum,
$$ \Phi(p) = \frac{1}{\sqrt{2\pi\hbar a}}\int_{-a/2}^{a/2} e^{-ipx/\hbar}\,\mathrm{d}x = \frac{1}{\sqrt{2\pi\hbar a}} \times \frac{2\hbar}{p}\sin\frac{pa}{2\hbar} . $$
It is zero for the first time when $pa/(2\hbar) = \pi$. That is at the momentum
$$ p_1 = \frac{h}{a} = \qty{1.069e-26}{kg m/s} . $$
The electrons of the experiment have the forward momentum $\qty{1.323e-23}{kg m/s}$. The ratio of the two is $\qty{0.81}{mrad}$. This is the angle $\lambda/a$, where the broad hump of @sec:wfn-two-slits ends.
:::

The narrower the slit, the larger is $h/a$, and the broader the hump. That is Heisenberg's uncertainty relation at work, which you know from Q1. To hold a particle in a small space, you need plane waves of many different momenta.

## The mean momentum without $\Phi$

The mean momentum follows from $\Phi$ like the mean position from $\Psi$:
$$ \langle p \rangle = \int_{-\infty}^{\infty} p\,|\Phi(p)|^2\,\mathrm{d}p . $$ {#eq:wfn-mean-p}
To use it you first have to compute $\Phi$. There is a shorter way, and all of quantum mechanics uses it. Look at what a derivative does to a plane wave:
$$ -i\hbar\frac{\partial}{\partial x}\,e^{ipx/\hbar} = p\,e^{ipx/\hbar} . $$
The derivative, times $-i\hbar$, takes the momentum out of the wave and puts it in front as a factor. This instruction, "differentiate and multiply by $-i\hbar$", is the **momentum operator**
$$ \hat{p} = -i\hbar\frac{\partial}{\partial x} . $$ {#eq:wfn-p-operator}
The hat says that $\hat{p}$ is not a number. It is something to be done to the function on its right.

::: derivation der:wfn-mean-p (The mean momentum from $\Psi$)
Let $\hat{p}$ act on $\Psi$ in the form @eq:wfn-from-momentum. Each plane wave gets its own factor $p$:
$$ \hat{p}\,\Psi = \frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty} p\,\Phi(p)\,e^{ipx/\hbar}\,\mathrm{d}p . $$
Multiply by $\Psi^*(x)$, integrate over $x$, and do the integral over $x$ first:
$$ \int_{-\infty}^{\infty} \Psi^*\,\hat{p}\,\Psi\,\mathrm{d}x = \int_{-\infty}^{\infty} p\,\Phi(p)\left[\frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty} \Psi^*(x)\,e^{ipx/\hbar}\,\mathrm{d}x\right]\mathrm{d}p . $$
The square bracket is the complex conjugate of @eq:wfn-to-momentum, so it is $\Phi^*(p)$. The right side is the integral of $p\,|\Phi|^2$. So
$$ \langle p \rangle = \int_{-\infty}^{\infty} \Psi^*\,\hat{p}\,\Psi\,\mathrm{d}x . $$ {#eq:wfn-mean-p-operator}
:::

Mind the order. The operator acts on the $\Psi$ to its right, and only then you multiply by $\Psi^*$. For $x$ the order would not matter. In Chapter 6 you will see that Heisenberg's relation comes from this difference.

The mean of $p^2$ works in the same way: let $\hat{p}$ act twice. That gives $-\hbar^2\,\partial^2/\partial x^2$, and $\langle p^2 \rangle/(2m)$ is the mean kinetic energy. One integration by parts makes it easier to read. The wave is zero far out, so the ends give nothing, and
$$ \langle K \rangle = \frac{\hbar^2}{2m}\int_{-\infty}^{\infty} \left|\frac{\partial \Psi}{\partial x}\right|^2\mathrm{d}x . $$ {#eq:wfn-kinetic}
Now you can see kinetic energy in the graph of a wave. Where the wave is steep or has many ripples, the integral is large. A flat wave costs little.

## Narrow here, broad there

Take the Gaussian of @eq:wfn-gaussian, with $\Delta x = s$. It is real, so its mean momentum is zero: @eq:wfn-mean-p-operator gives $-i\hbar$ times the integral of $\Psi\,\partial\Psi/\partial x$, and this is the change of $\frac12\Psi^2$ from one end to the other. The mean of $p^2$ is not zero.

::: derivation der:wfn-gaussian-momentum (The momentum spread of a Gaussian)
The derivative of $e^{-x^2/(4s^2)}$ brings the factor $-x/(2s^2)$. So
$$ \langle p^2 \rangle = \hbar^2\int_{-\infty}^{\infty}\left|\frac{\partial \Psi}{\partial x}\right|^2\mathrm{d}x = \frac{\hbar^2}{4s^4}\int_{-\infty}^{\infty} x^2\,|\Psi|^2\,\mathrm{d}x = \frac{\hbar^2}{4s^4} \times s^2 = \frac{\hbar^2}{4s^2} . $$
The integral in the middle is $\langle x^2 \rangle$, and for a Gaussian around zero it is $s^2$. Since $\langle p \rangle = 0$, the standard deviation is
$$ \Delta p = \frac{\hbar}{2s} , \qquad \Delta x\,\Delta p = \frac{\hbar}{2} . $$ {#eq:wfn-gaussian-dp}
:::

This is the smallest product that Heisenberg's relation allows. The momentum density of a Gaussian is a Gaussian too (math3:N8). @fig:wfn-momentum shows two of them. Halve the width in position, and the width in momentum doubles.

::: figure fig:wfn-momentum {fig=q2-01-momentum width=1}
Two Gaussian states of an electron. Left: the density in position, for (a) $s = \qty{0.1}{nm}$ and (c) $s = \qty{0.2}{nm}$. Right: the density in momentum of the same states, (b) and (d). Each double arrow runs one standard deviation to both sides, so its length is $2\Delta x$ or $2\Delta p$. The state that is narrow in position is broad in momentum.
:::

::: example ex:wfn-gaussian-energy (What it costs to be small)
An electron is in a Gaussian state of the width $s = \qty{0.1}{nm}$, the size of an atom. Its mass is $m = \const{m_e}$. Find its momentum spread and its mean kinetic energy.

By @eq:wfn-gaussian-dp,
$$ \Delta p = \frac{\hbar}{2s} = \qty{5.27e-25}{kg m/s} . $$
The mean momentum is zero, so $\langle p^2 \rangle = (\Delta p)^2$, and
$$ K = \frac{(\Delta p)^2}{2m} = \qty{0.952}{eV} . $$
In three dimensions each direction costs the same, so it is about $\qty{3}{eV}$. The outer electrons of atoms have energies of this size. Squeeze the electron into a tenth of the width, and the energy grows a hundred times. That is why an atom does not collapse: a smaller electron cloud would cost too much kinetic energy.
:::

One more state deserves a look, the even box directly behind a slit. In @eq:wfn-kinetic its derivative is zero inside. At the edges the wave falls from $1/\sqrt{a}$ to zero over no distance at all. The steeper the edge, the larger the integral, and for a perfectly sharp edge it grows without limit. The momentum density of @ex:wfn-slit-momentum agrees: for large $p$ it falls only as $1/p^2$, so the mean of $p^2$ is infinite.

No real slit does this. The wave falls off within some small distance at each edge, and the kinetic energy stays finite. The even box is a good model for the pattern on the screen, and a bad one for the mean kinetic energy. A model can be right for one question and useless for the next.

::: check chk:wfn-momentum
1. A Gaussian state is made three times as wide. What happens to $\Delta p$, and to the mean kinetic energy?
2. Multiply a real wave function $f(x)$ by $e^{ikx}$. What is the mean momentum of the new state?
3. A friend says: "The mean momentum of this state is zero, so the particle is at rest." What is wrong?
:::
