---
title: Two coupled masses
---

Two carts on a track are joined by springs. Pull one cart aside and let go, and soon both move without any rhythm that you could tap with a finger. Yet two special starts give a clean swing that goes on in the same way. M2 found them for two blocks in its Chapter 4. Here we write the forces as a matrix, and the two special starts come out as its eigenvectors.

## Two carts and three springs

Two carts of mass $m$ roll on a straight track between two walls, as in @fig:eig-carts. A spring of constant $k$ joins each cart to its wall, and a third spring, also of constant $k$, joins the carts. Let $x_1$ and $x_2$ be the shifts of the carts from rest, positive to the right. The left spring pulls cart 1 with $-kx_1$. The middle spring is stretched by $x_2 - x_1$, and it pulls cart 1 to the right and cart 2 to the left with $k(x_2 - x_1)$. So
$$ m\ddot{x}_1 = -2kx_1 + kx_2 , \qquad m\ddot{x}_2 = kx_1 - 2kx_2 . $$
In the form of @eq:cpl-matrix this is $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$ with
$$ \mathsf{M} = \begin{pmatrix} m & 0 \\ 0 & m \end{pmatrix} , \qquad \mathsf{K} = \begin{pmatrix} 2k & -k \\ -k & 2k \end{pmatrix} . $$ {#eq:eig-carts}
You can also read $\mathsf{K}$ straight off the springs. The entry $K_{ij}$ is minus the force on cart $i$ when cart $j$ moves by a unit distance and the other cart is held. This rule works for any set of springs. The matrix is symmetric, $K_{12} = K_{21}$, because the middle spring pulls on each cart with the same force, by Newton's third law.

::: figure fig:eig-carts {fig=f3-11-carts width=1}
Two carts of mass $m$ between two walls, joined by three springs of constant $k$. The shifts $x_1$ and $x_2$ are measured from rest, positive to the right. The middle spring (accent) couples the carts: it is stretched by $x_2 - x_1$.
:::

## The modes as eigenvectors

A [[normal mode]] is a motion in which both carts swing with one angular frequency $\omega$, in step or in opposite step. Try $\mathbf{x}(t) = \mathbf{a}\cos(\omega t)$. Then $\ddot{\mathbf{x}} = -\omega^2\mathbf{x}$, and $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$ becomes
$$ \mathsf{K}\mathbf{a} = \omega^2\mathsf{M}\mathbf{a} . $$ {#eq:eig-generalized}
The time has dropped out, and only a problem about a direction is left. The column $\mathbf{a}$ tells how far each part moves in the mode, and it is the **mode shape**. With equal masses, $\mathsf{M} = m\mathsf{I}$, and the equation is $\mathsf{K}\mathbf{a} = m\omega^2\,\mathbf{a}$. So the mode shape is an eigenvector of $\mathsf{K}$, and its eigenvalue is $\lambda = m\omega^2$. With unequal masses, @eq:eig-generalized is a slightly wider problem. Its condition is @eq:cpl-det, $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$, and @sec:eig-tower uses it.

::: example ex:eig-carts (Two carts and three springs)
Two carts of \qty{0.50}{kg} are joined by three springs of \qty{20}{N/m} as in @fig:eig-carts. Find the frequencies and the shapes of the two modes.

*Estimate.* With the middle spring removed, each cart swings at $\sqrt{k/m} = \qty{6.3}{rad/s}$. The middle spring can only add stiffness, so neither mode is slower than this.

*Eigenvalues.* $\mathsf{K} = k\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$. The matrix in the brackets has the trace 4 and the determinant 3. @eq:eig-char2 gives the eigenvalues 1 and 3, so $\lambda = k$ and $3k$. Then $m\omega^2 = \lambda$ gives
$$ \omega_1 = \sqrt{\frac{k}{m}} = \qty{6.32}{rad/s} , \qquad \omega_2 = \sqrt{\frac{3k}{m}} = \qty{10.95}{rad/s} , $$
the frequencies \qty{1.01}{Hz} and \qty{1.74}{Hz}.

*Shapes.* For $\lambda = k$ the first row of $\mathsf{K} - k\mathsf{I}$ reads $kx_1 - kx_2 = 0$, so $\mathbf{a}_1 = (1, 1)$: the carts move together. For $\lambda = 3k$ it reads $-kx_1 - kx_2 = 0$, so $\mathbf{a}_2 = (1, -1)$: the carts move in opposite step.

*Check.* In the first mode the middle spring keeps its length, so each cart feels its wall spring only, and $\omega_1 = \sqrt{k/m}$. In the second mode the middle of the middle spring stays at rest. Each cart then pulls half of that spring, which has the constant $2k$, together with its wall spring of $k$, and $\omega_2 = \sqrt{3k/m}$.
:::

The matrix in the brackets is the sheet matrix of @eq:eig-sheet with the sign of its off-diagonal entries changed. It has the same eigenvectors, with the two eigenvalues swapped. Mode 1 is the motion of start A in @fig:eig-predict, and mode 2 is start B. Each start keeps its shape for all time, and B is faster by $\sqrt{3}$.

## Any motion as a sum of modes

Start C of @fig:eig-predict is not a mode. But its shape $(1, 0)$ is a sum of the two mode shapes: $(1, 0) = \tfrac{1}{2}(1, 1) + \tfrac{1}{2}(1, -1)$. Each part swings at its own frequency, so
$$ x_1 = \tfrac{1}{2}\cos(\omega_1 t) + \tfrac{1}{2}\cos(\omega_2 t) , \qquad x_2 = \tfrac{1}{2}\cos(\omega_1 t) - \tfrac{1}{2}\cos(\omega_2 t) , $$ {#eq:eig-start-c}
in centimetres. At $t = 0$ these give $(1, 0)$, and they solve the equations because each part does. The right cart, held at first, starts to move. @fig:eig-cart-modes shows the two modes and this motion. With $\omega_2/\omega_1 = \sqrt{3}$, an irrational number, the motion of C never repeats exactly.

::: figure fig:eig-cart-modes {fig=f3-11-cart-modes width=1 interactive=two-carts}
The carts of @ex:eig-carts. (a) The two mode shapes: in mode 1 the carts move together at \qty{1.01}{Hz}, in mode 2 in opposite step at \qty{1.74}{Hz}. (b) The shifts $x_1$ (ink) and $x_2$ (accent) for start C of @fig:eig-predict, by @eq:eig-start-c, over \qty{5}{s}. Neither cart moves with one frequency.
:::

## Two pendulums and a beat

Hang two equal pendulums of length $L$ and mass $m$ side by side, and join their bobs by a weak spring $k_\mathrm{c}$, as in @fig:eig-pendulums. For small swings gravity pulls each bob back with $-(mg/L)\,x$, like a spring of the constant $mg/L$. So the stiffness matrix has the form of @eq:eig-carts with $mg/L$ in the place of the wall springs:
$$ \mathsf{K} = \begin{pmatrix} mg/L + k_\mathrm{c} & -k_\mathrm{c} \\ -k_\mathrm{c} & mg/L + k_\mathrm{c} \end{pmatrix} , \qquad \omega_1 = \sqrt{\frac{g}{L}} , \qquad \omega_2 = \sqrt{\frac{g}{L} + \frac{2k_\mathrm{c}}{m}} . $$ {#eq:eig-pendulums}
The eigenvectors are again $(1, 1)$ and $(1, -1)$. In mode 1 the spring keeps its length, and the pendulums swing as if it were not there.

::: figure fig:eig-pendulums {fig=f3-11-pendulums width=0.8}
Two pendulums of length $L$ with bobs of mass $m$, joined by a weak spring of constant $k_\mathrm{c}$ (accent). The shifts $x_1$ and $x_2$ of the bobs are measured from rest.
:::

Pull the first bob aside and let go, with the second at rest. This is start C again, so @eq:eig-start-c holds with the new frequencies. When $\omega_1$ and $\omega_2$ are close, the sum of the two cosines is a slow wave times a fast one, as in @eq:cpl-beats:
$$ x_1 = A\cos\Big(\frac{\omega_2 - \omega_1}{2}\,t\Big)\cos\Big(\frac{\omega_1 + \omega_2}{2}\,t\Big) . $$
The swing of the first bob dies away, and the second bob takes it up. Then the swing goes back again. This is a beat. A full beat, from one time that a bob hangs still to the next time that it does, takes $T_\mathrm{b} = 2\pi/(\omega_2 - \omega_1)$, the period of @eq:cpl-beat-period.

::: example ex:eig-beat (The beat of two pendulums)
Two pendulums of length \qty{0.50}{m} with bobs of \qty{0.20}{kg} are joined by a spring of \qty{0.10}{N/m}. Find the beat period, and the time after the release of the first bob until the second bob has all the swing.

*Estimate.* The gravity "spring" of each bob is $mg/L = \qty{3.92}{N/m}$, so the coupling is $\varepsilon = k_\mathrm{c}/(mg/L) = 0.026$ of it. For a weak coupling, $\omega_2 \approx \omega_1(1 + \varepsilon)$, so $\omega_2 - \omega_1 \approx \varepsilon\omega_1$. The beat then lasts about $1/\varepsilon \approx 40$ swings of about \qty{1.4}{s}, near \qty{55}{s}.

*Frequencies.* @eq:eig-pendulums gives $\omega_1 = \sqrt{9.81/0.50} = \qty{4.429}{rad/s}$ and $\omega_2 = \sqrt{19.62 + 1.00} = \qty{4.541}{rad/s}$.

*Beat.* $\omega_2 - \omega_1 = \qty{0.1115}{rad/s}$, so $T_\mathrm{b} = 2\pi/0.1115 = \qty{56.4}{s}$. The second bob has all the swing after half a beat, \qty{28}{s}.

*Check.* The estimate gave about \qty{55}{s}. The two frequencies differ by \qty{2.5}{\%}, so in \qty{28}{s}, about 20 swings, the two modes drift half a cycle apart, and the bobs swap.
:::

@fig:eig-beat shows the two bobs and the energy of each. The total energy stays the same, but it moves from one bob to the other and back.

::: figure fig:eig-beat {fig=f3-11-beat width=1 interactive=beat}
The pendulums of @ex:eig-beat, with the first bob released from \qty{2}{cm} and the second at rest. (a) The shifts $x_1$ (ink) and $x_2$ (accent) over \qty{60}{s}. The slow envelopes (dashed) are $\cos$ and $\sin$ of $(\omega_2 - \omega_1)t/2$. (b) The share of the energy in each bob. At \qty{28}{s} the second bob has all of it.
:::

::: check chk:eig-two-masses
1. Write $\mathsf{M}$ and $\mathsf{K}$ for two carts of \qty{0.50}{kg} joined to the walls by springs of \qty{20}{N/m} and to each other by a spring of \qty{5}{N/m}. Find the two mode frequencies.
2. In @ex:eig-beat the spring is made four times stiffer. Find the new beat period without solving the problem again.
3. Why is the shape $(1, 1)$ a mode of two equal pendulums for any coupling spring?
:::
