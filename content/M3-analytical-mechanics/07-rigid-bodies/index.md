---
title: Rigid bodies
---

::: figure fig:rgd-opening {fig=m3-07-opening width=1}
(a) A phone and its three axes through the centre: 1 along the long edge, 2 along the short edge, 3 across the screen. (b) The three parts of its angular velocity after a toss about axis 2 at \qty{10}{rad/s}. The wobble about the other two axes is one percent. The spin about axis 2 turns over again and again, though nothing pushes the phone in the air.
:::

Take your phone over a bed and toss it so that it spins about the long edge. It turns calmly about that edge and lands as it left your hand. Spin it about the axis across the screen, like a dish on a table, and it does the same. Now spin it about the short edge, end over end. However carefully you throw it, it turns half over about the long edge while it spins, and lands with the screen the other way up. A tennis racket does the same when you flip it about the axis that lies in the plane of its strings, across the handle.

Nothing pushes the phone while it flies, apart from gravity, which acts at its centre of mass and gives no torque about it. So its angular momentum stays the same. Yet in @fig:rgd-opening (b) the spin about axis 2 changes sign every \qty{1.61}{s}. In between come short bursts of spin about the other two axes. How can the spin flip while the angular momentum stays put? The body turns under it. To see how, we need the link between the angular momentum and the spin of a body that is not symmetric.

M1 showed that the angular momentum of a turning body need not lie along its spin (@sec:l-not-parallel-to-omega). F4 wrote the link as a tensor and found its principal axes (@sec:tns-inertia). This chapter puts the rigid body into the mechanics of this volume. It describes the turning of a body by one vector, the angular velocity. It gets the inertia tensor from the kinetic energy, which is what Lagrange's equations need. It then finds Euler's equations of motion and shows that the spin about the middle axis cannot last.

The chapter uses the six degrees of freedom of a rigid body (@sec:cns-degrees-of-freedom). From M1 it uses the moments of inertia and the axis theorems (@sec:moment-of-inertia, @sec:axis-theorems). It also uses the turning frames of M1 (@sec:rotating-frames) and the eigenvalues of symmetric matrices (@sec:eig-symmetric).

## Goals

After this chapter you can:

- describe how a rigid body moves by its angular velocity, and find the velocity of each point from $\mathbf{v} = \mathbf{v}_C + \boldsymbol\omega\times(\mathbf{r} - \mathbf{r}_C)$;
- write the inertia tensor of a body from its kinetic energy, and see why $\mathbf{L}$ and $\boldsymbol\omega$ point in different directions;
- find the principal axes and moments of a body, also about a point other than its centre of mass;
- split the kinetic energy of a body into $\tfrac12Mv_\mathrm{cm}^2 + \tfrac12\boldsymbol\omega\cdot\mathsf{I}\boldsymbol\omega$, and draw the paths that $\mathbf{L}$ can take in the body;
- derive Euler's equations, and prove that the spin about the middle axis is unstable;
- describe the free symmetric top and the free wobble of the Earth;
- toss a phone, record its spin with the gyroscope, and compare the flips with Euler's equations.

## Are you ready?

This chapter uses the cross product, the moment of inertia, and the eigenvalues of a symmetric matrix. Try the questions. If an answer is wrong, reread @sec:moment-of-inertia, @sec:axis-theorems, @sec:tns-inertia or @sec:eig-symmetric.

::: check chk:rgd-ready
1. Find $\boldsymbol\omega\times\mathbf{r}$ for $\boldsymbol\omega = (0, 0, 3)$ and $\mathbf{r} = (2, 1, 5)$. Which part of $\mathbf{r}$ does not count?
2. A uniform rod of mass $m$ and length $l$ turns about an axis through its centre at right angles to it. Give its moment of inertia, and then the moment about a parallel axis through one end.
3. A disc of mass $M$ and radius $R$ has $I = \tfrac12MR^2$ about its axis. Use the perpendicular-axis theorem to find its moment about a diameter.
4. Find the eigenvalues and eigenvectors of the matrix with rows $(5, 2)$ and $(2, 2)$. Check that the eigenvectors are at right angles.
5. A wheel of mass $M$ and radius $R$, with $I_\mathrm{cm} = \tfrac12MR^2$, rolls without slipping at speed $v$. Give its kinetic energy.
:::

## Predict

::: figure fig:rgd-predict {fig=m3-07-predict width=0.78}
A hardback book held shut by a rubber band. Its three axes through the centre run along the spine, across the cover and through the pages. You give it the same angular momentum about each axis in turn.
:::

Before you read on, look at @fig:rgd-predict. A book is a box like the phone, but thicker, and its three moments of inertia differ widely. Toss it three times with the same angular momentum, once about each axis. Which of the three spins carries the most kinetic energy, and which the least? Is the spin with the most energy also the fastest one? Write down your guess and a reason. @sec:rgd-kinetic-energy answers it.
