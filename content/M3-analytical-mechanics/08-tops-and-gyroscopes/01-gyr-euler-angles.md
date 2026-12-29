---
title: Euler angles
---

How many numbers fix the way a top is turned? Its tip stays at one point, so it has three degrees of freedom (@sec:cns-degrees-of-freedom). A rotation matrix has nine entries, but they obey six conditions, and three numbers are left. For a top the natural three are the tilt of its axis, the turn of its axis round the vertical, and the turn about its own axis. This section builds them, writes the angular velocity in them, and finds the one place where they fail.

## Three turns

Start with the body axes along the room axes $x$, $y$ and $z$, and turn the body three times (@fig:gyr-turns). First turn it by $\phi$ about $z$: the axis $x$ goes to a new line $n$ in the floor, and $y$ goes to $y'$. Next turn it by $\theta$ about $n$, which tips the axis $z$ over to $\mathbf{e}_3$ and takes $y'$ to $y''$. Last, turn it by $\psi$ about $\mathbf{e}_3$, so that $n$ goes to $\mathbf{e}_1$ and $y''$ to $\mathbf{e}_2$. The line $n$ lies in the floor and in the plane of $\mathbf{e}_1$ and $\mathbf{e}_2$, and it is called the line of nodes. The three angles $\phi$, $\theta$ and $\psi$ are the **Euler angles** of the body.

::: figure fig:gyr-turns {fig=m3-08-turns width=1}
The three turns of the Euler angles. Grey axes show the body before each turn and black axes after it. (a) A turn by $\phi$ about $z$ takes $x$ to the line of nodes $n$. (b) A turn by $\theta$ about $n$ tips $z$ over to $\mathbf{e}_3$. (c) A turn by $\psi$ about $\mathbf{e}_3$ takes $n$ to $\mathbf{e}_1$.
:::

Each turn after the first is about an axis that the earlier turns have moved. A turn about a moved axis is the old turn seen in the moved frame, $\mathsf{A}\,\mathsf{R}_x(\theta)\,\mathsf{A}^\mathsf{T}$ with $\mathsf{A} = \mathsf{R}_z(\phi)$. Multiply it onto $\mathsf{A}$, and the factor $\mathsf{A}^\mathsf{T}\mathsf{A}$ drops out, so the matrices stand in the order of the turns (math3:A2),

$$ \mathsf{R} = \mathsf{R}_z(\phi)\,\mathsf{R}_x(\theta)\,\mathsf{R}_z(\psi) . $$ {#eq:gyr-euler-matrix}

Here $\mathsf{R}_z(\alpha)$ turns by $\alpha$ counterclockwise about $z$, seen from the tip of the axis, and $\mathsf{R}_x$ does the same about $x$. The columns of $\mathsf{R}$ are the body axes in room components, and the third column is the axis of the top,

$$ \mathbf{e}_3 = (\sin\theta\sin\phi,\ -\sin\theta\cos\phi,\ \cos\theta) , \qquad \mathbf{n} = (\cos\phi,\ \sin\phi,\ 0) . $$ {#eq:gyr-axis}

The angle $\theta$ runs from $0$ to $\pi$, while $\phi$ and $\psi$ run round from $0$ to $2\pi$. Books differ in the choice of the second axis. Goldstein uses $z$, $x$, $z$ as here [@goldstein2002classical], quantum mechanics often uses $z$, $y$, $z$, and pilots use three different axes, yaw, pitch and roll. The physics is the same in each.

## The angles of a top

What does each angle mean for a top on a table? Put the tip at the origin, $z$ straight up and $\mathbf{e}_3$ along the spindle (@fig:gyr-angles). Then $\theta$ is the tilt of the axis from the vertical. The line of nodes is the level line through the tip at right angles to the axis, and $\phi$ gives its direction. The axis leans toward the direction $\phi - 90^\circ$, as @eq:gyr-axis shows. The angle $\psi$ is the turn of the top about its own axis, read from $n$ to a mark $\mathbf{e}_1$ on the disc.

::: figure fig:gyr-angles {fig=m3-08-angles width=1}
The Euler angles on a top with its tip at $O$. (a) The axis $\mathbf{e}_3$ leans from $z$ by $\theta$. The line of nodes $n$ lies in the floor at the angle $\phi$ from $x$. A mark $\mathbf{e}_1$ on the disc sits at the angle $\psi$ from the direction of $n$. (b) The three rates add, head to tail, to the angular velocity $\boldsymbol\omega$.
:::

The three kinds of motion of M1 now have names. A change of $\phi$ carries the axis round the vertical, and it is the precession. A change of $\theta$ is the nod of the axis, the nutation, and a change of $\psi$ is the spin.

## The angular velocity

The rate of each angle is a turn about its own axis: $\dot\phi$ turns the body about $z$, $\dot\theta$ about $n$, and $\dot\psi$ about $\mathbf{e}_3$. Angular velocities add (@sec:rgd-angular-velocity), so

$$ \boldsymbol\omega = \dot\phi\,\hat{\mathbf{z}} + \dot\theta\,\mathbf{n} + \dot\psi\,\mathbf{e}_3 . $$ {#eq:gyr-omega-sum}

The three axes are not at right angles, since $z$ and $\mathbf{e}_3$ meet at the angle $\theta$. For the kinetic energy we want $\boldsymbol\omega$ in the body axes, where the moments are constant. The components of $\hat{\mathbf{z}}$ in the body are the third row of $\mathsf{R}$, $(\sin\theta\sin\psi, \sin\theta\cos\psi, \cos\theta)$. The line of nodes is $\mathbf{n} = \cos\psi\,\mathbf{e}_1 - \sin\psi\,\mathbf{e}_2$, since the last turn took it to $\mathbf{e}_1$. Put both into @eq:gyr-omega-sum:

$$ \begin{aligned} \omega_1 &= \dot\phi\sin\theta\sin\psi + \dot\theta\cos\psi , \\ \omega_2 &= \dot\phi\sin\theta\cos\psi - \dot\theta\sin\psi , \\ \omega_3 &= \dot\phi\cos\theta + \dot\psi . \end{aligned} $$ {#eq:gyr-omega}

For a symmetric top only two sums matter, and the part across the axis has

$$ \omega_1^2 + \omega_2^2 = \dot\theta^2 + \dot\phi^2\sin^2\theta , $$ {#eq:gyr-omega-across}

with no $\psi$ left in it, and its two terms are the nod and the swing of the axis round the vertical. The part along the axis, $\omega_3$, is the spin plus the share of the precession along the axis.

::: example ex:gyr-omega (The angular velocity of a precessing top)
*Problem.* The top of this chapter spins with $\omega_3 = \qty{628.3}{rad/s}$, which is 100 turns a second. Its axis stays at $30^\circ$ and goes round the vertical at $\dot\phi = \qty{1.044}{rad/s}$. Find $\dot\psi$, the size of $\boldsymbol\omega$, and the angle between $\boldsymbol\omega$ and the axis.

*Estimate.* The precession is six hundred times slower than the spin, so $\dot\psi$ should be close to $\omega_3$ and $\boldsymbol\omega$ close to the axis.

*Solution.* With $\dot\theta = 0$, @eq:gyr-omega gives $\dot\psi = \omega_3 - \dot\phi\cos\theta = 628.32 - 0.90 = \qty{627.41}{rad/s}$. The part across the axis is $\dot\phi\sin\theta = \qty{0.522}{rad/s}$, by @eq:gyr-omega-across. So
$$ \lvert\boldsymbol\omega\rvert = \sqrt{628.32^2 + 0.522^2}\ \unit{rad/s} = \qty{628.32}{rad/s} , \qquad \tan\theta_\omega = \frac{0.522}{628.32} , \quad \theta_\omega = 0.0476^\circ . $$
The angular velocity points along the spindle to within a twentieth of a degree.

*Check.* Use room axes instead, with the axis leaning toward $y$. @eq:gyr-omega-sum gives a vertical part $\dot\phi + \dot\psi\cos\theta = 1.04 + 543.36 = \qty{544.40}{rad/s}$ and a level part $\dot\psi\sin\theta = \qty{313.71}{rad/s}$. Their squares add to $628.32^2$, as before.
:::

## Gimbal lock

Can every angular velocity be made from the three rates? @eq:gyr-omega is a linear map from $(\dot\phi, \dot\theta, \dot\psi)$ to $(\omega_1, \omega_2, \omega_3)$. Its matrix has the determinant

$$ \det\begin{pmatrix} \sin\theta\sin\psi & \cos\psi & 0 \\ \sin\theta\cos\psi & -\sin\psi & 0 \\ \cos\theta & 0 & 1 \end{pmatrix} = -\sin\theta . $$ {#eq:gyr-gimbal-det}

It vanishes at $\theta = 0$ and $\theta = \pi$, where $\mathbf{e}_3$ lies along $z$ and the first and last turns are about the same line. Only $\phi + \psi$ counts there, and one angle is lost. At $\theta = 0$, @eq:gyr-omega gives $\omega_1 = \dot\theta\cos\psi$ and $\omega_2 = -\dot\theta\sin\psi$, so the body can turn about $n$ but not about the level line at right angles to $n$. To turn that way, $\phi$ would have to jump at once to a new value.

A gyroscope in a gimbal mount makes the angles real (@fig:gyr-gimbal). The outer ring turns about $z$ through $\phi$, and the inner ring turns in it about $n$ through $\theta$. The rotor spins in the inner ring about $\mathbf{e}_3$ through $\psi$. When the rotor axis lines up with the axis of the outer ring, the two rings lie in one plane. The mount has then lost a direction in which it can turn freely. This is called gimbal lock, and navigation platforms built on three gimbals must keep away from it. Modern systems store the turn as a matrix or as four numbers called a quaternion, which never lock.

::: figure fig:gyr-gimbal {fig=m3-08-gimbal width=1}
A rotor in a gimbal mount. The outer ring turns about $z$, the inner ring about $n$, and the rotor about $\mathbf{e}_3$. (a) At $\theta = 50^\circ$ the three axes point three ways. (b) At $\theta = 0$ the rotor axis lies along $z$ and the two rings share one plane. No ring can turn about the level line across $n$.
:::

For a top the lock sits at the upright position, the sleeping top. Nothing is wrong with the motion there, since only the coordinates fail, as polar coordinates do at the origin. For this reason the equations in $\theta$ need care near $\theta = 0$.

::: check chk:gyr-euler-angles
1. A body is turned by $90^\circ$ about the room axis $x$. Give its Euler angles.
2. A top sleeps upright and spins at the rate $\Omega$ about $z$. Which rates $\dot\phi$ and $\dot\psi$ describe it?
3. A top nods with $\phi$ and $\psi$ held fixed. What is $\omega_1^2 + \omega_2^2$, and what is $\omega_3$?
:::
