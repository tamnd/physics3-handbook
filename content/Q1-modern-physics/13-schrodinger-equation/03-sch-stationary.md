---
title: Stationary states
---

Bohr's atom had stationary states, orbits on which the electron kept its energy and did not radiate (@sec:bhr-bohr-model). He could not say why they were steady. The Schrödinger equation has solutions whose densities do not change at all. This section finds them, and shows how the shape of such a solution follows from the potential energy.

## Separating the time

Let the potential energy depend on the place only. Then the equation has solutions in which the place and the time appear in separate factors.

::: derivation der:sch-separate (A factor for the place and a factor for the time)
Try $\Psi(x, t) = \psi(x)\,f(t)$ in @eq:sch-schrodinger. The time derivative acts only on $f$, and the space derivative only on $\psi$:
$$
i\hbar\,\psi\,\frac{\mathrm{d}f}{\mathrm{d}t} = \left(-\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + U(x)\,\psi\right)f.
$$
Divide both sides by $\psi f$:
$$
i\hbar\,\frac{1}{f}\,\frac{\mathrm{d}f}{\mathrm{d}t} = -\frac{\hbar^2}{2m}\,\frac{1}{\psi}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + U(x).
$$
The left side depends only on $t$, and the right side only on $x$. Hold $x$ fixed and let $t$ run. The right side stays the same, so the left side is a constant. It has the unit of an energy, and we call it $E$. Then $\mathrm{d}f/\mathrm{d}t = -(iE/\hbar)f$, with the solution $f = e^{-iEt/\hbar}$. The right side, multiplied by $\psi$, gives an equation in which only $\psi$ appears.
:::

The place part obeys the **time-independent Schrödinger equation**,
$$
-\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + U(x)\,\psi = E\,\psi,
$$ {#eq:sch-tise}
and the whole solution is
$$
\Psi(x, t) = \psi(x)\,e^{-iEt/\hbar}.
$$ {#eq:sch-stationary}
The time factor turns at the angular frequency $E/\hbar$, as $E = \hbar\omega$ requires, so the constant $E$ is the energy of the state. The plane wave @eq:sch-plane is of this kind, with $\psi = Ae^{ikx}$, $U = 0$ and $E = \hbar^2k^2/(2m)$.

::: theorem thm:sch-stationary (Stationary states) {lean="none: a target of the Lean list of Q1 that is not written yet"}
Let $U$ depend on $x$ only, and let $\psi$ solve @eq:sch-tise with the constant $E$. Then $\Psi = \psi(x)\,e^{-iEt/\hbar}$ solves @eq:sch-schrodinger, and $|\Psi(x, t)|^2 = |\psi(x)|^2$ at every time.
:::

Each half of the proof takes one line. The time derivative gives $i\hbar\,\partial\Psi/\partial t = E\Psi$, and by @eq:sch-tise the right side of @eq:sch-schrodinger is also $E\Psi$. The factor $e^{-iEt/\hbar}$ has the absolute value 1, so it drops out of $|\Psi|^2$.

## Why the density stands still

The factor $e^{-iEt/\hbar}$ turns the value of $\Psi$ at every place by the same angle, at the same rate, and keeps its size. @fig:sch-phase-turn shows the real and the imaginary parts of such a state at three times. Both change, while $|\Psi|^2$ stays the same. So every probability and every mean position computed from it is constant in time.

::: figure fig:sch-phase-turn {fig=q1-13-phase-turn width=1 alt="Three panels side by side, labelled t equals 0, T over 8 and T over 4. Each shows a graph against x from 0 to L. A solid hump is the real part of Psi and a dashed hump the imaginary part; a thin dotted hump on top is the absolute value of Psi. In the first panel the solid hump is full height and the dashed one is flat at zero. In the second both humps are at 0.71 of full height, the dashed one below the axis. In the third the solid one is flat at zero and the dashed one is a full hump below the axis. The dotted hump is the same in all three panels."}
The lowest state of a box, $\Psi = \psi_1(x)\,e^{-iE_1t/\hbar}$, at three times, with $T = h/E_1$. Solid: the real part. Dashed: the imaginary part. Dotted: $|\Psi|$, which is the same at every time. The values at all places turn together in the complex plane, so the shape of $|\Psi|^2$ never changes.
:::

This is Bohr's stationary state in its new form. An electron in such a state has a fixed energy. Its density does not move, so its charge does not swing to and fro, and a classical charge at rest does not radiate either. The equation does not yet say why an atom leaves an excited state. That needs the coupling to light, and Q2 treats it.

The turning itself cannot be seen, because it is the same at every place. Add a constant $U_0$ to the potential energy everywhere. Then @eq:sch-tise has the same solutions $\psi$, and each $E$ grows by $U_0$. Every state turns faster, and no measurement shows a change. Only the differences between energies can be measured. A sum of two stationary states with different energies is not stationary, and Section 4 shows that its density moves.

## An eigenvalue problem

Write the left side of @eq:sch-tise as an operation on $\psi$:
$$
\hat{H}\psi = E\,\psi, \qquad \hat{H} = -\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2}{\mathrm{d}x^2} + U(x).
$$ {#eq:sch-eigen}
The operation $\hat{H}$ is the Hamiltonian, and the hat marks an operation that acts on a function. @eq:sch-eigen has the form $A\mathbf{v} = \lambda\mathbf{v}$ of an eigenvalue problem for a matrix (math3:A1, Chapter 8): $\hat{H}$ acting on $\psi$ gives back $\psi$ times a number. M2 met the same form for the normal modes of coupled oscillators (@sec:cpl-eigenvalues).

For every $E$ the differential equation has solutions. But a solution that describes a particle must obey the conditions of the next part, and it must be normalizable. For a particle that the potential energy holds in a limited region, only certain values of $E$ pass this test. These eigenvalues are the energy levels.

## Reading the shape of the solution

Rewrite @eq:sch-tise as
$$
\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} = \frac{2m}{\hbar^2}\,\bigl(U(x) - E\bigr)\,\psi.
$$ {#eq:sch-curvature}
The second derivative tells how the graph of $\psi$ bends. Where $E > U$, a classical particle could be. There the bending has the sign opposite to $\psi$, so the graph bends back towards the axis and oscillates. Its local wave number is $k = \sqrt{2m(E - U)}/\hbar$. It is larger where the kinetic energy $E - U$ is larger, so the waves are shorter there.

Where $E < U$, a classical particle could never be. There the bending has the same sign as $\psi$, so the graph bends away from the axis. If $U$ is constant there, the solutions are $e^{\kappa x}$ and $e^{-\kappa x}$, with
$$
\kappa = \frac{\sqrt{2m(U - E)}}{\hbar}.
$$ {#eq:sch-kappa}
A solution that is to be normalized must die away, so only the falling exponential survives far inside such a region. @fig:sch-curvature shows both kinds of region in one potential.

::: figure fig:sch-curvature {fig=q1-13-curvature width=1 alt="A graph against the position. A straight line rising to the right is the potential energy U. A horizontal dashed line is the energy E; it crosses U at a point marked turning point, with a dotted vertical line. To the left of that point, labelled E greater than U, a solid wave oscillates; its crests get closer together and smaller towards the far left. To the right, labelled E less than U, the wave makes one last hump that falls smoothly to zero without crossing the axis."}
A stationary state in a potential energy $U$ that rises in a straight line. Left of the turning point the kinetic energy $E - U$ is positive, and $\psi$ oscillates. Farther left the kinetic energy is larger and the waves are shorter. Right of the turning point $E < U$, and $\psi$ bends away from the axis and dies away. A classical particle would turn round at the turning point.
:::

## Conditions at a step and at a wall

At a step, where $U$ jumps by a finite amount, @eq:sch-curvature says that the bending jumps too, but stays finite. Then the slope $\mathrm{d}\psi/\mathrm{d}x$ changes by a finite bending over a vanishing length, so it does not jump. At a step, $\psi$ and $\mathrm{d}\psi/\mathrm{d}x$ are both continuous. The graph has no break and no corner, @fig:sch-step-wall (a).

At a wall that the particle cannot enter, $U$ is infinite. There $\psi$ is zero inside the wall, and since $\psi$ has no break, it is zero at the face of the wall too. The slope may jump at such a wall, so the graph may have a corner there, @fig:sch-step-wall (b). Such a wall is a limit: a step whose height grows without end, with a tail that shrinks to nothing.

::: figure fig:sch-step-wall {fig=q1-13-step-wall width=1 alt="Two panels. Panel a: a step of potential energy, low on the left and high on the right of x equals 0, drawn as a grey area. A solid wave oscillates on the left and joins smoothly, without a corner, a curve that decays to zero on the right inside the step. Panel b: a wall at x equals 0, drawn as a hatched grey block on the right. A solid sine wave on the left reaches zero at the face of the wall with a sloping line, and is zero inside the wall, so the graph has a corner at the face."}
The conditions on $\psi$. (a) An electron with $E = \qty{1}{eV}$ at a step of $\qty{5}{eV}$. Both $\psi$ and its slope are continuous at $x = 0$, and the tail inside the step dies away over about $\qty{0.1}{nm}$. (b) An infinite wall: $\psi = 0$ at the face and inside, and the slope jumps at the face.
:::

These conditions, with the demand that $\psi$ can be normalized, are all that the equation needs besides $U$. They fix the energies of a held particle, as Section 4 shows for the simplest case.

::: example ex:sch-step-tail (The tail under a step)
An electron with the energy $E = \qty{1.0}{eV}$ meets a step of the height $U_0 = \qty{5.0}{eV}$. Find $\kappa$ inside the step, and the depth at which $|\psi|^2$ has fallen to a hundredth of its value at the face.

By @eq:sch-kappa with $U_0 - E = \qty{4.0}{eV} = \qty{6.409e-19}{J}$,
$$
\kappa = \frac{\sqrt{2 \times \qty{9.109e-31}{kg} \times \qty{6.409e-19}{J}}}{\qty{1.0546e-34}{J.s}} = \qty{1.025e10}{m^{-1}},
$$
so $\psi$ falls by the factor $e$ over $1/\kappa = \qty{0.098}{nm}$. The square $|\psi|^2 \propto e^{-2\kappa x}$ falls to a hundredth at $x = \ln 100/(2\kappa) = \qty{0.22}{nm}$. The electron is found inside the step, a little, where a classical particle never goes. Every electron still comes back out, since beyond the tail there is nowhere to go. Section 5 cuts the step off behind, and the tail then leaks out.
:::

::: check chk:sch-stationary
1. A stationary state has the energy $\qty{2.0}{eV}$. How long does the value of $\Psi$ at one place take to turn once?
2. In a region where an electron has the kinetic energy $E - U = \qty{4.0}{eV}$, what is its local wavelength?
3. Can the graph of $\psi$ have a corner at a step of finite height?
:::
