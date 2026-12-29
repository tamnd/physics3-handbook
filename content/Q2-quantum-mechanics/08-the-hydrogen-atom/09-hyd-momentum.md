---
title: How fast is the electron?
---

You know where the electron is found. How fast is it? For Bohr there was one answer: $\qty{2.19e6}{m/s}$ on the first circle, at all times. In quantum mechanics a second cloud gives the answer, a cloud of momenta. You can calculate it from the first one. And unlike the first one, it has been measured point by point.

## The wave function of the momentum

In one dimension $\Phi(p)$ is found by comparing $\psi$ with plane waves (@eq:wfn-to-momentum). In space it is the same, with one such comparison for each direction:
$$ \Phi(\mathbf{p}) = \frac{1}{(2\pi\hbar)^{3/2}}\int \psi(\mathbf{r})\,e^{-i\mathbf{p}\cdot\mathbf{r}/\hbar}\,\mathrm{d}V . $$ {#eq:hyd-to-momentum}
Then $|\Phi|^2$ is the density of the results in a space whose axes are $p_x$, $p_y$ and $p_z$.

::: derivation der:hyd-momentum (The momentum in the ground state)
*Units.* Measure lengths in $a$ and momenta in $\hbar/a$. So $r = a\rho$ and $p = \hbar q/a$. This unit is $\qty{1.99e-24}{kg.m/s}$, and it is the momentum on Bohr's first circle.

*Angles.* The ground state is round, so $\Phi$ depends only on the length $q$. Put the axis $z$ along $\mathbf{p}$. On a shell of the radius $\rho$ the mean of $e^{-iq\rho\cos\theta}$ over all directions is
$$ \frac12\int_{-1}^{1} e^{-iq\rho s}\,\mathrm{d}s = \frac{\sin q\rho}{q\rho} . $$

*Distance.* The volume of a shell is $4\pi a^3\rho^2\,\mathrm{d}\rho$. With @eq:hyd-ground there remains the integral
$$ \int_0^\infty \rho\,\sin(q\rho)\,e^{-\rho}\,\mathrm{d}\rho = \frac{2q}{(1 + q^2)^2} . $$
It is the imaginary part of $\int\rho\,e^{-(1 - iq)\rho}\,\mathrm{d}\rho = 1/(1 - iq)^2 = (1 + iq)^2/(1 + q^2)^2$.

*Result.* Collect the factors and take the square:
$$ |\Phi|^2 = \frac{8}{\pi^2}\left(\frac a\hbar\right)^3\frac{1}{(1 + q^2)^4} . $$ {#eq:hyd-momentum}
:::

The momentum has a cloud too, and it is densest at $q = 0$. As with the distance, ask for the size of the momentum in any direction. All momenta with the length between $q$ and $q + \mathrm{d}q$ lie in a shell with the room $4\pi q^2\,\mathrm{d}q$. So the chance for each piece of $q$ is
$$ P_q = \frac{32}{\pi}\,\frac{q^2}{(1 + q^2)^4} . $$ {#eq:hyd-momentum-shell}
It is largest at $q = 1/\sqrt3 = 0.58$, and half of the results are below 0.74. The mean of $q^2$ is exactly 1, as the balance of Section 7 demands. So Bohr's momentum is neither the most frequent one nor the mean one. It is the root of the mean square, @fig:hyd-momentum (b).

## A measurement

How do you measure the momentum of an electron that sits in an atom? Knock it out, and catch everything that leaves, @fig:hyd-knock. A fast electron with an energy of about $\qty{1000}{eV}$ hits the electron of the atom. The two have equal masses. If the target were at rest, they would fly apart at a right angle, like two billiard balls. Place two detectors, each at $45°$ to the beam, and count only the pairs that arrive at the same moment with equal energies.

::: figure fig:hyd-knock {fig=q2-08-knock width=1}
(a) An electron of the beam hits the electron of the atom, and both are caught at the same moment. Seen from the side, both leave at $45°$ to the beam. (b) Seen along the beam. If the two paths are not in one plane, the missing momentum belonged to the electron in the atom. The proton takes up the opposite momentum.
:::

Now turn one detector around the beam by an angle $\varphi$. A target at rest would never send a pair there. If pairs still arrive, the electron in the atom had a momentum of its own. The balance of the momenta gives its size,
$$ p = p_0\,\sin\frac\varphi2 , $$ {#eq:hyd-knock}
where $p_0$ is the momentum of the beam. So each angle belongs to one $p$, and the number of pairs is proportional to $|\Phi|^2$ there.

::: derivation der:hyd-knock (From the angle to the momentum)
*Before.* The beam brings the momentum $p_0$ along its axis. The target has the momentum $\mathbf{p}$.

*After.* Each electron has half of the energy, so its momentum is $p_0/\sqrt2$. At $45°$ the part along the beam is $p_0/2$, and the part across it is also $p_0/2$. The two parts along the beam add up to $p_0$. So nothing is missing along the beam.

*Across.* The two parts across the beam have the length $p_0/2$ and point in directions that differ by $180° - \varphi$. Their sum has the length $2 \times \frac{p_0}{2}\,\sin\frac\varphi2$. This is the momentum that the target had. We have neglected the $\qty{13.6}{eV}$ that free the electron.
:::

::: example ex:hyd-angle (Which angle shows Bohr's momentum?)
The beam has $\qty{1200}{eV}$. At which angle $\varphi$ do you find electrons that had the momentum $\hbar/a$?

*The beam.* An electron with $\qty{13.6}{eV}$ has the momentum $\hbar/a$, up to the small difference between $\mu$ and $m_\mathrm{e}$. The momentum goes as the root of the energy. So $p_0 = \sqrt{1200/13.6}\;\hbar/a = 9.39\,\hbar/a$.

*The angle.* $\sin\frac\varphi2 = 1/9.39 = 0.1065$, so $\varphi = 12.2°$. With $\qty{400}{eV}$ it is $21.3°$.

*What to expect.* By @eq:hyd-momentum the density at $q = 1$ is $1/16$ of that at $q = 0$. So you must count sixteen times longer than at $\varphi = 0$ for as many pairs.
:::

Birgit Lohmann and Erich Weigold did this with hydrogen in 1981, with beams of 400, 800 and $\qty{1200}{eV}$ [@lohmann1981]. @fig:hyd-momentum (a) shows their points. We have read them from a drawing in a later report [@vos1996]. For each beam energy the same $q$ lies at another angle. Still all points lie on one curve, and it is the curve of @eq:hyd-momentum.

::: figure fig:hyd-momentum {fig=q2-08-momentum width=1}
The momentum in the ground state of hydrogen. (a) The density $|\Phi|^2$, measured with beams of three energies [@lohmann1981; @vos1996]. The curve is @eq:hyd-momentum and has no free number. An electron on Bohr's circle would always have $q = 1$. (b) The chance for each piece of $q$. The marks show the most frequent value, the median and the root of the mean square.
:::

Look at $q = 0$. There the density is highest. Cut the space of the momenta into equal small pieces, and no piece gets more results than the one around rest. The most frequent *size* is still 0.58, because many more pieces have this size than a size near zero. You know this from the distance in Section 5. On Bohr's circle, or on any other path with one energy at a fixed distance, the electron would never be at rest. The piece around rest would stay empty.

## Two clouds of one state

The two clouds belong together. If the one in space is narrow, the one of the momenta is wide. The scatters are $\Delta x = a$ along each axis and $\Delta p_x = \hbar/(\sqrt3\,a)$. The product is $0.577\,\hbar$. This is only a little above the bound of $\frac12\hbar$ (@thm:cmt-robertson), and it is not equal to it. A bell would reach the bound. The ground state is no bell, because it has a peak at the proton.

You can even find the peak in the momenta. A bell has nearly no large momenta. The density of @eq:hyd-momentum falls only as $1/q^8$, so there is a long tail. In 3.4 of 100 measurements $q$ is above 2. These fast electrons come from the kink at the proton, because it takes short waves to build a sharp point.

::: check chk:hyd-momentum
1. In a He⁺ ion the electron is in the ground state. What happens to its cloud of momenta, compared with hydrogen?
2. The density $|\Phi|^2$ is largest at $q = 0$, and $P_q$ is zero there. Which figure of Section 5 shows the same difference?
3. An experiment with a beam of $\qty{800}{eV}$ counts pairs at $\varphi = 10°$. Which $q$ is this?
:::
