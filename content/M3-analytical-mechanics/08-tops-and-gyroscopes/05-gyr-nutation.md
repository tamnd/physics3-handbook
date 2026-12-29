---
title: Nutation
---

The opening top nods as it goes round, and the end of its spindle draws a ring of arches. @sec:gyr-effective found the two tilts between which the axis swings, and @sec:gyr-precession found the special start with no swing at all. This section follows the axis between the two: the shape of its path, the small fast nod of a fast top, and the top that stands upright and seems not to move.

## Loops, cusps and waves

While the tilt swings, the axis also goes round. Its rate follows from $p_\phi$, by @eq:gyr-phidot. In $u = \cos\theta$ and the constants of @sec:gyr-effective,

$$ \dot\phi = \frac{b - au}{1 - u^2} . $$ {#eq:gyr-phidot-u}

The rate has the sign of $b - au$, and it changes sign only at $u = b/a$. So the place of $b/a$ against the two turning points $u_2 \le u_1$ fixes the shape of the path (@fig:gyr-paths).

- If $b/a$ lies outside the range from $u_2$ to $u_1$, $\dot\phi$ keeps its sign. The axis goes round all the time and draws waves between its two circles.
- If $b/a$ lies between $u_2$ and $u_1$, $\dot\phi$ changes sign twice in each nod. Near the upper circle the axis goes backward, so it draws loops.
- If $b/a = u_1$, $\dot\phi$ vanishes at the upper circle. The axis stops there for an instant and draws cusps.

The cusps come only at the upper circle. At a cusp $\dot\theta = 0$ and $\dot\phi = 0$, so the top is at rest there, apart from its spin. From rest the weight can only pull the centre of mass down, so the axis starts to fall, and the rest point is the highest one. A top let go at rest starts at a cusp, with $b = au_0$, and so does the opening top.

::: figure fig:gyr-paths {fig=m3-08-paths width=1}
The end of the axis of the model top seen from above, for one turn round the vertical. The top spins at 20 turns a second and starts at $30^\circ$ with $\dot\theta = 0$. (a) Started backward at $\dot\phi = \qty{-4}{rad/s}$, it swings down to $43.5^\circ$ and draws loops. (b) Let go at rest, it swings down to $38.1^\circ$ and draws cusps. (c) Started forward at $\dot\phi = \qty{3}{rad/s}$, it swings down to $33.9^\circ$ and draws waves. The dashed circles are the two turning tilts.
:::

In all three paths of @fig:gyr-paths the axis goes round in nearly the same time. The mean rate is \qty{5.64}{rad/s} for the loops, \qty{5.72}{rad/s} for the cusps and \qty{5.76}{rad/s} for the waves, and one turn takes \qty{1.11}{s}, \qty{1.10}{s} and \qty{1.09}{s}. The slow steady rate at $30^\circ$ is \qty{5.78}{rad/s}. The start changes the size of the nod and the shape of the path, but the mean precession by only a few percent. A start forward at the slow rate itself gives no nod at all, the steady precession of @sec:gyr-precession.

## The nod of a fast top

A fast top let go at rest dips only a little, as @ex:gyr-let-go found. For a small dip the motion can be found in closed form. Write $x = u_0 - u$ for the drop of $\cos\theta$ below its start. With $b = au_0$ and $\alpha = \beta u_0$, the cubic of @ex:gyr-let-go is $f = x\left[\beta(1 - u^2) - a^2x\right]$. For small $x$, $1 - u^2$ stays close to $\sin^2\theta_0$, and

$$ \dot x^2 = x\left(\beta\sin^2\theta_0 - a^2x\right) . $$

This is solved by a harmonic swing,

$$ x = \frac{\Delta}{2}\left(1 - \cos at\right) , \qquad \Delta = \frac{\beta\sin^2\theta_0}{a^2} , $$ {#eq:gyr-fast-nod}

as you can check by putting it in. So the fast top nods at the angular frequency $a = I_3\omega_3/I_1$, the rate of the free wobble of @sec:rgd-free-top. Its period is $T_\theta = 2\pi I_1/(I_3\omega_3)$. The depth $\Delta$ in $u$ is the dip $2I_1\,mgl\sin\theta_0/(I_3\omega_3)^2$ in angle, the rule of @ex:gyr-let-go.

Put $x$ into @eq:gyr-phidot-u, where $b - au = ax$ and $1 - u^2 \approx \sin^2\theta_0$:

$$ \dot\phi = \frac{\beta}{2a}\left(1 - \cos at\right) = \frac{mgl}{I_3\omega_3}\left(1 - \cos at\right) . $$

The rate swings between $0$ at the cusps and twice its mean, and its mean is the slow rate $mgl/(I_3\omega_3)$ of M1. The end of the axis moves along the circle by $\phi\sin\theta_0$ and drops by $x/\sin\theta_0$, both in units of the length of the spindle. Its path is a cycloid, the curve drawn by a point on the rim of a rolling wheel.

For the model top at 100 turns a second, this gives a nod every \qty{0.0250}{s} and a dip of $0.237^\circ$. The exact values are \qty{0.0252}{s} and $0.240^\circ$. The axis nods forty times a second by a quarter of a degree, too fast and too small for the eye. A real top also rubs at its tip. The friction damps the nod within a few seconds, and what is left is the steady precession of @sec:gyr-precession. So the nod of a top comes from its start, and friction takes it away.

## The sleeping top

Spin a top fast and set it down upright. It stands still, and its spin is so smooth that it seems not to turn. Such a top is a **sleeping top**. Its axis stays at $\theta = 0$, where $L_z$ and $\mathbf{L}\cdot\mathbf{e}_3$ are the same, so $p_\phi = p_\psi$. Is the upright place stable? @sec:gyr-effective saw that the barrier at $\theta = 0$ drops out when $p_\phi = p_\psi$. Then $(1 - \cos\theta)/\sin\theta = \tan(\theta/2)$, and @eq:gyr-veff becomes

$$ V(\theta) = \frac{p_\psi^2}{2I_1}\tan^2\frac{\theta}{2} + mgl\cos\theta \approx mgl + \left(\frac{p_\psi^2}{8I_1} - \frac{mgl}{2}\right)\theta^2 $$

for a small tilt. The spin makes a well of the upright place, and the weight makes a hill. The well wins when the bracket is positive (@fig:gyr-sleeping):

$$ I_3^2\omega_3^2 > 4I_1\,mgl . $$ {#eq:gyr-sleeping}

This is @eq:gyr-least-spin at $\theta = 0$. A top that spins fast enough sleeps, and a slower one cannot stand.

::: figure fig:gyr-sleeping {fig=m3-08-sleeping width=1}
The sleeping top. (a) The effective potential $V - mgl$ of the model top with $p_\phi = p_\psi$, at 20, 12.87 and 10 turns a second. At 20 turns the upright place is the bottom of a well. At 12.87 turns it is flat near $\theta = 0$, and at 10 turns it is the top of a hill. (b) The two rates at which the axis of the upright top circles after a small push, plotted against the spin. They meet at \qty{80.86}{rad/s}. Below that spin there is no circling at a fixed size, and the dashed line gives the rate at which the tilt grows.
:::

Near the vertical a push sets the axis circling. In general the motion is a sum of two circles, gone round at the two roots of $I_1\dot\phi^2 - I_3\omega_3\dot\phi + mgl = 0$, the rates of @eq:gyr-two-rates at $\theta = 0$. When the spin falls below the limit, the roots become complex. The axis then circles at $I_3\omega_3/2I_1$, and the tilt grows as $\mathrm{e}^{\gamma t}$, with

$$ \gamma = \frac{\sqrt{4I_1\,mgl - I_3^2\omega_3^2}}{2I_1} . $$

A real top loses its spin slowly to friction. It sleeps while the spin is above the limit. As the spin passes the limit, the top wakes: its axis starts to wobble, the wobble grows, and the top leans over into a nod and a precession at a large tilt. A little later it falls.

::: example ex:gyr-sleeping (When the model top wakes)
*Problem.* Find the least spin at which the model top of @ex:gyr-model-top can sleep. At 20 turns a second, find the two rates at which its axis circles near the vertical. At 10 turns a second, find how fast a small tilt grows.

*Estimate.* @ex:gyr-top-precession found $\omega_\mathrm{min} = \qty{75.25}{rad/s}$ at $30^\circ$, and @eq:gyr-least-spin grows as $\sqrt{\cos\theta}$. At $\theta = 0$ the limit should be a few percent higher, about \qty{81}{rad/s}, or 13 turns a second.

*Solution.* With $I_1 = \qty{5.625e-5}{kg m^2}$, $mgl = \qty{0.01471}{J}$ and $I_3 = \qty{2.250e-5}{kg m^2}$, @eq:gyr-sleeping gives
$$ \omega_3 > \frac{2\sqrt{I_1\,mgl}}{I_3} = \frac{2\sqrt{8.274\times10^{-7}}}{2.250\times10^{-5}}\ \unit{rad/s} = \qty{80.86}{rad/s} , $$
or 12.87 turns a second. At 20 turns a second $I_3\omega_3 = \qty{2.827e-3}{kg m^2/s}$, and the roots of $I_1\dot\phi^2 - I_3\omega_3\dot\phi + mgl = 0$ are \qty{5.89}{rad/s} and \qty{44.37}{rad/s}. At 10 turns a second $I_3^2\omega_3^2 = \qty{2.00e-6}{kg^2 m^4/s^2}$, below $4I_1\,mgl = \qty{3.31e-6}{kg^2 m^4/s^2}$. Then $\gamma = \qty{10.2}{s^-1}$, so a small tilt grows by a factor $\mathrm{e}$ every \qty{0.098}{s}.

*Check.* The ratio of the limit to $\omega_\mathrm{min}$ at $30^\circ$ is $80.86/75.25 = 1.075 = 1/\sqrt{\cos30^\circ}$, as it must be. The units agree: $I_1\,mgl$ is in $\unit{kg^2 m^4/s^2}$, its root over $I_3$ is in $\unit{s^-1}$. At the limit the two rates meet at $I_3\omega_3/2I_1 = \qty{16.2}{rad/s}$.
:::

A top that sleeps at the vertical can also lean. @eq:gyr-least-spin says that a tilted top needs less spin for a steady precession, by the factor $\sqrt{\cos\theta}$, so the upright place is the hardest one to hold. A top that has just woken has too little spin to stand, but it can still go round at a lean.

::: check chk:gyr-nutation
1. The model top spins at 20 turns a second and starts at $30^\circ$ with $\dot\theta = 0$ and $\dot\phi = \qty{-1}{rad/s}$. Does its axis draw loops, cusps or waves?
2. Why can a cusp come only at the upper circle of the path, never at the lower one?
3. The model top sleeps at 20 turns a second, and friction halves its spin every \qty{40}{s}. How long after the start does it wake?
:::
