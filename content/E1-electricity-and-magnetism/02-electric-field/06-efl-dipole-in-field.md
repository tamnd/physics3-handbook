---
title: A dipole in a field
---

A compass needle turns to the north, but it does not travel there. An electric dipole in a uniform electric field behaves in the same way. It has no net charge, so the field gives it no net force: the force $q\mathbf{E}$ on $+q$ and the force $-q\mathbf{E}$ on $-q$ cancel. But the two forces act at different points, and they turn the dipole.

## The torque

::: derivation der:efl-dipole-torque (The torque on a dipole)
Let $\mathbf{p}$ make the angle $\theta$ with a uniform field $\mathbf{E}$ (@fig:efl-dipole-torque, a). Take the torques about the centre of the dipole. Each charge is at the distance $d/2$ from the centre, and each force has the size $qE$ and the lever arm $(d/2)\sin\theta$. The two torques turn the dipole the same way, so the total [torque]{.idx sub="on a dipole"} has the size
$$ \tau = 2\,qE\,\frac{d}{2}\sin\theta = pE\sin\theta . $$
As a vector, with the cross product of M1, Chapter 8,
$$ \boldsymbol{\tau} = \mathbf{p} \times \mathbf{E} . $$ {#eq:efl-dipole-torque}
:::

::: lean der:efl-dipole-torque
Lean checks this derivation for any real $q$, $d$, $E$ and $\theta$. It shows that $2qE(d/2)\sin\theta = pE\sin\theta$, with $p = qd$. It also uses the cross product of Mathlib on vectors with three components. The charge $q$ at $(d/2)\mathbf{u}$ feels the force $q\mathbf{E}$, and the charge $-q$ at $-(d/2)\mathbf{u}$ feels the force $-q\mathbf{E}$. Lean shows that the total torque of the two is $qd\,\mathbf{u} \times \mathbf{E}$, for any vectors $\mathbf{u}$ and $\mathbf{E}$. With $\mathbf{p} = qd\,\mathbf{u}$, this is @eq:efl-dipole-torque. For $\mathbf{p}$ at the angle $\theta$ to $\mathbf{E}$ in the $xy$ plane, it also shows that $\mathbf{p} \times \mathbf{E}$ has only a $z$ part, $-pE\sin\theta$.
:::

The torque turns $\mathbf{p}$ toward $\mathbf{E}$. It is zero when $\mathbf{p}$ is along $\mathbf{E}$ ($\theta = 0$) and when $\mathbf{p}$ is against $\mathbf{E}$ ($\theta = 180^\circ$), and largest, $pE$, at right angles.

## The energy

To turn the dipole against the torque from $\theta_1$ to $\theta_2$, you do the work $\int_{\theta_1}^{\theta_2} pE\sin\theta\,\mathrm{d}\theta = pE(\cos\theta_1 - \cos\theta_2)$. This work is stored as [potential energy]{.idx sub="of a dipole"}. Choose $U = 0$ at $\theta = 90^\circ$. Then
$$ U = -pE\cos\theta = -\mathbf{p}\cdot\mathbf{E} . $$ {#eq:efl-dipole-energy}
The energy is lowest, $-pE$, with $\mathbf{p}$ along $\mathbf{E}$: this position is stable. It is highest, $+pE$, with $\mathbf{p}$ against $\mathbf{E}$: this position is unstable, like a pencil on its point (@fig:efl-dipole-torque, b). To turn a dipole from the stable position to the unstable one takes the work $2pE$.

::: figure fig:efl-dipole-torque {fig=e1-02-dipole-torque width=0.8}
(a) A dipole at the angle $\theta$ to a uniform field. The forces $q\mathbf{E}$ and $-q\mathbf{E}$ cancel, but they make a torque that turns $\mathbf{p}$ toward $\mathbf{E}$. (b) The energy $U = -pE\cos\theta$, in units of $pE$. It is lowest with $\mathbf{p}$ along $\mathbf{E}$ and highest with $\mathbf{p}$ against $\mathbf{E}$, $2pE$ higher.
:::

::: example ex:efl-water-torque (A water molecule in a field of 100 000 N/C)
<!-- phb:allow U008,U003,N001 1.0e5 N/C is a field, not the pressure atm; T is the room temperature, not a time, and k_B T is an energy that the text gives -->
A water molecule, $p = \qty{6.19e-30}{C m}$, is in a field of $\qty{1.0e5}{N/C}$. Find the largest torque on it and the work to turn it from along the field to against it. Compare the work with the energy $k_B T = \qty{4.1e-21}{J}$ of the random motion of a molecule at room temperature.

<!-- phb:allow U008,N001 1.0e5 N/C is a field, not the pressure atm; p and E have their values in the example statement -->
The largest torque is $pE = 6.19 \times 10^{-30} \times \qty{1.0e5}{N m} = \qty{6.2e-25}{N m}$. The work is $2pE = \qty{1.2e-24}{J}$, which is $3.0 \times 10^{-4}\,k_B T$. Collisions turn the molecules about thousands of times more strongly than the field. So the field lines up the molecules of a glass of water only a little: on average, a small fraction of each dipole points along the field. Even at the breakdown field of air, $\qty{3e6}{N/C}$, the work $2pE$ is less than 1 % of $k_B T$. Chapter 5 shows how this small alignment changes the field inside matter.
:::

## The force in a non-uniform field

In a [non-uniform field]{.idx key="non-uniform field!dipole in"} the two forces on a dipole do not cancel. Take a dipole along a field that gets stronger in one direction, as near the charge $Q$ of @fig:efl-dipole-nonuniform. The end of the dipole nearer to $Q$ is in the stronger field, so its force is larger. If $\mathbf{p}$ is along $\mathbf{E}$, the net force points toward the stronger field. For a dipole along the $z$ axis, the two charges at $z$ and $z + d$ feel $-qE(z)$ and $qE(z + d)$, and for a small $d$
$$ F_z = q\left[E(z + d) - E(z)\right] \approx p\,\frac{\mathrm{d}E}{\mathrm{d}z} . $$ {#eq:efl-dipole-force}

::: figure fig:efl-dipole-nonuniform {fig=e1-02-dipole-nonuniform width=0.8}
A dipole in the field of a positive charge $Q$, with $\mathbf{p}$ along $\mathbf{E}$. The pull $F_-$ on the nearer charge is larger than the push $F_+$ on the farther one, so the net force points toward the stronger field.
:::

A field turns a dipole along itself and then pulls it toward the stronger field. This is why a charged comb picks up bits of paper and bends a thin stream of water: the field first lines up or makes the dipoles, and then pulls them. Near an ion the field is strong and changes fast. A sodium ion $\mathrm{Na}^+$ at \qty{0.50}{nm} from a water molecule makes the field $ke/r^2 = \qty{5.8e9}{N/C}$ there, and the energy $pE = \qty{3.6e-20}{J}$ is about 9 times $k_B T$. Here the field wins over the collisions: in water, each ion holds a shell of molecules turned toward it. This shell is one reason why salt dissolves in water.

A [microwave oven]{.idx} uses the torque. Its field turns back and forth $2.45 \times 10^9$ times each second, and the water dipoles in the food try to follow it. They bump into their neighbours as they turn, and the energy of the field becomes heat. Chapter 13 describes the waves in the oven.

::: check chk:efl-dipole-in-field
1. What is the net force on a dipole in a uniform field? What is the torque when $\mathbf{p}$ is along $\mathbf{E}$?
2. A dipole with $p = \qty{2.0e-12}{C m}$ is at $30^\circ$ to a field of $\qty{5.0e4}{N/C}$. Find the torque and the energy.
3. A neutral piece of paper is attracted to a charged balloon, but not to the middle of a large charged plate. Why?
:::
