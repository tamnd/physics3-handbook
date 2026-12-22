---
title: Coupled oscillators in nature
---

The air that you breathe out is full of coupled oscillators. In each molecule of carbon dioxide two bonds join three atoms, and each bond stretches like a small spring. Two parts that can vibrate and push on each other are enough, and we find them in machines and circuits as well. In this section we treat four cases with the method of @sec:cpl-eigenvalues. They are a molecule, a spring that twists, a double pendulum and two oscillators with different frequencies. A fifth case is electrical. An [LC circuit]{.idx} is an oscillator (@sec:lac-lc), and two LC circuits that share a capacitor, or whose coils have a mutual inductance (@def:lac-mutual), have two normal modes and show beats, with the same equations.

## The carbon dioxide molecule

A molecule of [carbon dioxide]{.idx}, $\mathrm{CO_2}$, is straight: a carbon atom between two oxygen atoms, O=C=O. Each bond acts as a spring for small stretches (M1 Chapter 6). @fig:cpl-co2 shows the two motions along the axis of the molecule that leave its centre of mass at rest.

::: model mod:cpl-co2 (The stretch modes of carbon dioxide)
Three atoms on a line, with the masses $m_\mathrm{O}$, $m_\mathrm{C}$ and $m_\mathrm{O}$, are joined by two springs of constant $k$. The assumptions are:

- the atoms move only along the axis of the molecule, and the bending motions are not part of the model;
- each bond acts as a spring that obeys Hooke's law, and the two oxygen atoms do not push on each other directly;
- the motion obeys Newton's laws; for an oscillator that obeys Hooke's law, quantum physics gives the same frequencies (Q1 Modern Physics).
:::

In the *[symmetric stretch]{.idx}*, the two oxygen atoms move in opposite directions by the same distance. By symmetry the carbon atom stays at rest, and each oxygen atom oscillates on one spring with a fixed end, with $\omega_\mathrm{s} = \sqrt{k/m_\mathrm{O}}$. In the *[antisymmetric stretch]{.idx}*, the two oxygen atoms move by $x_\mathrm{O}$ the same way, and the carbon atom moves the other way by $x_\mathrm{C}$. The centre of mass stays at rest, so $2m_\mathrm{O}x_\mathrm{O} + m_\mathrm{C}x_\mathrm{C} = 0$. Each spring changes its length by $x_\mathrm{O} - x_\mathrm{C} = x_\mathrm{O}(1 + 2m_\mathrm{O}/m_\mathrm{C})$, and so
$$ \omega_\mathrm{s} = \sqrt{\frac{k}{m_\mathrm{O}}}, \qquad \omega_\mathrm{a} = \omega_\mathrm{s}\sqrt{1 + \frac{2m_\mathrm{O}}{m_\mathrm{C}}}. $$ {#eq:cpl-co2}

::: figure fig:cpl-co2 {fig=m2-04-co2 width=1}
The two stretch modes of the $\mathrm{CO_2}$ molecule. (a) The symmetric stretch: the oxygen atoms move in opposite directions, and the carbon atom stays at rest. (b) The antisymmetric stretch: the oxygen atoms move together, and the carbon atom moves the other way, so that the centre of mass stays at rest. The arrows are not to scale with the atoms.
:::

::: example ex:cpl-co2 (The stretch frequencies of carbon dioxide)
The measured stretch frequencies of $\mathrm{CO_2}$ are given as [wave numbers]{.idx key="wave number!in spectroscopy"} in tables of spectra: $\tilde\nu_\mathrm{s} = \qty{1333}{cm^-1}$ and $\tilde\nu_\mathrm{a} = \qty{2349}{cm^-1}$ [@shimanouchi1972]. A wave number $\tilde\nu$ gives the frequency $f = c\tilde\nu$. Find the ratio of the frequencies from the masses $m_\mathrm{O} = \qty{16.0}{u}$ and $m_\mathrm{C} = \qty{12.0}{u}$, and compare it with the measured ratio. Then find $k$ from the symmetric stretch.

@eq:cpl-co2 gives $\omega_\mathrm{a}/\omega_\mathrm{s} = \sqrt{1 + 2m_\mathrm{O}/m_\mathrm{C}} = 1.915$. The measured ratio is $2349/1333 = 1.762$, so the model is \qty{9}{\%} high. The symmetric stretch has $f_\mathrm{s} = \const{c}\tilde\nu_\mathrm{s} = \qty{40.0}{THz}$, so $k = m_\mathrm{O}(2\pi f_\mathrm{s})^2 = \qty{1.68e3}{N/m}$. With this $k$ the model predicts $f_\mathrm{a} = 1.915 f_\mathrm{s} = \qty{76.5}{THz}$, and the measured value is \qty{70.4}{THz}.
:::

The ratio from the masses only comes within \qty{9}{\%}. The rest of the gap has two causes. The two bonds push on each other through the electrons of the carbon atom, so the real stiffness matrix has a small direct coupling between the oxygen atoms, which the model leaves out. And the symmetric stretch has almost the same frequency as twice the frequency of the [bending mode]{.idx}, \qty{667}{cm^-1}. The two motions mix, and the table gives the mean of two lines near \qty{1285}{cm^-1} and \qty{1388}{cm^-1} [@shimanouchi1972]. The antisymmetric stretch moves the charges of the molecule back and forth along its axis, so it absorbs infrared light, at the wavelength $1/\tilde\nu_\mathrm{a} = \qty{4.26}{\mu m}$. The symmetric stretch does not change the electric dipole moment of the molecule, so it does not absorb infrared light.

## The Wilberforce pendulum

A mass hangs on a long [coil spring]{.idx key="spring!coil"}, and it can move in two ways: up and down, and turning about the axis of the spring. When a coil spring stretches, it also twists a little, and when it twists, it also stretches a little. So the two motions are coupled. [Wilberforce]{.idx key="Wilberforce, Lionel R."} studied this in 1894 [@wilberforce1894]. He added small adjustable masses on arms to the bob, to tune the frequency of the turning motion to the frequency of the bouncing. When the two are equal, a bob that starts bouncing stops after some seconds and turns instead, and then it starts bouncing again (@fig:cpl-wilberforce). These are beats between the two modes, each of which is a mix of bouncing and turning.

::: figure fig:cpl-wilberforce {fig=m2-04-wilberforce width=1}
The Wilberforce pendulum. (a) A bob with two arms and adjustable nuts hangs on a coil spring. It can bounce, with the displacement $z$, and turn, with the angle $\theta$. (b) When the two frequencies are tuned to be equal, the bounce and the turn take the motion in turns. Each trace is drawn on its own scale.
:::

## The double pendulum for small angles

Hang a bob of mass $m$ on a thread of length $L$, and a second bob of the same mass on a second thread of the same length from the first bob (@fig:cpl-double-pendulum). For small swings, the bobs move almost horizontally, by $x_1$ and $x_2$. The upper thread holds both bobs, so its tension is $2mg$. The lower thread holds one bob, so its tension is $mg$.

::: derivation der:cpl-double-pendulum (The modes of the double pendulum)
A thread with tension $F_\mathrm{T}$ that is tilted by the small angle $\Delta x/L$ pulls sideways with the force $F_\mathrm{T}\Delta x/L$. On bob 1, the upper thread pulls with $-2mg\,x_1/L$, and the lower thread with $mg(x_2 - x_1)/L$. On bob 2, the lower thread pulls with $-mg(x_2 - x_1)/L$. So $\mathsf{M} = m\mathsf{I}$ and
$$ \mathsf{K} = \frac{mg}{L}\begin{pmatrix} 3 & -1 \\ -1 & 1 \end{pmatrix}. $$
With $\lambda = \omega^2 L/g$, @eq:cpl-det reads $(3 - \lambda)(1 - \lambda) - 1 = \lambda^2 - 4\lambda + 2 = 0$, so $\lambda = 2 \mp \sqrt2$. The second row of @eq:cpl-eigen gives $a_2/a_1 = 1/(1 - \lambda)$. So
$$ \omega_1 = \sqrt{(2 - \sqrt2)\,\frac{g}{L}} = 0.765\,\omega_0, \quad \frac{a_2}{a_1} = 1 + \sqrt2; \qquad \omega_2 = \sqrt{(2 + \sqrt2)\,\frac{g}{L}} = 1.848\,\omega_0, \quad \frac{a_2}{a_1} = 1 - \sqrt2 , $$ {#eq:cpl-double-pendulum}
where $\omega_0 = \sqrt{g/L}$.
:::

In the slow mode the two bobs swing the same way, and the lower bob moves 2.41 times as far as the upper one. In the fast mode they swing in opposite directions, and the lower bob moves 0.41 times as far. The two threads then bend at the upper bob in a zigzag. A [double pendulum]{.idx} started at a large angle does not move as a sum of these modes. Its motion is [chaotic]{.idx key="chaos"}, and M4 Nonlinear Dynamics and Chaos studies it.

::: figure fig:cpl-double-pendulum {fig=m2-04-double-pendulum width=1}
The double pendulum for small angles. (a) The slow mode: the bobs swing the same way, with $x_2/x_1 = 2.41$. (b) The fast mode: they swing in opposite directions, with $x_2/x_1 = -0.41$. The sideways displacements are drawn larger than the small angles of the model.
:::

::: check chk:cpl-double-pendulum
A double pendulum has two threads of \qty{0.50}{m}. Find the periods of its two modes, and compare them with the period of one pendulum of \qty{0.50}{m}.
:::

## Weak coupling and avoided crossing

The bottles of the opening hang on threads of the same length. What changes when the two oscillators differ? Let two blocks of the same mass $m$ have the angular frequencies $\Omega_\mathrm{a}$ and $\Omega_\mathrm{b}$ when the other block is held at rest, so that $\Omega_\mathrm{a}^2 = (k_1 + k_\mathrm{c})/m$ and $\Omega_\mathrm{b}^2 = (k_2 + k_\mathrm{c})/m$. Write the coupling frequency $\Omega_\mathrm{c}$, with $\Omega_\mathrm{c}^2 = k_\mathrm{c}/m$. Then @eq:cpl-det reads $(\Omega_\mathrm{a}^2 - \omega^2)(\Omega_\mathrm{b}^2 - \omega^2) - \Omega_\mathrm{c}^4 = 0$, and its two roots are
$$ \omega_\pm^2 = \frac{\Omega_\mathrm{a}^2 + \Omega_\mathrm{b}^2}{2} \pm \sqrt{\Big(\frac{\Omega_\mathrm{a}^2 - \Omega_\mathrm{b}^2}{2}\Big)^2 + \Omega_\mathrm{c}^4} . $$ {#eq:cpl-avoided}

Now tune oscillator b through oscillator a, for example by moving a small mass along a pendulum. With no coupling, $\Omega_\mathrm{c} = 0$, and the two frequencies are $\Omega_\mathrm{a}$ and $\Omega_\mathrm{b}$: two straight lines that cross where $\Omega_\mathrm{b} = \Omega_\mathrm{a}$. With a coupling, the square root in @eq:cpl-avoided is never smaller than $\Omega_\mathrm{c}^2$. So the two normal frequencies never become equal, and the gap between $\omega_+^2$ and $\omega_-^2$ is smallest, $2\Omega_\mathrm{c}^2$, at the place of the crossing. The two curves come close and turn away from each other. This is an **avoided crossing** (@fig:cpl-avoided-crossing).

::: figure fig:cpl-avoided-crossing {fig=m2-04-avoided-crossing width=1 interactive=cpl-avoided-crossing}
The normal frequencies $\omega_+$ and $\omega_-$ of two coupled oscillators against the tuning $\Omega_\mathrm{b}/\Omega_\mathrm{a}$, for $\Omega_\mathrm{c}^2 = 0.02\,\Omega_\mathrm{a}^2$. The dashed lines are the frequencies with no coupling, which cross. The small drawings show the shape of each mode far from the crossing and at it.
:::

Far from the crossing, each mode is almost the motion of one oscillator, and the other oscillator hardly moves. Start oscillator a there, and only a small part of its energy passes to b. At the crossing, each mode is shared equally, as in @sec:cpl-normal-modes, and all the energy passes. So a weak coupling matters only between oscillators with close frequencies. This is why the bottles of the opening must hang on threads of the same length. Chapter 3 met the same rule for a driven oscillator: a drive far from the natural frequency gives a small response. In quantum physics, the [energy levels]{.idx key="energy level"} of two coupled states show the same avoided crossing.
