---
title: Work and potential energy
---

Lift a book from the floor to a shelf. Gravity does the same work on the book whether you lift it straight up or carry it round the room first. In M1, Chapter 6, this fact gave gravity a potential energy, $mgh$, and a law of conservation of energy. The electric force between charges at rest falls as $1/r^2$, as gravity does. In this section we show that it has the same property, and we find its potential energy.

## The work near a point charge

A charge $Q$ is fixed at the origin. A small charge $q$ moves from a point $A$ to a point $B$ along some path. The force on $q$ is $\mathbf{F} = kqQ\,\hat{\mathbf{r}}/r^2$, where $\hat{\mathbf{r}}$ is the unit vector from $Q$ toward $q$. What is the work of this force on $q$?

::: derivation der:pot-path-independence (The work of the force of a point charge)
Cut the path into small steps $\mathrm{d}\mathbf{l}$. On one step the force does the work
$$ \mathrm{d}W = \mathbf{F}\cdot\mathrm{d}\mathbf{l} = \frac{kqQ}{r^2}\,\hat{\mathbf{r}}\cdot\mathrm{d}\mathbf{l} . $$
The product $\hat{\mathbf{r}}\cdot\mathrm{d}\mathbf{l}$ is the part of the step along the line from $Q$, which is the change $\mathrm{d}r$ of the distance from $Q$. A step across that line, on a circle round $Q$, does not change $r$, and the force does no work on it. So $\mathrm{d}W = kqQ\,\mathrm{d}r/r^2$. Add the steps from $r_A$, the distance of $A$ from $Q$, to $r_B$:
$$ W_{AB} = \int_{r_A}^{r_B} \frac{kqQ}{r^2}\,\mathrm{d}r = kqQ\left[-\frac{1}{r}\right]_{r_A}^{r_B} = kqQ\left(\frac{1}{r_A} - \frac{1}{r_B}\right) . $$ {#eq:pot-work-point}
Only the two distances $r_A$ and $r_B$ are in the result. The shape of the path is not.
:::

::: lean der:pot-path-independence
Lean checks the integral of this derivation for $r_A > 0$ and $r_B > 0$. With the integral of Mathlib, it shows @eq:pot-work-point: the integral of $kqQ/r^2$ from $r_A$ to $r_B$ is $kqQ(1/r_A - 1/r_B)$. The step from $\hat{\mathbf{r}}\cdot\mathrm{d}\mathbf{l}$ to $\mathrm{d}r$ is not in Lean.
:::

@fig:pot-paths shows why. Any path is close to a staircase of small radial steps and small steps along circles round $Q$. The steps along circles do no work. The radial steps of two different paths between $A$ and $B$ cover the same distances from $Q$, so they do the same work.

::: figure fig:pot-paths {fig=e1-04-paths width=1}
Two paths from $A$ to $B$ near a fixed charge $Q$. (a) A straight path and a long detour. (b) The detour as a staircase of radial steps and steps along circles round $Q$ (dashed). The force does no work on the steps along circles, and the radial steps add up to the same change of $r$ on both paths.
:::

## Many charges and closed loops

Now let $q$ move near many fixed charges $Q_1$, $Q_2$, and so on. By superposition (@law:chg-superposition) the force on $q$ is the sum of the forces of the single charges, so the work is the sum of their works. Each work depends only on the ends of the path, so the sum does too. A body with a continuous charge is a limit of many small charges, and the same holds for it. So for all charges at rest, the work of the electric force on a charge that moves from $A$ to $B$ does not depend on the path.

Go from $A$ to $B$ along one path and back to $A$ along another. The work on the way back is minus the work on the way out, so the total work round the closed loop is zero. With $\mathbf{F} = q\mathbf{E}$, the electric field of Chapter 2, and after division by $q$,
$$ \oint \mathbf{E}\cdot\mathrm{d}\mathbf{l} = 0 \quad \text{for every closed loop.} $$ {#eq:pot-loop}
A force whose work round every closed loop is zero is a conservative force (M1, Chapter 6). Gravity and the force of a spring are conservative; friction is not. So the electric force of charges at rest is conservative too.

@eq:pot-loop has a local form. By [Stokes's theorem]{.idx key="Stokes' theorem"} (math3:N2, Chapter 15), the integral of $\mathbf{E}$ round a small loop equals the component of the curl $\nabla\times\mathbf{E}$ along the normal of the loop, times the area of the loop. Since the integral is zero for every small loop in every direction,
$$ \nabla\times\mathbf{E} = \mathbf{0} . $$ {#eq:pot-curl}
A field with zero curl has no whirls: its field lines never close on themselves. The lines of Chapter 2 start on positive charges and end on negative ones, as this says. Chapter 10 shows that a changing magnetic field makes an electric field whose lines do close. Then @eq:pot-loop fails, and the work per unit charge round a loop is the voltage of a generator. In this chapter all charges are at rest.

## The potential energy of two charges

Because the work does not depend on the path, we can define a potential energy $U$, as in M1. The work of the force from $A$ to $B$ equals the decrease of the potential energy, $W_{AB} = U_A - U_B$. Compare this with @eq:pot-work-point: $U = kqQ/r$, plus any constant. We choose the constant so that $U = 0$ when the charges are far apart. For two point charges $q_1$ and $q_2$ at the distance $r$,
$$ U = \frac{k q_1 q_2}{r} . $$ {#eq:pot-pair-energy}
This is the **electric potential energy** of the pair: the work that the electric force does when the two charges move from the distance $r$ to infinitely far apart. It belongs to the pair, not to one of the charges.

The sign tells the story, @fig:pot-pair-energy. For like charges $U > 0$, and $U$ grows as they come closer: you must push them together, and they give the energy back when they fly apart. For unlike charges $U < 0$, and $U$ falls as they come closer: they pull each other in, and you must do work to separate them. A pair with $U < 0$ and too little kinetic energy to escape is bound. A hydrogen atom is such a pair.

::: figure fig:pot-pair-energy {fig=e1-04-pair-energy width=0.8}
The potential energy of two charges against their distance $r$, in units of $k|q_1 q_2|/r_0$, where $r_0$ is a reference distance. Like charges (solid) have $U > 0$, and the curve falls as they move apart: the force pushes them apart. Unlike charges (dashed) have $U < 0$, and the curve rises toward zero: the force pulls them together. The force is minus the slope of the curve.
:::

The force is minus the slope of $U$, as for any conservative force in one dimension: $F_r = -\mathrm{d}U/\mathrm{d}r = kq_1q_2/r^2$, which is Coulomb's law. A positive $F_r$ pushes the charges apart.

::: example ex:pot-bead-work (Moving a bead near a charged ball)
A small ball with $Q = \qty{50}{nC}$ is fixed on an insulating stand. You carry a bead with $q = \qty{2.0}{nC}$ slowly from $\qty{0.30}{m}$ to $\qty{0.10}{m}$ from the centre of the ball. How much work does the electric force do on the bead, and how much work do you do?

By @eq:pot-work-point the electric force does the work
$$ W = kqQ\left(\frac{1}{r_A} - \frac{1}{r_B}\right) = \qty{8.99e9}{N m^2/C^2} \times \qty{2.0e-9}{C} \times \qty{5.0e-8}{C} \times \left(\frac{1}{\qty{0.30}{m}} - \frac{1}{\qty{0.10}{m}}\right) = \qty{-6.0e-6}{J} $$
on the bead. It is negative because the force points away from the ball and the bead moves toward it. You move the bead slowly, so its kinetic energy stays almost zero, and the total work on it is zero. Your hand does $\qty{6.0}{\mu J}$ of positive work on the bead. The potential energy of the pair grows by $\qty{6.0}{\mu J}$, from $\qty{3.0}{\mu J}$ to $\qty{9.0}{\mu J}$. @fig:pot-bead-work shows the forces, the works and the energies. The path does not matter: the result is the same if you carry the bead round the ball first.
:::

::: figure fig:pot-bead-work {fig=e1-04-bead-work width=1}
The bead of @ex:pot-bead-work. (a) The bead moves slowly from $A$, $\qty{0.30}{m}$ from the ball, to $B$, $\qty{0.10}{m}$ from it. The electric force $\mathbf{F}_E$ points away from the ball and the hand pushes with an equal force toward it. (b) The electric force does $\qty{-6.0}{\mu J}$ of work and the hand $\qty{+6.0}{\mu J}$. The work of the hand goes into the potential energy of the pair, which grows from $\qty{3.0}{\mu J}$ to $\qty{9.0}{\mu J}$.
:::

::: example ex:pot-two-protons (Two protons in a nucleus)
In a nucleus two protons are about $\qty{2.0}{fm}$ apart ($\qty{1}{fm} = \qty{1e-15}{m}$). What is their electric potential energy? If nothing else held them, how fast would they fly apart?

With $e = \const[4]{e}$,
$$ U = \frac{ke^2}{r} = \frac{\qty{8.99e9}{N m^2/C^2} \times (\const[4]{e})^2}{\qty{2.0e-15}{m}} = \qty{1.15e-13}{J} . $$
For two water molecules in contact the energy of the bond between them is near $\qty{4e-20}{J}$. The energy of the two protons is more than a million times larger. The [strong nuclear force]{.idx}, which pulls the protons together at these distances, must be stronger still.

If the protons were released, the energy would become kinetic energy. By symmetry each proton gets half, $\qty{5.75e-14}{J}$, and far apart each has the speed
$$ v = \sqrt{\frac{2 \times \qty{5.75e-14}{J}}{\const[4]{m_p}}} = \qty{8.3e6}{m/s} , $$
about 3 % of the speed of light, so Newton's mechanics is good enough.
:::

The gravitational potential energy of the two protons is $-Gm_\mathrm{p}^2/r = \qty{-9.3e-50}{J}$, smaller by a factor of $10^{36}$, as in @ex:chg-electric-gravity.

::: check chk:pot-work
1. A charge moves once round a circle centred on a fixed point charge. What work does the electric force do on it?
2. Two electrons are $\qty{1.0}{nm}$ apart. Is their potential energy positive or negative? Does it grow or fall when they move apart?
3. A proton and an electron are $\qty{0.10}{nm}$ apart. Find their potential energy in joules.
:::
