---
title: The equation for the distance
---

Comet Halley falls towards the sun for decades and never hits it. Its angular momentum turns it away. In mechanics we put this into a drawing: the effective potential of @eq:effective-potential, with a wall around the centre that is made of angular momentum. The motion in space became a motion on a line. Can we do the same with a wave? We can, and it pays well. An equation with three variables becomes one with a single variable, and you have solved many of those.

## How far, and in which direction

Let the potential energy depend on the distance $r$ only. Gravity is like this, and the pull of a nucleus on an electron. By Section 2 the energy, $L^2$ and $L_z$ can be sharp together. So look for states of the form "function of the distance times spherical harmonic". What does the kinetic energy do to such a product?

::: derivation der:agm-side-step (The kinetic energy at a point)
Choose the axis $z$ so that it goes through the point where we look, at the distance $r$ from the centre. The axes are ours to choose, so this is no loss. We need the second derivatives along $x$, $y$ and $z$.

*Along $z$.* This is straight away from the centre. The derivative is $\partial^2\psi/\partial r^2$.

*Along $x$.* This is a step to the side, @fig:agm-side-step. After a small step $s$ two things have changed. The distance is now $\sqrt{r^2 + s^2}$, which is $r + s^2/2r$. And the direction has turned by the angle $\alpha = s/r$ about the axis $y$. So up to the order $s^2$
$$ \psi(s) = \psi + \frac{s^2}{2r}\,\frac{\partial\psi}{\partial r} + \frac{s}{r}\,\frac{\partial\psi}{\partial\alpha} + \frac{s^2}{2r^2}\,\frac{\partial^2\psi}{\partial\alpha^2} . $$
The second derivative is twice the factor of $s^2$, and that is $\frac1r\,\partial\psi/\partial r + \frac{1}{r^2}\,\partial^2\psi/\partial\alpha^2$. A turn about $y$ is the business of $\hat{L}_y$, so $\hat{L}_y^2 = -\hbar^2\,\partial^2/\partial\alpha^2$ (@eq:agm-small-turn).

*Along $y$.* The same, with $\hat{L}_x$ in the place of $\hat{L}_y$.

*Sum.* Multiply by $-\hbar^2$ and add the three:
$$ \hat{p}^2\,\psi = -\hbar^2\left(\frac{\partial^2\psi}{\partial r^2} + \frac2r\,\frac{\partial\psi}{\partial r}\right) + \frac{1}{r^2}\,\bigl(\hat{L}_x^2 + \hat{L}_y^2\bigr)\,\psi . $$
At a point on the axis $z$ a turn about $z$ moves nothing. So $\hat{L}_z^2\psi$ is zero there, and we may add it. The bracket becomes $\hat{L}^2$, which does not care about our choice of the axes.
:::

::: figure fig:agm-side-step {fig=q2-07-side-step width=1}
A small step $s$ to the side, at the distance $r$ from the centre. The new distance is larger by $s^2/2r$, and the direction has turned by $s/r$. The step is drawn much too large.
:::

So the kinetic energy has two parts. One belongs to the motion in and out, and the other one is $L^2/2mr^2$, the same as in mechanics.

The first part has an ugly term with $2/r$. It goes away if we write the function of the distance as $u(r)/r$. Then
$$ \psi = \frac{u(r)}{r}\;Y_l^{m_l}(\theta, \phi) , \qquad \left(\frac{\partial^2}{\partial r^2} + \frac2r\,\frac{\partial}{\partial r}\right)\frac{u}{r} = \frac{u''}{r} . $$ {#eq:agm-u}
Put this into $\hat{H}\psi = E\psi$. The spherical harmonic is untouched, and it drops out together with the factor $1/r$:
$$ -\frac{\hbar^2}{2m}\,u'' + \left(U(r) + \frac{\hbar^2\,l(l + 1)}{2mr^2}\right)u = E\,u . $$ {#eq:agm-radial}

This is the equation of Chapter 2 for a particle on a line, word for word (@eq:sst-tise). The bracket is the effective potential. There are two differences from a real line. The distance is never negative, so the line begins at $r = 0$. And there $u$ must be zero, because $u/r$ has to stay finite. It is as if a hard wall stood at the centre. You used this wall for the deuteron in @exr:sst-deuteron.

The meaning of $u$ is simple too. The chance to find the particle at a distance between $r$ and $r + \mathrm{d}r$, in any direction, is
$$ \mathrm{d}P = |u(r)|^2\,\mathrm{d}r . $$ {#eq:agm-shell}
The volume of the shell has the factor $r^2$, and it cancels the $1/r^2$ in $|\psi|^2$.

One thing is missing in @eq:agm-radial, and that is good news. There is no $m_l$ in it. So all $2l + 1$ states of a column have the same energy, in any field that points to a centre. The symmetry has done its work again: a turn leads from one of these states to a sum of the others, and a turn costs no energy.

## The wall of angular momentum

The second term in the bracket is the **centrifugal barrier**. It is not a new force. It is the kinetic energy of the motion around the centre, written as a function of $r$. Close to the centre this motion is expensive. For an electron with $l = 1$ the term is $\qty{7.6}{eV}$ at $r = \qty{0.1}{nm}$, and at half of this distance four times as much.

::: figure fig:agm-centrifugal {fig=q2-07-centrifugal width=1}
Three potentials with the centrifugal barrier added, for $l = 0$, 1 and 2. (a) A round well with hard walls. (b) A spring that pulls in every direction. (c) An attraction as $1/r$, like that of a nucleus. The curves for $l = 0$ are the potentials themselves.
:::

@fig:agm-centrifugal shows what it does to three potentials. For $l = 0$ nothing changes. For $l \ge 1$ the way to the centre is closed, and the lowest place of the curve moves outwards. A deep well can have bound states for $l = 0$ and none for a large $l$, because the barrier has lifted the bottom.

How does the wave behave at such a wall? Close to the centre the barrier is much larger than $U$ and $E$, so forget these two.

::: derivation der:agm-near-centre (The function close to the centre)
What is left of @eq:agm-radial is $u'' = l(l + 1)\,u/r^2$. Try a power, $u = r^s$. Then $s(s - 1) = l(l + 1)$. One solution is $s = l + 1$, and the other one is $s = -l$.

The second one is infinite at the centre if $l \ge 1$, and it is out. For $l = 0$ it is a constant, and this breaks the rule $u(0) = 0$. So
$$ u \propto r^{\,l + 1} , \qquad \psi \propto r^{\,l}\;Y_l^{m_l} \qquad \text{for small } r . $$ {#eq:agm-near-centre}
:::

The larger $l$, the flatter the function starts, @fig:agm-near-centre. Only states with $l = 0$ have a density at the centre itself. In all others you never find the particle there. This has a real consequence. The electrons with $l = 0$ in an atom touch the nucleus, and they feel its size and its magnetism. The others hardly do.

::: figure fig:agm-near-centre {fig=q2-07-near-centre width=0.85}
The factor $u/r$ of the wave function for the lowest states with $l = 0$, 1, 2 and 3. The particle is in a round well with the radius $R$. All curves are drawn with the same largest value.
:::

## A round well

Now a complete example. A particle is free inside a ball with the radius $R$, and it cannot leave. This is the box of Section 1 with another shape, and a fair model of a tiny round crystal.

*No angular momentum.* For $l = 0$ the bracket in @eq:agm-radial is zero inside. So $-\frac{\hbar^2}{2m}u'' = Eu$ with $u = 0$ at $r = 0$ and at $r = R$. That is the box on a line, with the length $R$. We can copy the result:
$$ u = \sqrt{\frac2R}\,\sin\frac{n\pi r}{R} , \qquad E = \frac{h^2n^2}{8mR^2} . $$ {#eq:agm-round-zero}

*With angular momentum.* For $l = 1$ the solution is $u = \frac{\sin kr}{kr} - \cos kr$ with $E = \hbar^2k^2/2m$. You can check it in @exr:agm-round-one. It must be zero at the wall, so $\tan kR = kR$. The first solution is $kR = 4.493$. For larger $l$ the functions get longer, but the way is the same.

::: figure fig:agm-round-well {fig=q2-07-round-well width=1}
The levels of a round well with hard walls, in units of the lowest one. Each column belongs to one $l$, and each short line is a state. Under the columns stand the letters that are in use for them.
:::

@fig:agm-round-well has the lowest levels. The order is $l = 0$, 1, 2, and then $l = 0$ once more. The letters s, p, d, f for $l = 0$, 1, 2, 3 come from the names of spectral lines in the 19th century. They mean nothing today, but everybody uses them. In front of the letter stands a number. Here it counts the levels in the column, so the second level with $l = 0$ is 2s.

::: example ex:agm-dot (The first step in a round crystal)
The crystal cadmium selenide can be grown as small balls. An electron in it moves as if its mass were $0.13\,m_\mathrm{e}$. Find the step from 1s to 1p in a ball with a diameter of $\qty{4.3}{nm}$, and compare with a measurement.

*Lowest level.* $R = \qty{2.15}{nm}$. For a free electron and $\qty{1}{nm}$ the unit is $\qty{0.376}{eV}$. So $E_\mathrm{1s} = 0.376/(0.13 \times 2.15^2) = \qty{0.626}{eV}$.

*Next level.* $E_\mathrm{1p} = E_\mathrm{1s}\,(4.493/\pi)^2 = 2.046\,E_\mathrm{1s}$. The step is $1.046 \times 0.626 = \qty{0.65}{eV}$.

*Measured.* Three sorts of such balls were studied, with mean diameters of 3.15, 3.8 and $\qty{4.3}{nm}$. If light puts an electron into 1s, the ball takes up infrared light. The peaks lie between 0.5 and $\qty{0.3}{eV}$ [@guyot1998]. For the smallest balls our formula gives $\qty{1.2}{eV}$.

*Verdict.* The step grows when the ball shrinks, as it should. But the numbers are about twice too large. The walls of a real crystal are not hard. The wave reaches a little into the outside, as in @sec:sst-finite-well, and a longer wave has less energy.
:::

The same levels turn up at another place. In a small drop of sodium each atom gives one electron that can move through the whole drop. @exr:agm-sodium-clusters lets you find out which drops are the most stable, with nothing but @fig:agm-round-well.

::: check chk:agm-radial
1. Why is $u(0) = 0$, although $\psi$ need not be zero at the centre?
2. A particle moves freely, with $U = 0$ everywhere. Is there a centrifugal barrier in @eq:agm-radial for $l = 2$? Does a force act on the particle?
3. In a round well the level 1p has three states. What happens to them if you press the ball a little flat?
:::
