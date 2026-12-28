---
title: How far from the nucleus?
---

How far is the electron from the proton in a hydrogen atom? This sounds like a question with one answer, and in 1913 it had one. In quantum mechanics you can find the electron at every distance. So the question has to be made more exact, and there are several ways to do that. For the ground state four good questions have four different answers.

## Density at a point, or chance in a shell

Look at the opening picture again. The dots are densest at the proton. The density $|\psi|^2 = e^{-2\rho}/\pi a^3$ is largest at $\rho = 0$ and falls from there on. So if you hold a tiny box somewhere and wait for the electron, the best place for the box is at the proton.

Now ask in another way. Do not care about the direction, and note only the distance. Then you collect all the electrons in a thin shell around the proton. Close to the proton the shell is small and has little room. Far away it has much room, but the cloud is thin. In between there is a best distance, @fig:hyd-point-shell.

The chance for each piece of distance is called the **radial probability density**. By @eq:agm-shell it is $|u|^2$. For the ground state it is
$$ |u|^2 = \frac{4}{a}\,\rho^2\,e^{-2\rho} . $$ {#eq:hyd-shell}
The factor $\rho^2$ comes from the room in the shell, and $e^{-2\rho}$ from the density. The largest value is where the derivative of $\rho^2e^{-2\rho}$ is zero, and this is at $\rho = 1$. So the most likely distance is $a$. The electron is found most often at the distance of Bohr's circle, although it does not run on it.

::: figure fig:hyd-point-shell {fig=q2-08-point-shell width=1 interactive=hyd-shell}
The ground state in three curves. (a) The density at a point is largest at the proton. (b) The chance in a shell is zero at the proton and largest at $r = a$. (c) The share of all measurements inside a ball of the radius $r$. In the moving figure, choose a state and move the ball.
:::

## The share inside a ball

Add up the shells from the proton to a distance $\rho$. The integral of @eq:hyd-shell is done with two integrations by parts, and the result is
$$ P(\rho) = 1 - (1 + 2\rho + 2\rho^2)\,e^{-2\rho} . $$ {#eq:hyd-share}

::: example ex:hyd-share (Inside Bohr's circle)
How often is the electron inside the ball with the radius of Bohr's circle? How large is the ball that holds it in 90 of 100 measurements?

*Inside $a$.* $P(1) = 1 - 5\,e^{-2} = 1 - 5 \times 0.1353 = 0.323$. So in 32 of 100 measurements.

*Ninety percent.* Solve $P(\rho) = 0.9$ by trying. $P(2.5) = 0.875$, $P(3) = 0.938$ and $P(2.7) = 0.905$. A little less, $\rho = 2.66$, gives 0.900. The ball has the radius $2.66\,a = \qty{141}{pm}$.

*Beyond the turning point.* A ball with the energy of the ground state could not get farther than $2a$. $P(2) = 1 - 13\,e^{-4} = 0.762$. So the electron is found in the forbidden region in 24 of 100 measurements.
:::

How do the 32 percent fit with @fig:hyd-opening? There, about half of the dots lie inside the red circle. But the picture shows the cloud from one side. Many of these dots are in front of the ball or behind it.

Now you can collect the answers:

| Question | Answer for the ground state |
| --- | --- |
| At which place is the density largest? | at the proton, $r = 0$ |
| Which distance is found most often? | $r = a$ |
| Inside which distance are half of the measurements? | $r = 1.34\,a$ |
| What is the mean of all distances? | $r = 1.5\,a$ |

: Four questions about the distance, and four answers. {#tbl:hyd-distances}

None of them is the "true" distance. Each answer belongs to its own experiment with the numbers you have measured. So a sentence such as "the radius of the atom is $\qty{53}{pm}$" needs a second sentence that says which question was asked.

## The first six functions

With the machine of @eq:hyd-recursion you can write down any state. The factor of the distance in $\psi$ is $R = u/r$, and $\psi = R\,Y_l^{m_l}$. @tbl:hyd-radial has the first six, with the factor in front that makes the whole probability 1.

| State | $R$ in units of $a^{-3/2}$ | Nodes of $u$ | Mean distance |
| --- | --- | --- | --- |
| 1s | $2\,e^{-\rho}$ | 0 | $1.5\,a$ |
| 2s | $\frac{1}{\sqrt2}\,\bigl(1 - \frac12\rho\bigr)\,e^{-\rho/2}$ | 1 | $6\,a$ |
| 2p | $\frac{1}{2\sqrt6}\,\rho\,e^{-\rho/2}$ | 0 | $5\,a$ |
| 3s | $\frac{2}{3\sqrt3}\,\bigl(1 - \frac23\rho + \frac{2}{27}\rho^2\bigr)\,e^{-\rho/3}$ | 2 | $13.5\,a$ |
| 3p | $\frac{8}{27\sqrt6}\,\rho\,\bigl(1 - \frac16\rho\bigr)\,e^{-\rho/3}$ | 1 | $12.5\,a$ |
| 3d | $\frac{4}{81\sqrt{30}}\,\rho^2\,e^{-\rho/3}$ | 0 | $10.5\,a$ |

: The first six functions of the distance, with $\rho = r/a$. {#tbl:hyd-radial}

::: figure fig:hyd-radial {fig=q2-08-radial width=1}
The first six functions $R$. Only the s functions are not zero at the proton. They start with the same kink there, and the others start as $\rho^{\,l}$. Each panel has its own scale of height.
:::

::: figure fig:hyd-shells {fig=q2-08-shells width=1}
The radial probability density $|u|^2$ for the same six states. All panels have the same scale. The dashed lines show Bohr's radii $a$, $4a$ and $9a$. For 1s, 2p and 3d the largest value lies exactly there.
:::

@fig:hyd-radial shows the functions, and @fig:hyd-shells shows what matters for the distance. You can read four facts from the second figure.

*The size grows as $n^2$.* The states with $n = 2$ reach about four times as far as the ground state. For $n = 3$ it is about nine times. The energy goes down as $1/n^2$, and the attraction at a distance goes as $1/r$. So the distances must grow as $n^2$. The exact mean value is
$$ \langle r\rangle = \frac a2\,\bigl(3n^2 - l(l + 1)\bigr) . $$ {#eq:hyd-mean-r}
We take this formula from the literature [@landau1977]. You can check it with @tbl:hyd-radial, and for 2p in @exr:hyd-two-p.

*Bohr's radii are there.* For the largest $l$ of each level @eq:hyd-top gives $|u|^2 \propto \rho^{2n}e^{-2\rho/n}$. Its largest value is at $\rho = n^2$ exactly. So Bohr's whole list of radii comes back, as the most likely distances of the states with $l = n - 1$. These states have no nodes and one bump, and they come closest to his circles.

*For equal $n$, a small $l$ means farther out.* The mean distance of 2s is $6a$ and that of 2p is $5a$. This is a surprise, because $l = 0$ has no hill that keeps the electron away.

*And yet a small $l$ also means closer in.* The state 2s has a small second bump near the proton. In 3.4 of 100 measurements the electron is inside $a$. For 2p it is 0.4 of 100. The s electron is a guest at both places, far out and close in. A comet on a narrow ellipse does the same. This small bump is what the core of sodium feels.

::: example ex:hyd-second-node (Across the gap)
In the state 2s the electron is never found at $r = 2a$. How often is it found inside this distance? And how does it get from the inside to the outside?

*Share.* With $u = \frac{1}{\sqrt2}\,\rho\,(1 - \frac12\rho)\,e^{-\rho/2}$ the integral of $u^2$ from 0 to 2 is $1 - 7\,e^{-2} = 0.053$. So the electron is inside in 5 of 100 measurements.

*The way across.* The question assumes a small ball that must pass every point between two places. In a stationary state nothing passes. The wave is there on both sides at once, like a string that swings in two parts with a point at rest between them. A measurement finds the electron on one side or on the other. If you ask for the way it took, nothing in the state answers.
:::

So the riddle of the beginning is solved in part. Bohr's circle marks the most likely distance, and his levels are the exact ones. Both come from the same two units, $a$ and $E_\mathrm{R}$. And the whole numbers come from waves that must end. What no longer exists is the path.

::: check chk:hyd-radial
1. For the ground state $|\psi|^2$ is largest at the proton, and $|u|^2$ is zero there. Why is this no contradiction?
2. Use @eq:hyd-mean-r for the state with $n = 10$ and $l = 9$, and for the one with $l = 0$. Which one reaches farther, and by what factor?
3. Which two states of @fig:hyd-shells have the largest share close to the proton? What do they have in common?
:::
