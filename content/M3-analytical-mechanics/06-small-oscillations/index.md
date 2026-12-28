---
title: Small oscillations
---

::: figure fig:sml-opening {fig=m3-06-opening width=1}
(a) A molecule of carbon dioxide in its three kinds of vibration, with the arrows of one instant. (b) The heat that the ground gives off at \qty{288}{K}, spread over wave numbers, with the three vibrations of CO$_2$ marked on it. Look at where the bend falls on the curve.
:::

In a lecture to the Royal Society in 1861, John Tyndall told how he had filled a polished tin tube with one gas after another. The tube was four feet long and closed with plates of rock salt. At one end a cube of hot water sent its heat down the tube, and at the other a thermopile measured what came through [@tyndall1861, pp. 3-4]. Dry air, oxygen, nitrogen and hydrogen changed the reading by nothing that he could see. Carbonic acid, our carbon dioxide, took up about 150 times as much as oxygen in his tube [@tyndall1861, p. 34]. He saw what this meant for the climate. Water vapour and carbonic acid are small parts of the air, yet they hold back the heat of the ground. Oxygen and nitrogen, the bulk of the air, hardly do [@tyndall1861, p. 28].

A molecule takes up infrared light when the light shakes it at one of its own frequencies. So the question is mechanical. A molecule of CO$_2$ is three atoms in a line, held by springs of electric force. How does such a thing vibrate, at which frequencies, and why does nitrogen not vibrate in a way that light can drive? @fig:sml-opening (b) shows why the answer matters. Ground at \qty{288}{K} that radiates as a black body gives off the most heat per unit of wave number near \qty{565}{cm^-1}. One vibration of CO$_2$ sits close to that peak.

Every such question starts in the same way. A system rests at a balance, and something disturbs it a little. Near the balance its Lagrangian is a quadratic in the shifts and their rates. The motion is then a sum of simple oscillations, the normal modes. M2 found the modes of blocks and springs from Newton's laws, and F3 found them as eigenvectors. This chapter gets them from the Lagrangian of any system, in any coordinates. The mass matrix comes from the kinetic energy and the stiffness matrix from the potential energy. That is what makes the method work for a molecule, a double pendulum of rulers or a bead on a turning hoop.

The chapter uses the coupled oscillators of M2 (@sec:cpl-normal-modes, @sec:cpl-eigenvalues) and the eigenvalues of F3 (@sec:eig-symmetric, @sec:eig-molecules). It also uses the balance of M1 (@sec:energy-diagrams) and the Lagrangian of the double pendulum of rulers (@ex:lag-rulers, @ex:lag-ruler-modes).

## Goals

After this chapter you can:

- expand a Lagrangian about a stable balance to second order, and read off the mass and stiffness matrices;
- find the normal modes from $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$, with their shapes, and check that they are orthogonal with the weight $\mathsf{M}$;
- write the motion in normal coordinates, where the Lagrangian is a sum of oscillators, and split a start into its modes;
- count the vibrations of a molecule, find the modes of carbon dioxide, and say which of them take up infrared light;
- find the small oscillations about a balance in a turning frame, and decide whether the balance is stable;
- tune a Wilberforce pendulum, and watch the energy pass between its two modes.

## Are you ready?

This chapter uses Taylor series, determinants of small matrices, the pendulum, and the normal modes of M2. Try the questions. If an answer is wrong, reread @sec:energy-diagrams, @sec:cpl-normal-modes, @sec:cpl-eigenvalues or @sec:eig-symmetric.

::: check chk:sml-ready
1. Expand $\cos\theta$ about $\theta = 0$ to the term in $\theta^2$. Expand $1/x$ about $x = 1$ to the term in $(x - 1)^2$.
2. A pendulum has a bob of mass $m$ on a light rod of length $l$. Write its kinetic and potential energies in the angle $\theta$, and give the angular frequency of small swings.
3. Find the matrix of the second derivatives of $U(x, y) = x^2 + xy + 2y^2$.
4. Find the two values of $\lambda$ for which $\det\left[\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix} - \lambda\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}\right] = 0$.
5. Two equal blocks of mass $m$ lie between two walls, joined to the walls and to each other by three equal springs of constant $k$. Give the two normal angular frequencies.
:::

## Predict

::: figure fig:sml-predict {fig=m3-06-predict width=0.7}
A molecule of CO$_2$ with an ordinary carbon atom, and one with a carbon-13 atom, which is heavier by one twelfth. The bonds are the same in both. Below them, the three bands of the ordinary molecule. Which of the bands move when the carbon is heavier?
:::

Before you read on, look at @fig:sml-predict. Carbon-13 has one more neutron than ordinary carbon, and the same electrons, so it makes the same bonds. Put it in the middle of a molecule of CO$_2$, and the springs stay the same while one mass grows. A heavier mass should slow a vibration down. But does it slow all three? How many of the three bands move to lower wave numbers: all three, two, one or none? Write down your guess and a reason. @sec:sml-molecule answers it.
