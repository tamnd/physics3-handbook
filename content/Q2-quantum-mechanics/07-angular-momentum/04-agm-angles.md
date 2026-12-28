---
title: Turning in angles
---

The ladder left a question open. It allows columns with half numbers, like $l = \frac12$. If a turning molecule used them, @eq:agm-turning would give lines in the ratios 3 to 5 to 7. The telescope sees 1 to 2 to 3. Why does the molecule leave out the half numbers? The three commutators cannot tell us. We have to go back to wave functions, and see what a turn does to them.

## Two angles and a distance

For a box the numbers $x$, $y$ and $z$ are right. For a turn it is better to say how far away a point is, and in which direction. Two angles give the direction, @fig:agm-angles. The angle $\theta$ is measured from the axis $z$ and goes from 0 to $180°$. The angle $\phi$ goes once around the axis, from 0 to $360°$. Then
$$ x = r\sin\theta\cos\phi , \qquad y = r\sin\theta\sin\phi , \qquad z = r\cos\theta . $$ {#eq:agm-angles}
On a globe $\phi$ is the longitude, and $\theta$ is the way down from the north pole. Two directions are special, the poles $\theta = 0$ and $\theta = 180°$. There $\phi$ has no meaning.

::: figure fig:agm-angles {fig=q2-07-angles width=1}
(a) The distance $r$ and the two angles of a point. (b) A small patch on a ball with the radius 1. It is $\mathrm{d}\theta$ long and $\sin\theta\,\mathrm{d}\phi$ wide.
:::

A small patch on a ball with the radius 1 has the area $\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$. Near the poles the patches are narrow. You need this factor whenever you add up chances over directions. All directions together give $4\pi$.

## The turn about the axis

How does $\hat{L}_z$ look in these angles? You do not have to calculate. A turn by $\varepsilon$ about the axis $z$ leaves $r$ and $\theta$ as they are and adds $\varepsilon$ to $\phi$. The value of the new function at $\phi$ is the old value at $\phi - \varepsilon$. For a small $\varepsilon$ this is $\psi - \varepsilon\,\partial\psi/\partial\phi$. Compare with @eq:agm-small-turn, and you find
$$ \hat{L}_z = -i\hbar\,\frac{\partial}{\partial\phi} . $$ {#eq:agm-lz-angle}
It has the form of the momentum on a line. Its functions with a sharp value are waves too:
$$ -i\hbar\,\frac{\partial\psi}{\partial\phi} = m_l\hbar\,\psi \qquad \text{gives} \qquad \psi = \Theta(\theta)\,e^{im_l\phi} . $$ {#eq:agm-phi-wave}
The factor $\Theta$ can depend on $\theta$ and on $r$, but not on $\phi$.

Here is the difference from a line. If you walk along a line, you never come back. If you walk around the axis, you do. The angles $\phi$ and $\phi + 2\pi$ are the same place, and a wave function has one value at one place. So $e^{i2\pi m_l}$ must be 1. This holds only for whole numbers:
$$ m_l = 0, \pm 1, \pm 2, \dots $$ {#eq:agm-whole}
The wave must close behind itself, @fig:agm-ring. Then $l$ is a whole number as well, because $l$ is the largest $m_l$. The columns with half numbers are gone.

::: figure fig:agm-ring {fig=q2-07-ring width=1}
The real part of $e^{im\phi}$ around a circle, drawn as a distance from the dotted circle. (a) With $m = 3$ the wave closes. (b) With $m = 2.5$ it does not. After one full turn it has the opposite sign.
:::

::: example ex:agm-benzene (The electrons of a ring)
In the molecule benzene six carbon atoms make a ring with the radius $R = \qty{0.1397}{nm}$, @fig:agm-benzene. Six electrons can run around the whole ring. Find the energy that lifts one of them to the next free level.

*Levels.* An electron on a ring has $L_z = mvR$ and the energy $L_z^2/(2mR^2)$. With @eq:agm-whole
$$ E = \frac{\hbar^2 m_l^2}{2mR^2} . $$ {#eq:agm-ring-levels}
The factor is $\hbar^2/(2mR^2) = \qty{1.95}{eV}$. So the levels are 0, 1.95 and $\qty{7.81}{eV}$.

*States.* The level with $m_l = 0$ has one state. All others have two, $+m_l$ and $-m_l$, because the electron can run around in both senses.

*Filling.* Each state has room for two electrons. This is a rule of nature, and Chapter 10 is about it. Six electrons fill the levels with $m_l = 0$ and $\pm 1$.

*The step.* From $m_l = \pm 1$ to $\pm 2$ it takes $7.81 - 1.95 = \qty{5.86}{eV}$. The light for it has a wavelength of $\qty{212}{nm}$, far in the ultraviolet.

*Compare.* Benzene is clear like water, so it does not take up visible light. It has three bands in the ultraviolet, near 4.9, 6.2 and $\qty{6.9}{eV}$ [@feng2002]. The ring gives one number, and it lies between the lowest and the highest of the three. In the model there are four jumps with the same energy, from $\pm 1$ to $\pm 2$. The electrons push each other, and this pulls the four apart [@platt1949].
:::

::: figure fig:agm-benzene {fig=q2-07-benzene width=1}
Electrons on a ring. (a) Benzene: the six corners are atoms of carbon, and the dotted circle is the path of the model. (b) The levels of @eq:agm-ring-levels. The dots are the six electrons, and the arrow is the first jump. (c) The three measured bands beside the one of the model.
:::

## The step along the other angle

Now the other angle. The operators $\hat{L}_+$ and $\hat{L}_-$ turn the function about axes that lie flat, so they change both angles.

::: derivation der:agm-ladder-angles (The ladder in angles)
$\hat{L}_+$ contains only first derivatives. So in angles it is $A\,\partial/\partial\theta + B\,\partial/\partial\phi$ with two unknown factors $A$ and $B$. It has no derivative along $r$, because a turn does not change the distance. Two test functions are enough to find $A$ and $B$.

*First test: $z$.* From @eq:agm-components $\hat{L}_x z = -i\hbar\,y$ and $\hat{L}_y z = i\hbar\,x$. So $\hat{L}_+ z = -\hbar\,(x + iy)$. Divide by $r$ and write it in angles. On the left $A\,\partial\cos\theta/\partial\theta$ is $-A\sin\theta$, and on the right you have $-\hbar\sin\theta\,e^{i\phi}$. So $A = \hbar\,e^{i\phi}$.

*Second test: $x + iy$.* It has $m_l = 1$, and a calculation as in the first test gives $\hat{L}_+(x + iy) = 0$. In angles the function is $\sin\theta\,e^{i\phi}$, so $A\cos\theta\,e^{i\phi} + iB\sin\theta\,e^{i\phi} = 0$. This means $B = iA\cos\theta/\sin\theta$.
:::

With the same steps for $\hat{L}_-$ the result is
$$ \hat{L}_\pm = \hbar\,e^{\pm i\phi}\left(\pm\frac{\partial}{\partial\theta} + i\,\frac{\cos\theta}{\sin\theta}\,\frac{\partial}{\partial\phi}\right) . $$ {#eq:agm-ladder-angles}
From the two steps and $\hat{L}_z$ you can also build the square, by @eq:agm-down-up. @exr:agm-square-angles leads you through it. The result is
$$ \hat{L}^2 = -\hbar^2\left(\frac{1}{\sin\theta}\,\frac{\partial}{\partial\theta}\sin\theta\,\frac{\partial}{\partial\theta} + \frac{1}{\sin^2\theta}\,\frac{\partial^2}{\partial\phi^2}\right) . $$ {#eq:agm-square-angles}

You could look for functions with a sharp $L^2$ by solving this equation. The ladder makes it easier. On the top rung $\hat{L}_+$ gives zero, and $m_l = l$. So $\Theta' = l\,\frac{\cos\theta}{\sin\theta}\,\Theta$, and the solution is
$$ \psi_{l,l} \propto \sin^l\theta\;e^{il\phi} . $$ {#eq:agm-top-function}
For a large $l$ this function lives close to the equator, $\theta = 90°$. That is what you expect of something that runs around the axis $z$. All the other functions of the column come from this one, step by step with $\hat{L}_-$.

::: example ex:agm-l-one-functions (The three functions with $l = 1$)
Start from the top and go down.

*Top.* The function is $\sin\theta\,e^{i\phi}$. Its square, added up over all directions, is $2\pi\int_0^\pi \sin^3\theta\,\mathrm{d}\theta = 8\pi/3$. So the factor for the norm is $\sqrt{3/8\pi}$. Most books put a minus sign in front of it, and we do the same. It changes no probability.

*One step down.* By @eq:agm-ladder-angles
$$ \hat{L}_-\,\bigl(\sin\theta\,e^{i\phi}\bigr) = \hbar\,e^{-i\phi}\,\bigl(-\cos\theta - \cos\theta\bigr)\,e^{i\phi} = -2\hbar\cos\theta . $$
By @eq:agm-roots the step has the factor $\hbar\sqrt2$. Divide by it, and the next function is $2\sqrt{3/8\pi}\,\cos\theta/\sqrt2 = \sqrt{3/4\pi}\,\cos\theta$.

*One more step.* In the same way you get $\sqrt{3/8\pi}\,\sin\theta\,e^{-i\phi}$. The next step gives zero.
$$ \psi_{1,\pm 1} = \mp\sqrt{\frac{3}{8\pi}}\,\sin\theta\,e^{\pm i\phi} , \qquad \psi_{1,0} = \sqrt{\frac{3}{4\pi}}\,\cos\theta . $$ {#eq:agm-l-one}

*Look back.* Multiply by $r$, and these are $x + iy$, $z$ and $x - iy$, up to a factor. We met them in @ex:agm-three-functions before we had a ladder.
:::

## What goes wrong with one half

Try the same for $l = \frac12$. By @eq:agm-top-function the top function is $\sqrt{\sin\theta}\,e^{i\phi/2}$. After a full turn it has the opposite sign. That is enough to rule it out. But there is a second reason, and it does not need the full turn. Step down once:
$$ \hat{L}_-\,\bigl(\sqrt{\sin\theta}\,e^{i\phi/2}\bigr) = -\hbar\,\frac{\cos\theta}{\sqrt{\sin\theta}}\,e^{-i\phi/2} . $$ {#eq:agm-half-step}
By the rules of the ladder this should be the bottom rung, and the next step should give zero. By symmetry the bottom rung is $\sqrt{\sin\theta}\,e^{-i\phi/2}$. The two do not agree. The function we got even becomes infinite at both poles. The ladder breaks in the middle.

The poles also decide about all other numbers. Take $m_l = 0$ and any number $l$ in the equation for $\hat{L}^2$. You can always find a solution that is smooth at the north pole. Follow it down to the south pole. If $l$ is a whole number, it arrives there with a finite value. If not, it runs off to infinity, @fig:agm-poles. These solutions are the Legendre functions (math3:N4, Chapter 8).

::: figure fig:agm-poles {fig=q2-07-poles width=0.85}
Solutions with $m_l = 0$ that start with the value 1 at the north pole, against the angle $\theta$. For $l = 1$ and $l = 2$ they end at $-1$ and $+1$. For $l = 1.2$ and $l = 1.8$ they become infinite at the south pole.
:::

So the question of the opening has its answer. A molecule in space has $l = 0, 1, 2, 3, \dots$, and nothing in between. The first line goes from $l = 1$ to $l = 0$, the second from 2 to 1. The list is short for two reasons. The components do not commute, and a full turn leads back to the start.

::: check chk:agm-angles
1. A state has the wave function $\sin\theta\cos\theta\,e^{i\phi}$. What is $L_z$? Test with $\hat{L}_+$ whether it is the top of a ladder.
2. Which of these can be wave functions on a ring: $\cos 2\phi$, $\cos\frac{\phi}{2}$, $\sin^2\phi$, $\phi$?
3. A particle has the state $\lvert 1, 0\rangle$. Where do you find it more often, near the poles or near the equator? Is it at rest there?
:::
