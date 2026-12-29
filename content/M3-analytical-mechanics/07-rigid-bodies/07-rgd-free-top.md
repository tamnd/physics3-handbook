---
title: The free symmetric top
---

A coin, a plate, a thrown frisbee and the Earth have two equal moments. Such a body is a symmetric top. With $I_1 = I_2$, Euler's equations can be solved by hand, and the solution is a steady wobble. This section finds its rate, in the body and in the room. It then compares the rate for the Earth with the wobble that the pole makes.

## Two equal moments

Let $I_1 = I_2 = I$, and call $\mathbf{e}_3$ the axis of symmetry. With no torque the third of @eq:rgd-euler reads $I_3\dot\omega_3 = 0$, so $\omega_3$ stays the same. The other two become

$$ \dot\omega_1 = -\Omega_\mathrm{b}\,\omega_2 , \qquad \dot\omega_2 = \Omega_\mathrm{b}\,\omega_1 , \qquad \Omega_\mathrm{b} = \frac{I_3 - I}{I}\,\omega_3 . $$ {#eq:rgd-body-wobble}

These are the equations of a point that goes round a circle at the rate $\Omega_\mathrm{b}$. So the part of $\boldsymbol\omega$ across the axis keeps its length and turns round $\mathbf{e}_3$ at that rate, as seen from the body. This steady wobble with no torque is the **free nutation** of the body. For a flat body, with $I_3 > I$, it goes round in the same sense as the spin. For a long body, with $I_3 < I$, it goes round the other way.

## Body and space cones

How does the wobble look from the room? Split $\mathbf{L}$ into the part along $\mathbf{e}_3$ and the part across it. Across the axis the moment is $I$, so $\mathbf{L} = I\boldsymbol\omega + (I_3 - I)\,\omega_3\mathbf{e}_3$, or

$$ \boldsymbol\omega = \frac{\mathbf{L}}{I} - \frac{I_3 - I}{I}\,\omega_3\,\mathbf{e}_3 . $$ {#eq:rgd-omega-split}

So $\boldsymbol\omega$, $\mathbf{L}$ and $\mathbf{e}_3$ always lie in one plane. The axis moves as a point of the body does, with $\dot{\mathbf{e}}_3 = \boldsymbol\omega\times\mathbf{e}_3$. The second term of @eq:rgd-omega-split gives nothing in this product, so $\dot{\mathbf{e}}_3 = (\mathbf{L}/I)\times\mathbf{e}_3$. The axis goes round the fixed $\mathbf{L}$ at the rate

$$ \Omega_\mathrm{s} = \frac{L}{I} , $$ {#eq:rgd-space-wobble}

and keeps the same angle $\theta$ to it. The plane of the three vectors turns with it. So $\boldsymbol\omega$ sweeps out a cone round $\mathbf{L}$ in the room, the space cone. In the body it sweeps out a cone round $\mathbf{e}_3$, the body cone.

The two cones touch along the line of $\boldsymbol\omega$. The points of the body on that line are at rest, so the body cone rolls on the space cone without slipping (@fig:rgd-cones). This is Poinsot's picture of @sec:rgd-kinetic-energy for a body with two equal moments. The angle of $\boldsymbol\omega$ from the axis obeys $\tan\theta_\omega = (I_3/I)\tan\theta$. For a long body $\boldsymbol\omega$ lies between $\mathbf{e}_3$ and $\mathbf{L}$, and the body cone rolls round the outside of the space cone. For a flat body $\mathbf{L}$ lies between them, and the body cone rolls round the space cone with the space cone inside it.

::: figure fig:rgd-cones {fig=m3-07-cones interactive=rgd-free-top width=1}
The free symmetric top. The axis $\mathbf{e}_3$ goes round the fixed $\mathbf{L}$, and $\boldsymbol\omega$ stays in their plane. The body cone, fixed in the body round $\mathbf{e}_3$, rolls without slipping on the space cone, fixed in the room round $\mathbf{L}$. (a) A long body, $I_3 = I/2$: the body cone rolls on the outside of the space cone. (b) A flat body, $I_3 = 2I$: the body cone holds the space cone inside it.
:::

::: example ex:rgd-plate (The wobbling plate)
*Problem.* A thin plate is thrown up spinning at $\omega_3 = \qty{12}{rad/s}$ about its axis, with the axis $5.0^\circ$ from $\mathbf{L}$. Find the rate of its wobble seen from the plate and seen from the room.

*Estimate.* For a thin disc $I_3 = 2I$, so $\Omega_\mathrm{b} = \omega_3$ and the wobble in the body is as fast as the spin. In the room $\Omega_\mathrm{s} = L/I$, and $L$ is about $I_3\omega_3 = 2I\omega_3$. So the wobble seen in the room should be about twice the spin.

*Solution.* @eq:rgd-body-wobble gives $\Omega_\mathrm{b} = \qty{12}{rad/s}$. The part of $\mathbf{L}$ along the axis is $L\cos\theta = I_3\omega_3$, so $L = 2I\omega_3/\cos\theta$, and @eq:rgd-space-wobble gives
$$ \Omega_\mathrm{s} = \frac{2\omega_3}{\cos 5.0^\circ} = \qty{24.09}{rad/s} . $$
Seen from the room, the tilt of the plate goes round about twice for each turn of the plate.

*Check.* The two rates are not independent. Relative to the turning plane of the three vectors, the plate turns about $\mathbf{e}_3$ at $\omega_3 - \Omega_\mathrm{s}\cos\theta = -\Omega_\mathrm{b}$, here \qty{-12}{rad/s}. That plane turns at $\Omega_\mathrm{s}$ about $\mathbf{L}$, which adds $\Omega_\mathrm{s}\cos\theta = \qty{24}{rad/s}$ about the axis. So a mark on the rim goes round at $24 - 12 = \qty{12}{rad/s}$, which is $\omega_3$, as it must be. The tilt goes round twice as fast as the mark.
:::

## The free wobble of the Earth

The Earth is a flat symmetric top. Its moment about the axis exceeds the others by a small share, $H = (I_3 - I)/I_3 = 3.273795\times10^{-3}$ [@petit2010]. If its axis of figure is a little off from its axis of turning, the axis of turning wanders round the axis of figure, as @eq:rgd-body-wobble says. We live on the body, so we see this wobble in the body. Its period is

$$ \frac{2\pi}{\Omega_\mathrm{b}} = \frac{I}{I_3 - I}\,\frac{2\pi}{\omega_3} = \frac{1 - H}{H}\ \text{sidereal days} = 304.5\ \text{sidereal days} , $$ {#eq:rgd-euler-period}

which is 303.6 days. Euler's theory of 1765 predicts such a wobble [@euler1765]. The pole of the turning would then move round the pole of the figure once in about ten months. The stars over an observatory would shift with it, and its latitude would change.

Through the nineteenth century astronomers looked for a period of ten months and found nothing. In 1891 Chandler looked at old records of latitude without a guess for the period. He found a wobble with a period of 427 days and a range of a few tenths of a second of arc [@chandler1891]. Newcomb explained the longer period a year later [@newcomb1892]. The Earth is not rigid. Its body yields a little to the turning, and the oceans move as well, and both slow the wobble.

The IERS gives the place of the pole for every day since 1962 [@iers-eop20c04]. Since 2000 its error has been about $0.07$ milliseconds of arc. On the ground $1''$ is \qty{30.9}{m}, so the pole is known to about \qty{2}{mm}. @fig:rgd-chandler shows the path. It is a sum of two circles. One has a period of 433 days, the wobble that Chandler found. The other has a period of a year, driven by air and water that move with the seasons [@gross2015]. The two beat every 6.4 years, as the yearly circle drifts in and out of step with the free one. Since 2015 the free circle has shrunk to about a third of its old size. Its cause is still being studied.

::: figure fig:rgd-chandler {fig=m3-07-chandler width=1}
The wobble of the pole, from the IERS series EOP 20 C04 (data set `iers-eop`). (a) The path of the pole on the ground from 2008 to 2014, in milliseconds of arc, with $x$ toward Greenwich. (b) The size of each period in the motion from 1962 to 2026. The free wobble stands at 433 days and the yearly one at 365 days. Euler's 304 days of a rigid Earth are marked, where the record has nothing.
:::

::: check chk:rgd-free-top
1. A thin rod has $I_3 \approx 0$. What does @eq:rgd-body-wobble say about its wobble?
2. A coin is tossed spinning at \qty{30}{rad/s} with its axis $10^\circ$ from $\mathbf{L}$. Find $\Omega_\mathrm{s}$.
3. Why did astronomers before Chandler fail to find the wobble of the Earth?
:::
