---
title: A spin in any direction
---

You turn your magnet, and it points neither along $x$, nor along $y$, nor along $z$. What does the spin say now? In Q1 the experiment gave the rule $\cos^2\frac{\theta}{2}$, with half of the angle (@eq:stg-tilted). There it was a fact without a reason. Here is the reason.

## The table of a direction

A direction is an arrow of length 1. Give it by two angles, $\theta$ from the axis $z$ and $\phi$ around it, counted from $x$ towards $y$:
$$ \mathbf{n} = (\sin\theta\cos\phi,\; \sin\theta\sin\phi,\; \cos\theta) . $$ {#eq:spn-n}
The component of an ordinary arrow along $\mathbf{n}$ is $n_xS_x + n_yS_y + n_zS_z$. We take the same sum for the operators. That is what we did for the momentum in space, and nothing else would treat all axes alike. So the component of the spin along $\mathbf{n}$ is $\frac12\hbar$ times
$$ \hat{\sigma}_{\mathbf{n}} = n_x\hat{\sigma}_x + n_y\hat{\sigma}_y + n_z\hat{\sigma}_z = \begin{pmatrix} \cos\theta & \sin\theta\,e^{-i\phi} \\ \sin\theta\,e^{i\phi} & -\cos\theta \end{pmatrix} . $$ {#eq:spn-sigma-n}
This is a table with $c_0 = 0$ and an arrow of length 1. By @eq:spn-values it has the values $+1$ and $-1$. So each magnet gives two beams with $\pm\frac12\hbar$, whatever its direction is. The experiment said so from the start.

## The state of a direction

Which state gives $+1$ for sure?

::: derivation der:spn-half-angle (Half of the angle)
The first line of $\hat{\sigma}_{\mathbf{n}}\lvert\psi\rangle = \lvert\psi\rangle$ for the list $(a, b)$ is
$$ (1 - \cos\theta)\,a = \sin\theta\,e^{-i\phi}\,b . $$
Use the two formulas $1 - \cos\theta = 2\sin^2\frac{\theta}{2}$ and $\sin\theta = 2\sin\frac{\theta}{2}\cos\frac{\theta}{2}$. The factor $2\sin\frac{\theta}{2}$ goes away, and
$$ \sin\tfrac{\theta}{2}\;a = \cos\tfrac{\theta}{2}\;e^{-i\phi}\,b . $$
So $a = \cos\frac{\theta}{2}$ and $b = e^{i\phi}\sin\frac{\theta}{2}$ is a solution. It has the length 1. At $\theta = 0$ you may not divide by $\sin\frac{\theta}{2}$. But there $\mathbf{n}$ is the axis $z$, and the solution gives $(1, 0)$, as it must.
:::

The state of a spin along $\mathbf{n}$ is
$$ \lvert{+\mathbf{n}}\rangle = \cos\tfrac{\theta}{2}\,\lvert{+z}\rangle + e^{i\phi}\sin\tfrac{\theta}{2}\,\lvert{-z}\rangle . $$ {#eq:spn-n-state}
The direction has the angle $\theta$, and the state has half of it. The compass angle $\phi$ of the direction is the angle between the two hands.

Now the rule of Q1 is one line. An atom comes from the filter $+z$, and the next magnet points along $\mathbf{n}$. The bracket $\langle{+\mathbf{n}}\vert{+z}\rangle$ is $\cos\frac{\theta}{2}$. The probability is its square,
$$ P_+ = \cos^2\tfrac{\theta}{2} = \tfrac12\,(1 + \cos\theta) . $$ {#eq:spn-tilted}

Why half? Two opposite directions, at $180°$ in space, exclude each other. So their states must be orthogonal, at $90°$. A right angle between states plays the part that $180°$ plays between directions, @fig:spn-half. For the photon there is no such factor, because there the opposite of a film is a film at $90°$. The formula with $\theta$ for light and the one with $\frac{\theta}{2}$ for atoms are the same formula.

::: figure fig:spn-half {fig=q2-09-half width=1}
Four directions in space (upper row) and their states (lower row). The arrow of the state has the two components as its shadows. It turns half as fast. When the direction has reached the opposite, the state stands at a right angle to the first one.
:::

::: example ex:spn-sixty (A magnet at $60°$)
A magnet is tilted by $60°$ from $z$ towards $x$. Find its table, the state of the upper beam, and the results for atoms with $\lvert{+z}\rangle$.

*Table.* With $\phi = 0$ the rows of $\hat{\sigma}_{\mathbf{n}}$ are $(0.500, 0.866)$ and $(0.866, -0.500)$.

*State.* Half of the angle is $30°$. So the list is $(0.866, 0.500)$. Test the first row: $0.500 \times 0.866 + 0.866 \times 0.500 = 0.866$. The state comes back unchanged.

*Chances.* $P_+ = 0.866^2 = 0.75$ and $P_- = 0.25$. Out of 100 atoms about 75 pass. The mean is $0.75 - 0.25 = 0.50$ in units of $\frac12\hbar$. The table says the same at its upper left.
:::

## Every state points somewhere

Each direction has a state. Is there also a direction for each state? Take any list $(a, b)$ with the length 1. Take out a common phase, so that $a$ is real and not negative. Then $a$ lies between 0 and 1, and there is an angle $\theta$ between $0°$ and $180°$ with $a = \cos\frac{\theta}{2}$. The size of $b$ is then $\sin\frac{\theta}{2}$, because the squares add up to 1. The phase that $b$ still has is $\phi$. This is @eq:spn-n-state, and nothing is left over.

So every state of a spin one half gives a sure answer for one direction. No spin is open in all directions. The states and the points of a ball belong together one by one, @fig:spn-ball. The upper pole is $\lvert{+z}\rangle$, the lower pole is $\lvert{-z}\rangle$, and on the equator both clocks have hands of the same length. The books call it the Bloch ball or the Bloch sphere.

::: figure fig:spn-ball {fig=q2-09-ball width=1}
(a) The ball of directions. Each point belongs to one state. The poles are the two states of the basis, and $x$ and $y$ lie on the equator. (b) The two amplitudes for the marked point, with $\theta = 60°$ and $\phi = 45°$. The angle $\theta$ fixes the lengths of the hands, and $\phi$ is the angle between them.
:::

You find the direction of a given state from the means. For $\lvert{+\mathbf{n}}\rangle$ the mean of $\hat{\sigma}_z$ is $\cos^2\frac{\theta}{2} - \sin^2\frac{\theta}{2} = \cos\theta$, and this is $n_z$. The other two give $n_x$ and $n_y$. So
$$ \langle\hat{\mathbf{S}}\rangle = \tfrac12\hbar\,\mathbf{n} . $$ {#eq:spn-mean-arrow}
The three means behave as the components of an arrow with the length $\frac12\hbar$. This is the arrow of the books, and it is a good picture as long as you remember what it is. It shows means. A single measurement along another axis does not give the shadow of the arrow. It gives $+\frac12\hbar$ or $-\frac12\hbar$.

For any two directions there is a short rule. Let the spin point along $\mathbf{m}$, and let the magnet point along $\mathbf{n}$. The mean of $\hat{\sigma}_{\mathbf{n}}$ is the shadow of $\mathbf{m}$ on $\mathbf{n}$, that is the cosine of the angle $\vartheta$ between them. It is also $P_+ - P_-$, and $P_+ + P_- = 1$. So
$$ \bigl|\langle{+\mathbf{n}}\vert{+\mathbf{m}}\rangle\bigr|^2 = \tfrac12\,(1 + \mathbf{n}\cdot\mathbf{m}) = \cos^2\tfrac{\vartheta}{2} . $$ {#eq:spn-two-directions}
Only the angle between the two counts, as it must be in a space without a special axis.

::: example ex:spn-where (Where does it point?)
Find the direction for the list $(0.8, 0.6i)$ of @ex:spn-list, and the state of a spin along $-y$.

*First.* $a = 0.8$ is real already. $\cos\frac{\theta}{2} = 0.8$ gives $\frac{\theta}{2} = 36.9°$, so $\theta = 73.7°$. The phase of $b$ is $90°$, so $\phi = 90°$. The spin points towards $y$, and it is lifted by $16.3°$ above the equator.

*Check.* $n_y = \sin 73.7° = 0.96$. So a magnet along $y$ gives $P_+ = \frac12(1 + 0.96) = 0.98$, as before.

*Second.* For $-y$ the angles are $\theta = 90°$ and $\phi = 270°$. With $\cos 45° = \sin 45° = 1/\sqrt2$ and $e^{i\,270°} = -i$ the list is $(1, -i)/\sqrt2$. This is @eq:spn-y.
:::

That each state points somewhere is a special gift of the spin one half. Look at $\lvert 1, 0\rangle$ in @ex:agm-two-tilts. All three means are zero there. This state has no direction at all, although it is a perfectly good state.

One more look at @eq:spn-n-state. Let $\theta$ grow slowly from 0 on, and do not stop at $180°$. At $360°$ the direction is back at the upper pole. The state is $\cos 180°\,\lvert{+z}\rangle = -\lvert{+z}\rangle$. It has come back with a minus sign. For a single spin nobody can see a common sign. But think of the neutron of the opening. One part of its wave has made the turn, and the other part has not. Then the sign counts.

::: check chk:spn-directions
1. Find the state of a spin at $\theta = 120°$ and $\phi = 0$. What does a magnet along $z$ show?
2. A spin points along $+x$. A magnet points along $+y$. How large is $P_+$? Do you need the lists for that?
3. The mean values are $\langle\sigma_x\rangle = 0.6$ and $\langle\sigma_z\rangle = 0$ for a spin in the state $\lvert\psi\rangle$. How large can $\langle\sigma_y\rangle$ be?
:::
