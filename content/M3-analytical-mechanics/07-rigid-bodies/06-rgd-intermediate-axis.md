---
title: The middle axis
---

Spun about its long edge or across its screen, the phone only wobbles. Spun about its short edge, it turns over. @sec:rgd-kinetic-energy saw this in the paths of $\mathbf{L}$, but it could not say how fast a toss leaves the middle axis. Euler's equations give the rate with a few lines of algebra. They also give the time between two flips, and they explain a nut that turned over in space.

## Small wobbles

Let a free body spin at the rate $\Omega$ about one principal axis $k$, with small parts $\eta_i$ and $\eta_j$ about the other two. Take $i$, $j$, $k$ in the cyclic order of 1, 2, 3. The rate of $\omega_k$ in @eq:rgd-euler is a product of two small parts, so to first order $\omega_k$ stays at $\Omega$. The other two equations become

$$ I_i\dot\eta_i = (I_j - I_k)\,\Omega\,\eta_j , \qquad I_j\dot\eta_j = (I_k - I_i)\,\Omega\,\eta_i . $$

Take the time derivative of the first and put in the second:

$$ \ddot\eta_i = -\Omega^2\,\frac{(I_k - I_i)(I_k - I_j)}{I_iI_j}\,\eta_i , $$ {#eq:rgd-wobble}

and the same for $\eta_j$. If $I_k$ is the largest or the smallest moment, both factors on top have the same sign. The fraction is then positive, and the small parts swing like a spring, at the angular frequency $\Omega$ times its square root. If $I_k$ is the middle moment, the two factors have opposite signs. The small parts then grow, as a shift from an unstable balance does in @sec:sml-stability.

::: derivation der:rgd-growth (The growth rate about the middle axis)
Let $I_1 < I_2 < I_3$ and spin the body about axis 2, so $k = 2$, $i = 3$ and $j = 1$. Then $(I_k - I_i)(I_k - I_j) = (I_2 - I_3)(I_2 - I_1)$, which is less than zero. So @eq:rgd-wobble reads $\ddot\eta = \lambda^2\eta$ with
$$ \lambda = \Omega\sqrt{\frac{(I_2 - I_1)(I_3 - I_2)}{I_1I_3}} , $$ {#eq:rgd-growth}
a real number greater than zero. Its solutions are $\eta = A\,\mathrm{e}^{\lambda t} + B\,\mathrm{e}^{-\lambda t}$. Unless the start is tuned to make $A = 0$ exactly, the first term grows without limit while the equations stay linear.
:::

This is the **intermediate axis theorem**, also called the tennis racket theorem. A free body with three different moments spins stably about the axis of its largest moment and about the axis of its least moment. About the middle axis it is unstable. Nothing in the proof needs air, friction or a flexible body.

For the phone at $\Omega = \qty{10}{rad/s}$, @eq:rgd-wobble gives a wobble at \qty{7.85}{rad/s} about axis 1, with a period of \qty{0.80}{s}. About axis 3 it wobbles at \qty{9.85}{rad/s}, with a period of \qty{0.64}{s}. About axis 2, @eq:rgd-growth gives $\lambda = \qty{7.77}{s^-1}$. The wobble grows by the factor e every \qty{0.129}{s}, and tenfold in \qty{0.30}{s} (@fig:rgd-wobbles).

::: figure fig:rgd-wobbles {fig=m3-07-wobbles interactive=rgd-tennis-racket width=1}
The phone spun at \qty{10}{rad/s} about each axis in turn, with \qty{0.10}{rad/s} about each of the other two. (a) About axis 1 the two small parts swing with a period of \qty{0.80}{s}. (b) About axis 2 they grow, and the dashed lines are the solutions of the linear equations, which grow as $\mathrm{e}^{\lambda t}$. (c) About axis 3 they swing with a period of \qty{0.64}{s}.
:::

::: example ex:rgd-opening-growth (How the opening toss leaves its axis)
*Problem.* The toss of @fig:rgd-opening starts with $\boldsymbol\omega = (0.10, 10, 0.10)\,\unit{rad/s}$. Split the start into a growing and a shrinking part, and find when $\omega_1$ reaches one tenth of $\Omega$.

*Estimate.* A wobble of \qty{0.1}{rad/s} must grow tenfold to reach \qty{1}{rad/s}, which takes \qty{0.30}{s}.

*Solution.* Put $\eta_1 = r\,\eta_3$ and $\eta \propto \mathrm{e}^{\lambda t}$ into the equation for $\eta_1$. This gives $r = (I_2 - I_3)\Omega/(I_1\lambda) = -1.256$. The shrinking part has $r = +1.256$. Write $\eta_3 = G + D$ and $\eta_1 = -1.256\,(G - D)$, with $G$ the growing part and $D$ the shrinking part. At the start $G = \tfrac12(0.10 - 0.10/1.256) = \qty{0.0102}{rad/s}$ and $D = \qty{0.0898}{rad/s}$. So nine tenths of the start shrinks. The growing part of $\omega_1$ starts at $1.256\times\qty{0.0102}{rad/s} = \qty{0.0128}{rad/s}$ and reaches \qty{1}{rad/s} after $\ln(78.1)/\lambda = \qty{0.561}{s}$.

*Check.* The full solution also reaches $\lvert\omega_1\rvert = \qty{1}{rad/s}$ at \qty{0.561}{s}. At \qty{0.50}{s} the linear and the full solutions give \qty{-0.6222}{rad/s} and \qty{-0.6217}{rad/s}. The estimate was too early by almost a factor of two, because it put the whole start into the growing part.
:::

The growing part has a fixed ratio of $L_1$ to $L_3$. With $L_i = I_i\eta_i$ that ratio is $-1.256\,I_1/I_3 = -0.242$ for the phone. The crossing curves of @eq:rgd-separatrix lie in the planes $L_1/L_3 = \pm0.242$. So the wobble grows along one of the two crossing planes and shrinks along the other.

## The time between flips

The linear equations hold until the wobble is as large as $\Omega$. Then $\omega_2$ falls through zero, and $\mathbf{L}$ runs along a crossing curve to the far end of axis 2. There the body spins the other way round, and the wobble shrinks, then grows again. The path stays close to the crossing curves, so the same thing happens at each end. The time between two flips is twice the time that the wobble needs to grow from its small start.

The exact time follows from the elliptic functions of Jacobi [@landau1976, §37]. For a start close to axis 2 it comes to

$$ T \approx \frac{2}{\lambda}\ln\frac{4}{k'} , \qquad k' = \varepsilon\sqrt{\frac{I_3(I_3 - I_1)}{I_2(I_2 - I_1)}} , $$ {#eq:rgd-flip-time}

where the start has a wobble $\varepsilon\Omega$ about axis 3 only. For the phone $k' = 1.267\,\varepsilon$. A wobble $\varepsilon\Omega$ about axis 1 only gives $k' = \varepsilon\sqrt{I_1(I_3 - I_1)/\bigl(I_2(I_3 - I_2)\bigr)}$, which is $1.009\,\varepsilon$. A mix of the two can give a smaller $k'$, since their effects partly cancel. The opening toss, with one percent about each axis, has $k' = 0.00767$. Then @eq:rgd-flip-time gives $T = \qty{1.610}{s}$, the \qty{1.61}{s} of @fig:rgd-opening.

::: figure fig:rgd-flip {fig=m3-07-flip width=0.8}
The time between two flips of the phone spun at \qty{10}{rad/s} about axis 2, against the start wobble $\varepsilon$. The solid lines are exact, for a wobble about axis 3 and about axis 1. The dashed line is @eq:rgd-flip-time. Each tenfold drop in $\varepsilon$ adds the same \qty{0.59}{s}.
:::

The logarithm is the surprise of @fig:rgd-flip. A wobble of ten percent about axis 3 gives a flip every \qty{0.89}{s}, and one of a tenth of a percent gives \qty{2.07}{s}. A throw a hundred times more careful only delays the flip a little more than twice. That is why the flip seems certain, however well you throw. Both $T$ and $1/\lambda$ scale as $1/\Omega$. So the number of turns between flips depends only on the shape of the body and on $\varepsilon$. The opening toss makes $\Omega T/2\pi = 2.56$ turns end over end between two flips, at any rate.

## A wing nut in space

In 1985 the cosmonaut Vladimir Dzhanibekov was working aboard the space station Salyut 7. He unscrewed a wing nut, which spun off the end of its bolt and floated away across the cabin. It turned about its thread many times and then suddenly turned over. A few turns later it turned back again, and so on, again and again [@mardesic2020].

The thread is the middle axis of a wing nut. Its two wings stick out on opposite sides along one line. The moment about that line is the least, since all the mass sits close to it. The moment about the axis across both the line and the thread is the largest, since the wings are far from it too. The moment about the thread is in between, and close to the largest. On Earth the nut would hit the floor long before its first flip. In the station it flew freely for long enough. Its flips are those of @fig:rgd-opening.

## The paths on the ellipsoid

The paths of @fig:rgd-ellipsoid now come with a speed. The small loops round axes 1 and 3 are the wobbles of @eq:rgd-wobble, run once in each period. Near axis 2 the path follows a crossing curve, and there the motion is slow, because the wobble grows from a small start. It then runs along the curve to the far end of axis 2 in a short time. That is why @fig:rgd-opening shows long stretches of steady spin, and short bursts in between.

In the moving version of @fig:rgd-ellipsoid, you keep $2K$ and set $L$. Below $L^2 = 2KI_2$ the path is a loop round axis 1, and above it a loop round axis 3. Close to the crossing curves the dot on the path lingers near the ends of axis 2 and then hurries along the curve.

A real body can also lose energy, through a flexing part or a liquid inside. For a given $L$ it then slides from loop to loop toward axis 3, as @sec:rgd-kinetic-energy found. So for a body that flexes only axis 3 is stable. A spin about axis 1 slowly goes over into a spin about axis 3. The middle axis is unstable for every body, rigid or not.

::: check chk:rgd-intermediate-axis
1. The book of @ex:rgd-book is tossed at \qty{5.0}{rad/s} across its cover. Find $\lambda$, and the time in which a small wobble grows tenfold.
2. At the same $\Omega$, which spin of the phone wobbles faster, the one about axis 1 or the one about axis 3?
3. The phone is tossed at \qty{20}{rad/s} with the same shares of wobble as the opening toss. How long is it between two flips?
4. You make the start wobble a hundred times smaller. At \qty{10}{rad/s}, by how much does the flip come later?
:::
