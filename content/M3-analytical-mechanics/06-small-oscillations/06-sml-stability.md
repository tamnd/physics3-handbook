---
title: Stable and unstable balances
---

So far every balance in this chapter was a minimum of $U$. The bead on a turning hoop is not so kind. Above the rate $\Omega_\mathrm{c} = \sqrt{g/R}$ it can rest at the bottom, where the effective potential has a hump. Chapter 1 saw that it then runs away (@sec:cns-dalembert). The quadratic Lagrangian holds near such a balance too, and it says how fast the bead leaves. This section reads stability off the signs of the values $\omega^2$ and follows the bead as it leaves. Then it looks at the fork where the bottom changes its nature.

## The sign of the frequency squared

@der:sml-real-frequencies showed that $\omega^2$ is real for any symmetric $\mathsf{K}$. Its sign follows $\mathsf{K}$. If $U$ falls along some shape, the quotient @eq:sml-quotient is less than zero for that shape. The lowest $\omega^2$ is at most that quotient, by @sec:sml-modes, so it is less than zero too. Write it as $\omega^2 = -\gamma^2$ with $\gamma > 0$. A cosine no longer solves the equation of that mode, $\ddot\zeta = \gamma^2\zeta$, but two exponentials do:

$$ \boldsymbol\eta(t) = \mathbf{a}\left(C\,\mathrm{e}^{\gamma t} + D\,\mathrm{e}^{-\gamma t}\right) . $$ {#eq:sml-runaway}

Almost every start has $C \neq 0$. The shift then grows by a factor e in each time $1/\gamma$, until it is too large for the quadratic Lagrangian. So if every $\omega^2$ is greater than zero, which means that $\mathsf{K}$ is positive, the balance is a [[stable-equilibrium|stable balance]]. One value below zero is enough to make it unstable. A value of zero is left to the terms of higher order.

The number of values below zero counts the directions in which the system can fall off the balance. It is the same in all coordinates, because $U$ falls along the same motions however they are described. The bottom of the hoop has none below $\Omega_\mathrm{c}$ and one above it. The top of the hoop has one at every rate, with $\omega^2 = -(\Omega_\mathrm{c}^2 + \Omega^2)$ from @eq:lag-hoop-omega. A value of exactly zero sits on the edge between the two.

## The bead leaves the bottom

At the bottom of the hoop @eq:lag-hoop-omega gives $\omega^2 = \Omega_\mathrm{c}^2 - \Omega^2$. Above $\Omega_\mathrm{c}$ this is less than zero, with the growth rate $\gamma = \sqrt{\Omega^2 - \Omega_\mathrm{c}^2}$.

::: example ex:sml-hoop-runaway (The hoop at one and a half times its fork)
*Problem.* The hoop of @lab:noe-turning-hoop has $R = \qty{0.12}{m}$. It turns at $\Omega = 1.5\,\Omega_\mathrm{c}$, with $g = \qty{9.81}{m/s^2}$. A bead is held \qty{1.0}{mm} along the wire from the bottom, at rest on the hoop, and let go. How fast does it leave the bottom? Where can it swing instead, and how fast?

*Solution.* $\Omega_\mathrm{c} = \sqrt{g/R} = \qty{9.04}{rad/s}$ and $\Omega = \qty{13.56}{rad/s}$. At the bottom $\gamma^2 = \Omega^2 - \Omega_\mathrm{c}^2 = 1.25\,\Omega_\mathrm{c}^2$, so $\gamma = 1.118\,\Omega_\mathrm{c} = \qty{10.11}{rad/s}$. The shift grows by a factor e every \qty{0.099}{s}. The bead starts at $\theta_0 = \qty{1.0}{mm}/\qty{120}{mm} = \qty{0.0083}{rad}$ with no speed, so $C = D = \theta_0/2$ and
$$ \theta = \theta_0\cosh\gamma t . $$
It reaches \qty{0.1}{rad} when $\cosh\gamma t = 12$, at $t = \qty{0.314}{s}$, and \qty{0.2}{rad} when $\cosh\gamma t = 24$, at $t = \qty{0.383}{s}$.

The tilted balances sit at $\cos\theta_\mathrm{b} = (\Omega_\mathrm{c}/\Omega)^2 = 0.444$, so $\theta_\mathrm{b} = 63.6^\circ$. There @eq:lag-hoop-omega gives $\omega = \Omega\sin\theta_\mathrm{b} = (\qty{13.56}{rad/s})(0.896) = \qty{12.15}{rad/s}$, with the period \qty{0.517}{s}. On a hoop at rest the bead would swing with the period $2\pi/\Omega_\mathrm{c} = \qty{0.695}{s}$.

*Check.* A numerical solution of the full equation of motion gives \qty{0.199}{rad} at \qty{0.383}{s}, within 1 percent of the cosh. The two rates obey $\omega^2 = \gamma^2(1 + \Omega_\mathrm{c}^2/\Omega^2)$, since $\Omega^2\sin^2\theta_\mathrm{b} = \Omega^2 - \Omega_\mathrm{c}^4/\Omega^2$. Here $1.25 \times 1.444 = 1.806$, and $\sqrt{1.806}\,\Omega_\mathrm{c} = \qty{12.15}{rad/s}$.
:::

::: figure fig:sml-runaway {fig=m3-06-runaway width=1}
The bead of @ex:sml-hoop-runaway, let go \qty{1.0}{mm} from the bottom of a hoop of \qty{0.12}{m} that turns at $1.5\,\Omega_\mathrm{c}$. (a) The first \qty{0.55}{s}. The cosh of the quadratic Lagrangian (dashed) and the full motion agree within 1 percent up to about \qty{0.25}{rad}. Then the full motion falls behind. (b) The full motion over \qty{3}{s}. With no friction the bead swings past the tilted balance at $63.6^\circ$ (dashed) to $96^\circ$, and comes back to where it started every \qty{1.38}{s}.
:::

@fig:sml-runaway (b) shows what happens next. With no friction the bead does not stop at the tilted balance. It keeps the energy function of @sec:noe-energy, which it had at the bottom. So it swings out to $96^\circ$ and back to where it started, \qty{1.0}{mm} from the bottom. The quadratic Lagrangian about the bottom only describes the first \qty{0.4}{s}, and the one about the tilted balance only describes small swings about it. Friction would take the large swing away and leave the bead in the hollow, where it would swing at \qty{12.15}{rad/s} as it settles.

## Through the fork

Near $\Omega_\mathrm{c}$ the bottom and the tilted balances are all shallow, and their frequencies go to zero. How they do so is the same for every fork with a mirror symmetry, and the terms of fourth order decide it.

::: derivation der:sml-fork (The frequencies near a fork)
Expand @eq:lag-hoop-ueff to the fourth order in $\theta$, with $\cos\theta \approx 1 - \theta^2/2 + \theta^4/24$ and $\sin^2\theta \approx \theta^2 - \theta^4/3$:
$$ U_\mathrm{eff} \approx -mgR + \tfrac12 u_2\theta^2 + \tfrac14 u_4\theta^4 , \qquad u_2 = mR^2(\Omega_\mathrm{c}^2 - \Omega^2) , \quad u_4 = \tfrac16 mR^2(4\Omega^2 - \Omega_\mathrm{c}^2) . $$
Near the fork $u_4 \approx \tfrac12 mR^2\Omega_\mathrm{c}^2$, which is greater than zero. The curvature at the bottom is $u_2$. For $u_2 < 0$ new balances appear where $u_2 + u_4\theta^2 = 0$, and there the curvature is $u_2 + 3u_4\theta^2 = -2u_2$. Divide by $mR^2$:
$$ \omega^2_\text{bottom} = \Omega_\mathrm{c}^2 - \Omega^2 , \qquad \omega^2_\text{tilted} \approx 2\,(\Omega^2 - \Omega_\mathrm{c}^2) . $$ {#eq:sml-fork}
:::

The new balances swing with twice the $\omega^2$ that the bottom loses. Only $u_2$ and $u_4$ entered, so the factor 2 holds for any potential that is the same for $\theta$ and $-\theta$, with $u_4 > 0$. @fig:sml-fork (a) shows it: the curve of the tilted balances leaves $\Omega_\mathrm{c}$ twice as steeply as the curve of the bottom. The exact curve of the tilted balances is $\Omega^2 - \Omega_\mathrm{c}^4/\Omega^2$, and the factor 2 holds only close to the fork.

::: figure fig:sml-fork {fig=m3-06-fork width=1}
The fork of the turning hoop. (a) The value $\omega^2$ of each balance, in units of $\Omega_\mathrm{c}^2$, against the rate. Solid lines are stable and dashed lines are unstable. The bottom falls through zero at $\Omega_\mathrm{c}$, the tilted balances rise from there twice as steeply, and the top is always unstable. The dots mark @ex:sml-hoop-runaway. (b) The period of swings at $\Omega = \Omega_\mathrm{c}$ on a hoop of \qty{0.12}{m}, against their amplitude. It falls as one over the amplitude, far above the \qty{0.695}{s} of a hoop at rest.
:::

At $\Omega_\mathrm{c}$ itself $u_2 = 0$, and near the bottom the potential is $U_\mathrm{eff} - U_\mathrm{eff}(0) \approx \tfrac18 mR^2\Omega_\mathrm{c}^2\theta^4$. There is no small oscillation at all, because there is no quadratic term. The bead still swings, but its period depends on its amplitude $A$. The energy gives $\dot\theta = \tfrac12\Omega_\mathrm{c}\sqrt{A^4 - \theta^4}$, and a full swing of four quarters takes

$$ T = \frac{8}{A\,\Omega_\mathrm{c}}\int_0^1\frac{\mathrm{d}u}{\sqrt{1 - u^4}} = \frac{10.49}{A\,\Omega_\mathrm{c}} . $$ {#eq:sml-quartic}

For the hoop of \qty{0.12}{m} and $A = \qty{0.20}{rad}$ this gives $T = \qty{5.80}{s}$, eight times the period of the hoop at rest, and a full solution gives \qty{5.82}{s}. Halve the amplitude and the period doubles, as @fig:sml-fork (b) shows. Near the fork a bead is slow to settle and slow to respond. That is why the lab of Chapter 4 warned that the fork is the hardest part to see.

## A balance held by shaking

The top of a pendulum on a fixed pivot has $\omega^2 = -g/l$. Shake the pivot up and down fast enough, though, and the bob can stand upright. Let the pivot move as $a\cos\omega_\mathrm{d}t$, with a small amplitude $a$ and a high angular frequency $\omega_\mathrm{d}$. Averaged over the fast shake, the bob feels an extra potential that grows with the square of $a\omega_\mathrm{d}$, the top speed of the pivot. For a bob on a light rod of length $l$ the top becomes stable if [@landau1976, §30]

$$ a^2\omega_\mathrm{d}^2 > 2gl . $$

For $l = \qty{0.20}{m}$ and $a = \qty{1.0}{cm}$ this needs $\omega_\mathrm{d} > \qty{198}{rad/s}$, a shake of \qty{31.5}{Hz}. The device is often called Kapitza's pendulum. The method of this chapter cannot find this balance. The Lagrangian of a shaken pendulum depends on the time, so it has no fixed $\mathsf{K}$. The average over the fast motion is a different tool.

::: check chk:sml-stability
1. At a balance, $\mathsf{M}$ is the unit matrix and $\mathsf{K}$ has the rows $(2, 0)$ and $(0, -3)$, in units of $\mathrm{s^{-2}}$. Is it stable? Which shape grows, and at which rate?
2. At $\Omega = 2\,\Omega_\mathrm{c}$, find the growth rate at the bottom of the hoop and the frequency at the tilted balances, both in units of $\Omega_\mathrm{c}$.
3. Why does the bead of @ex:sml-hoop-runaway not stop at $63.6^\circ$?
4. Why does a value $\omega^2 = 0$ at a balance not settle whether it is stable?
:::
