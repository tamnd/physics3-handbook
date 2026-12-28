---
title: Position and momentum as bases
---

A photon has two components, and a particle on a line has endlessly many. In @sec:brk-kets we cut the line into cells, and we have been careful ever since. Now we let the cells shrink to nothing. Sums become integrals, and that is most of the story. But a few things break on the way, and it is good to know which.

## A place as a state

In @eq:brk-grid the component of a state for cell $j$ is $\psi_j\sqrt h$. It gets smaller and smaller as the cells shrink, although $\psi$ stays the same. So we divide the factor out and define
$$ \lvert x_j\rangle = \frac{1}{\sqrt h}\,\lvert j\rangle , \qquad\text{then}\quad \langle x_j\vert\psi\rangle = \psi_j . $$
Now nothing depends on $h$ any more, and we can go to the limit:
$$ \langle x\vert\psi\rangle = \psi(x) . $$ {#eq:brk-place}
The wave function is the bracket of the state with a place. So $\psi(x)$ is not the state. It is the list of components of $\lvert\psi\rangle$ in one basis, the basis of the places.

The 1 of @eq:brk-closure turns into an integral as well. The sum of all $\lvert j\rangle\langle j\rvert$ is the sum of all $\lvert x_j\rangle\langle x_j\rvert\,h$, and with small cells this is
$$ \int \lvert x\rangle\langle x\rvert\,\mathrm{d}x = 1 . $$ {#eq:brk-place-closure}
Put it into the bracket $\langle\phi\vert\psi\rangle$, and out comes $\int\phi^*\psi\,\mathrm{d}x$, our @eq:brk-integral.

## The narrowest hump

What does it cost? The states $\lvert j\rangle$ have the length 1, and two of them are orthogonal. So the bracket of $\lvert x_j\rangle$ with itself is $1/h$, and with any other $\lvert x_k\rangle$ it is 0. When $h$ goes to zero, the first number grows without limit. We write the result with a new sign:
$$ \langle x\vert x'\rangle = \delta(x - x') . $$ {#eq:brk-delta}
This $\delta$ is *Dirac's delta*. Think of a box of the width $h$ and the height $1/h$ that stands at zero, @fig:brk-delta. Its area is 1 for every $h$. Multiply it by a smooth function $f$ and integrate: you get the mean of $f$ over the box. For a narrow box this is the value at zero, so
$$ \int f(x)\,\delta(x)\,\mathrm{d}x = f(0) . $$ {#eq:brk-sift}
For $f = \cos x$ a box with $h = 1$ gives 0.9589. With $h = 0.1$ it gives 0.9996 already. Only @eq:brk-sift is ever used. A $\delta$ outside an integral is a promise that an integral will come.

::: figure fig:brk-delta {fig=q2-05-delta width=1}
Dirac's delta as a limit. (a) Three boxes with the area 1. (b) The product of the narrowest box with a smooth curve. Its area is close to the value of the curve at zero, because over a narrow box the curve hardly changes.
:::

So $\lvert x\rangle$ has no finite length, and it is not the state of any particle. A particle at an exact place would need plane waves of every momentum, and an endless energy. What $\lvert x\rangle$ stands for is the last step of a finer and finer detector. All results that you can test come from integrals over a small piece of the axis. There everything is finite.

## Momentum as a basis

The states of one exact momentum are the plane waves of Chapter 1. In our language the momentum operator has the eigenvectors $\lvert p\rangle$ with $\hat{p}\,\lvert p\rangle = p\,\lvert p\rangle$, and their list in the basis of the places is
$$ \langle x\vert p\rangle = \frac{1}{\sqrt{2\pi\hbar}}\,e^{ipx/\hbar} . $$ {#eq:brk-xp}
Its size is the same everywhere: a particle with an exact momentum can be at any place with equal chance. So $\lvert p\rangle$ has no finite length either, and $\langle p\vert p'\rangle = \delta(p - p')$. The factor in front is chosen to give exactly this.

Now change from places to momenta. As in the last section, you put a 1 into the bracket:
$$ \langle p\vert\psi\rangle = \int \langle p\vert x\rangle\,\langle x\vert\psi\rangle\,\mathrm{d}x = \frac{1}{\sqrt{2\pi\hbar}}\int e^{-ipx/\hbar}\,\psi(x)\,\mathrm{d}x = \Phi(p) . $$ {#eq:brk-to-momentum}
This is @eq:wfn-to-momentum. The Fourier transform is nothing but a change of basis, and the plane waves are the entries of its table. The star in the bracket turns $e^{ipx/\hbar}$ into $e^{-ipx/\hbar}$. The way back is @eq:wfn-from-momentum, with the 1 made of momenta. @tbl:brk-continuous puts the two kinds of basis side by side.

| | A list that you can count | Places on a line |
| --- | --- | --- |
| basis | $\lvert a_n\rangle$ | $\lvert x\rangle$ |
| component | $\langle a_n\vert\psi\rangle$ | $\langle x\vert\psi\rangle = \psi(x)$ |
| right angles | $\langle a_m\vert a_n\rangle = 1$ or 0 | $\langle x\vert x'\rangle = \delta(x - x')$ |
| the 1 | $\sum_n \lvert a_n\rangle\langle a_n\rvert$ | $\int \lvert x\rangle\langle x\rvert\,\mathrm{d}x$ |
| Born rule | $P(a_n) = \lvert\langle a_n\vert\psi\rangle\rvert^2$ | $\mathrm{d}P = \lvert\langle x\vert\psi\rangle\rvert^2\,\mathrm{d}x$ |

: From sums to integrals. For momenta, write $p$ in place of $x$. {#tbl:brk-continuous}

::: example ex:brk-box-momentum (What is the momentum in a box?)
A particle is in the lowest state of a box of the width $a$. Its energy is $E = \pi^2\hbar^2/(2ma^2)$. Many people say: so its momentum is $+\pi\hbar/a$ or $-\pi\hbar/a$. Is this true?

Put the middle of the box at $x = 0$, so that $\psi = \sqrt{2/a}\,\cos(\pi x/a)$. The two plane waves in the cosine give two terms in @eq:brk-to-momentum, and together
$$ |\Phi(p)|^2 = \frac{4\pi a}{\hbar}\,\frac{\cos^2(pa/2\hbar)}{\bigl(\pi^2 - (pa/\hbar)^2\bigr)^2} . $$ {#eq:brk-box-momentum}
@fig:brk-box-momentum shows it. There is one broad hump, and it is highest at $p = 0$. The momenta $\pm\pi\hbar/a$ have nothing special. About 70 percent of the results lie between them. The hump ends at $\pm3\pi\hbar/a$, with 99.5 percent of all results in it.

The wave has only half a ripple between the walls. That is too little to tell a momentum with any precision.
:::

::: figure fig:brk-box-momentum {fig=q2-05-box-momentum width=0.85}
The momenta in the lowest state of a box. The dashed lines stand at $\pm\pi\hbar/a$, the momenta of a ball with the same energy. A measurement can give any momentum under the curve.
:::

One thing about this example is strange. The energy is sharp, but $p^2/(2m)$ is not. In the mean both agree: $\langle p^2\rangle = (\pi\hbar/a)^2$. The rest is the work of the walls. At a wall the wave has a kink, and the kink adds waves of large momentum. They are rare, but the mean of $p^4$ is already infinite.

## Where care is needed

In the last example the table of the momentum hides a trap. Take a particle that can only be to the right of a wall at $x = 0$. Is $\hat{p} = -i\hbar\,\partial/\partial x$ an observable there?

::: derivation der:brk-half-line (The end of the line)
Compute the difference of the two sides of @eq:brk-hermitian-bracket. The star changes the sign of $i$, so the two derivatives come with the same sign:
$$ \langle\phi\rvert\,\hat{p}\,\lvert\psi\rangle - \langle\psi\rvert\,\hat{p}\,\lvert\phi\rangle^* = -i\hbar\int_0^\infty \frac{\mathrm{d}}{\mathrm{d}x}\bigl(\phi^*\psi\bigr)\,\mathrm{d}x = i\hbar\,\phi^*(0)\,\psi(0) . $$
For an observable this must be zero. On a full line it is, because the waves vanish at both ends. Here the end at $x = 0$ is left over.
:::

Without any condition at the wall the operator even has the solution $e^{-\kappa x}$ with the "momentum" $i\hbar\kappa$. No instrument shows such a number. If all waves must be zero at the wall, the end term vanishes, but no eigenvector is left: a plane wave is nowhere zero. So on a half line there is no observable of momentum. The energy has no such trouble there, because the wall sends each wave back with the opposite momentum.

This is the care that we promised. For a table with $N$ rows the test @eq:brk-hermitian is enough. For endlessly many components you must also say what the waves do at the ends, and then ask if enough eigenvectors are left. For the systems of this book somebody has checked it. The full story is in math3:N12.

::: check chk:brk-continuous
1. What is $\int x^2\,\delta(x)\,\mathrm{d}x$? And what is $\int \cos x\;\delta(x - \pi)\,\mathrm{d}x$?
2. In which unit do you measure $\langle x\vert\psi\rangle$, and in which $\langle p\vert\psi\rangle$? Why are they not pure numbers like the components of a photon?
3. A friend says: "The particle in the box has a momentum of $\pi\hbar/a$, we only do not know its sign." Which measurement would show that this is wrong?
:::
