---
title: Steady precession
---

The opening top nods as it goes round. With the right start, a top can also go round at a fixed tilt, with no nod at all. This motion is the simplest one the heavy top has. It gives the rate of M1, tells when that rate holds, and answers the prediction of @fig:gyr-predict.

## The condition

Let the tilt stay at $\theta$, so $\dot\theta = \ddot\theta = 0$. By @eq:gyr-phidot, $\dot\phi$ then stays the same too, and the axis goes round at a steady rate. Divide @eq:gyr-theta by $\sin\theta$:

$$ I_1\cos\theta\,\dot\phi^2 - I_3\omega_3\,\dot\phi + mgl = 0 . $$ {#eq:gyr-steady}

A tilt can be kept at any rate that solves this quadratic in $\dot\phi$, and only at those. Such a motion is the **steady precession** of the top. For $\theta < 90^\circ$ the two roots are

$$ \dot\phi_\pm = \frac{I_3\omega_3 \pm \sqrt{I_3^2\omega_3^2 - 4I_1\,mgl\cos\theta}}{2I_1\cos\theta} . $$ {#eq:gyr-two-rates}

They are real only when the spin is large enough,

$$ \omega_3 \ge \omega_\mathrm{min} = \frac{2\sqrt{I_1\,mgl\cos\theta}}{I_3} . $$ {#eq:gyr-least-spin}

A slower top cannot go round steadily at that tilt, and it must nod. For $\theta > 90^\circ$, with the centre of mass below the tip, $\cos\theta < 0$ and two real roots of opposite sign always exist.

## A fast top

For most tops the spin is far above $\omega_\mathrm{min}$, and $I_3^2\omega_3^2 \gg 4I_1\,mgl\cos\theta$. Expand the root of @eq:gyr-two-rates to first order, and the two rates become

$$ \dot\phi_- \approx \frac{mgl}{I_3\omega_3} , \qquad \dot\phi_+ \approx \frac{I_3\omega_3}{I_1\cos\theta} . $$ {#eq:gyr-fast-top}

The slow rate is the one of M1, which falls as the spin grows and does not depend on the tilt. The fast rate grows with the spin, and $g$ has dropped out of it, since it is the wobble of the free top in @eq:rgd-space-wobble. In the fast precession $\mathbf{L}$ has the part $I_3\omega_3$ along the axis and the part $I_1\dot\phi_+\sin\theta = I_3\omega_3\tan\theta$ across it. So $\mathbf{L}$ points straight up, with $L = I_3\omega_3/\cos\theta$, and $\dot\phi_+ = L/I_1$. The product of the two roots is $mgl/(I_1\cos\theta)$, whatever the spin, so the faster the fast rate, the slower the slow one.

@fig:gyr-rates draws both rates against the spin for the model top at $30^\circ$. They meet at $\omega_\mathrm{min}$ and part from there, one up and one down. Above a few times $\omega_\mathrm{min}$ each follows its straight line of @eq:gyr-fast-top on these scales.

::: figure fig:gyr-rates {fig=m3-08-rates width=0.75}
The two rates of steady precession of the model top at $30^\circ$, against its spin, on logarithmic scales. The slow rate falls and the fast rate rises. Below $\omega_\mathrm{min} = \qty{75.2}{rad/s}$ there is no steady precession. Dotted lines show the limits $mgl/(I_3\omega_3)$ and $I_3\omega_3/(I_1\cos\theta)$. The dots mark the top at 100 turns a second.
:::

::: example ex:gyr-top-precession (The precession of the model top)
*Problem.* The top of @ex:gyr-model-top spins at 100 turns a second with its axis at $30^\circ$. Find both rates of steady precession and the time of one slow turn. Compare the rule of M1, and find the least spin for steady precession at this tilt.

*Estimate.* The rule of M1 gives $mgl/(I_3\omega_3) = 0.01471/0.01414 \approx \qty{1}{rad/s}$, a turn in about \qty{6}{s}. The fast rate is about $I_3\omega_3/I_1 = \qty{250}{rad/s}$, larger by $1/\cos\theta$.

*Solution.* Here $I_3\omega_3 = \qty{0.014137}{kg m^2/s}$ and $4I_1\,mgl\cos\theta = \qty{2.866e-6}{kg^2 m^4/s^2}$. @eq:gyr-two-rates gives
$$ \dot\phi_- = \qty{1.0443}{rad/s} , \qquad \dot\phi_+ = \qty{289.16}{rad/s} . $$
A slow turn takes $2\pi/\dot\phi_- = \qty{6.017}{s}$. The rule of M1 gives \qty{1.0405}{rad/s} and \qty{6.039}{s}, low by $0.36\%$, and the fast limit $\qty{290.21}{rad/s}$ is high by the same share. @eq:gyr-least-spin gives $\omega_\mathrm{min} = \qty{75.25}{rad/s}$, or 12.0 turns a second, where the two rates meet at \qty{17.4}{rad/s}.

*Check.* The product of the rates is $1.0443 \times 289.16 = \qty{301.97}{s^-2}$, and $mgl/(I_1\cos\theta)$ is the same. As the spin drops, the error of the rule grows: it is $1.5\%$ at 50 turns a second and $10\%$ at 20.
:::

## The gyroscope of M1

Why did the rule of M1 come out right, when M1 kept only the spin part $I_3\omega_3\,\mathbf{e}_3$ of the angular momentum? For a wheel on a level axle it found the rate $Mgd/(I\omega)$ (@eq:precession-rate). At $\theta = 90^\circ$ the first term of @eq:gyr-steady vanishes, and the only root is

$$ \dot\phi = \frac{mgl}{I_3\omega_3} \qquad (\theta = 90^\circ) , $$ {#eq:gyr-level}

with nothing left out. The reason is plain in @eq:gyr-omega-sum: with the axle level, the precession adds $I_1\dot\phi\,\hat{\mathbf{z}}$ to $\mathbf{L}$. That part is vertical and constant, so it changes nothing in $\mathrm{d}\mathbf{L}/\mathrm{d}t$. The bicycle wheel of @ex:bicycle-wheel-precession, the wheel of question 5 of @chk:gyr-ready, precesses steadily at \qty{0.347}{rad/s} with no correction. At other tilts the rule of M1 is the slow root for a fast top, good to the share $I_1\,mgl\cos\theta/(I_3\omega_3)^2$.

Steady precession needs the right start, the tilt at rest and $\dot\phi$ at one of the two rates. A top let go at rest has $\dot\phi = 0$ at first, so it nods between two tilts, as in @ex:gyr-let-go. Its mean rate is close to the slow one: the opening top goes round at a mean \qty{5.72}{rad/s}, against the steady \qty{5.78}{rad/s} at $30^\circ$.

Now the prediction of @fig:gyr-predict. The top that spins twice as fast goes round about half as fast, since the slow rate goes as $1/\omega_3$. A top can also go round steadily at a second rate, the fast one, which doubles with the spin. A top on a table almost always takes the slow one, since the fast one needs a hard push of its axis at the start. The faster a top spins, the more slowly it goes round. That is the second half of the answer to why a top does not fall.

::: check chk:gyr-precession
1. The model top spins at 50 turns a second at $30^\circ$. Estimate its slow rate.
2. Why does the slow rate of a fast top not depend on the tilt?
3. Find the least spin at which the model top can precess steadily at $60^\circ$.
:::
