---
title: Precession
---

Go back to the wheel of @fig:predict-wheel. When the hand lets go, the wheel does not fall, and it does not swing down on the string as a pendulum. The axle stays nearly level and turns slowly about the string, in a horizontal circle. The free end of the axle moves sideways, at right angles to the pull of gravity. This slow turn of the axis of a spinning body is **precession**. A wheel that spins fast on an axle that is free to point in any direction is a **gyroscope**. This section finds the rate of precession from the angular momentum theorem of Section 9.1.

## The torque turns L

Put the point $O$ where the string holds the axle. The wheel has the mass $M$ and the moment of inertia $I$ about its axle, and it spins with the angular velocity $\omega$. Its centre is at the distance $d$ from $O$ along the axle. Two forces act on the wheel: its weight $Mg$ at the centre and the pull of the string at $O$. Because the pull of the string acts at $O$, it gives no torque about $O$. The weight does give one, of size $Mgd$. It is horizontal and at right angles to the axle, as @fig:gyroscope-vectors shows.

The wheel is symmetric about its axle, so by Section 9.2 its spin angular momentum is $\mathbf{L} = I\boldsymbol{\omega}$, along the axle. Section 9.1 showed what a torque at right angles to $\mathbf{L}$ does (@fig:torque-changes-l). It turns $\mathbf{L}$ and does not change its size.

::: derivation der:precession-rate (The rate of precession)
Assume that the spin is fast, so that the angular momentum about $O$ is only the spin angular momentum, of size $L = I\omega$. In a short time $\mathrm{d}t$, @eq:torque-angular-momentum-system adds to $\mathbf{L}$ the change
$$ \mathrm{d}\mathbf{L} = \boldsymbol{\tau}\,\mathrm{d}t . $$
This torque is horizontal and at right angles to $\mathbf{L}$. So $\mathrm{d}\mathbf{L}$ is at right angles to $\mathbf{L}$, and to first order the size of $\mathbf{L}$ does not change. The tip of $\mathbf{L}$ moves sideways by $|\mathrm{d}\mathbf{L}| = Mgd\,\mathrm{d}t$, and $\mathbf{L}$ turns about the vertical through the angle
$$ \mathrm{d}\phi = \frac{|\mathrm{d}\mathbf{L}|}{L} = \frac{Mgd\,\mathrm{d}t}{I\omega} . $$
The [rate of precession]{.idx key="precession!rate of"} is $\Omega = \mathrm{d}\phi/\mathrm{d}t$:
$$ \Omega = \frac{Mgd}{I\omega} . $$ {#eq:precession-rate}
The torque turns with the axle and stays at right angles to it. So the same step repeats at each moment, and the axle turns at the constant rate $\Omega$.
:::

::: figure fig:gyroscope-vectors {fig=m1-09-gyroscope-vectors width=1 interactive=gyroscope-vectors}
The wheel of @fig:predict-wheel after the hand lets go. (a) From the side: the string pulls up at $O$, and the weight $Mg$ pulls down at the centre of the wheel. The torque $\boldsymbol{\tau}$ about $O$ points into the page. (b) From above: in the time $\mathrm{d}t$ the torque adds $\mathrm{d}\mathbf{L} = \boldsymbol{\tau}\,\mathrm{d}t$ at the tip of $\mathbf{L}$, at right angles to it. The axle turns through $\mathrm{d}\phi$, and its position at the time $t + \mathrm{d}t$ is dashed. On the site you set the spin rate, and the axle turns at the rate $\Omega$ of @eq:precession-rate.
:::

Three facts follow from @eq:precession-rate. A faster spin gives a slower precession, because the same torque turns a longer $\mathbf{L}$ through a smaller angle. A heavier wheel or a longer arm $d$ gives a faster precession. And the tilt of the axle does not change the rate. If the axle makes the angle $\theta$ with the vertical, the torque is $Mgd\sin\theta$, and the part of $\mathbf{L}$ that turns is $L\sin\theta$, so $\Omega$ is the same.

Why does the axle not fall? The torque has no vertical part, so by @eq:torque-angular-momentum-system the vertical part of $\mathbf{L}$ cannot change. It starts at zero, so $\mathbf{L}$ stays horizontal, and the axle stays level. The centre of the wheel moves on a level circle of radius $d$ and has no vertical acceleration. By @eq:cm-motion the net vertical force on the wheel is zero, so the string pulls up with the force $Mg$. A spring scale on the string reads the full weight of the wheel. The string also tilts a little, to give the small horizontal force $M\Omega^2 d$ that keeps the centre on its circle.

## The condition of fast spin

The derivation took only the spin angular momentum $I\omega$. But the precession is a turn too, and we left it out. The wheel also turns about the vertical at the rate $\Omega$, and this turn has an angular momentum of its own, about $I'\Omega$. Here $I'$ is the moment of inertia of the wheel about the vertical line through $O$. For a wheel, $I'$ and $I$ are of the same size. So the extra angular momentum is small when $\Omega \ll \omega$. With @eq:precession-rate this condition is
$$ \frac{\Omega}{\omega} = \frac{Mgd}{I\omega^2} \ll 1 . $$
In words, $I\omega^2$, twice the kinetic energy of the spin, must be much larger than $Mgd$, the work that gravity does if the wheel falls through the distance $d$. @fig:precession-rate-vs-spin shows $\Omega$ against $\omega$ for the wheel of the next example. For a fast spin the curve is a hyperbola. For a slow spin @eq:precession-rate fails: the wheel falls, wobbles and swings on the string.

::: figure fig:precession-rate-vs-spin {fig=m1-09-precession-rate-vs-spin width=0.9}
The precession rate $\Omega = Mgd/(I\omega)$ against the spin $\omega$ for the bicycle wheel of @ex:bicycle-wheel-precession. The curve is a hyperbola: twice the spin gives half the precession rate. In the tinted region $\Omega$ is less than $\omega/10$, and the formula holds. At a lower spin it fails, so the curve is dashed there. The dot is the wheel of the example, at 10 turns each second. The hollow dots are the mean precession rate from a simulation of the full motion, with the axle let go level and at rest. This rate is 0.69 of $\Omega$ at $\qty{5}{rad/s}$, 0.93 at $\qty{10}{rad/s}$ and 0.98 at the edge of the tinted region, $\qty{14.8}{rad/s}$. From $\qty{17.5}{rad/s}$ up, it is within 1 per cent of $\Omega$.
:::

::: example ex:bicycle-wheel-precession (The precession of a bicycle wheel)
A bicycle wheel has the mass $M = \qty{2.0}{kg}$, most of it in the rim and the tyre. Its radius of gyration about the axle is $\qty{0.30}{m}$. It spins at $f = \qty{10}{Hz}$, and its centre is at $d = \qty{0.20}{m}$ from the string. Find the precession rate and the time for one turn of the axle.

*Estimate.* $I \approx \qty{2}{kg}\times(\qty{0.3}{m})^2 \approx \qty{0.2}{kg m^2}$, $\omega \approx \qty{60}{rad/s}$, and $L \approx \qty{12}{kg m^2/s}$. The torque is about $\qty{20}{N}\times\qty{0.2}{m} = \qty{4}{N m}$. So $\Omega \approx \qty{0.3}{rad/s}$, and one turn takes about $\qty{20}{s}$.

*Solution.* The moment of inertia is $I = M \times (\qty{0.30}{m})^2 = \qty{0.18}{kg m^2}$, and the spin is $\omega = 2\pi f = \qty{62.8}{rad/s}$. So $L = I\omega = \qty{11.3}{kg m^2/s}$. The torque of the weight is $Mgd = \qty{2.0}{kg}\times\const[3]{g_n}\times\qty{0.20}{m} = \qty{3.92}{N m}$. By @eq:precession-rate,
$$ \Omega = \frac{\qty{3.92}{N m}}{\qty{11.3}{kg m^2/s}} = \qty{0.347}{rad/s} , $$
and one turn of the axle takes $2\pi/\Omega = \qty{18.1}{s}$.

*Check.* $\Omega/\omega = 0.0055$, so the spin is fast and the formula holds. At one turn each second, $\omega$ is ten times smaller and $\Omega$ is ten times larger. The ratio $\Omega/\omega$ is then about one half. There the formula fails, and the wheel falls.
:::

## Nutation

The derivation also assumed that the axle starts to precess at once. It does not. When you let go of the axle at rest, the wheel first drops a little, and its centre gains a small speed sideways. Then the axle bobs up and down in small quick loops or cusps on top of the slow precession, as @fig:nutation-path shows. This nodding of the axis is **nutation**. For a fast spin the bob is small and quick. A simulation of the full motion of the wheel of @ex:bicycle-wheel-precession gives the numbers. At 10 turns each second the axle dips by only $\qty{0.6}{\degree}$, so the centre drops by about $\qty{2}{mm}$. The axle bobs with the period $2\pi I'/(I\omega) = \qty{0.094}{s}$, about ten times each second. Here $I = \qty{0.18}{kg m^2}$ is the moment of inertia about the axle, and $I' = \qty{0.17}{kg m^2}$ is the moment of inertia about the vertical line through $O$. At the slower spin of @fig:nutation-path, $\qty{20}{rad/s}$, the axle dips by $\qty{5.85}{\degree}$ and bobs with the period $\qty{0.294}{s}$. Friction at the string and in the air stops the bobbing in a few seconds, and the smooth precession of @eq:precession-rate remains. The full theory of the spinning top is in Volume M3.

::: figure fig:nutation-path {fig=m1-09-nutation-path width=0.9}
The path of the free end of the axle for the wheel of @ex:bicycle-wheel-precession at $\omega = \qty{20}{rad/s}$, from a simulation of the full motion. The graphs show the angle $\beta$ of the axle above the level against the angle of precession $\phi$, for $\qty{1.18}{s}$. (a) The axle is let go level and at rest: it dips by $\qty{5.85}{\degree}$ and comes back up with the period $\qty{0.294}{s}$, and its path has cusps. (b) The axle gets a push against the precession: it dips by $\qty{11.6}{\degree}$, and its path has loops. The dashed lines show the mean level. In both cases the mean path moves at nearly the rate $\Omega$. The simulation has no friction, so the bobbing does not die away.
:::

## The precession of the Earth's axis

[The Earth is a gyroscope too]{.idx key="precession!of the Earth's axis"}. Its axis is tilted by $\qty{23.4}{°}$ from the line at right angles to the plane of its orbit. The spin makes the Earth [bulge at the equator]{.idx key="equatorial bulge"}: its radius there is $\qty{21}{km}$ larger than at the poles. The Sun and the Moon pull harder on the near side of the bulge than on the far side. These pulls give a torque that tries to bring the equator into the plane of the orbit. But this torque is at right angles to $\mathbf{L}$, so the axis does not stand up. It precesses on a cone of half angle $\qty{23.4}{°}$, the opposite way to the spin, as @fig:earth-precession shows. The Moon gives about two thirds of the torque, because it is much closer.

The [general precession]{.idx} is $\qty{5028.796}{″}$ in a Julian century of $\qty{36525}{d}$ [@capitaine2003]. This is $\qty{50.288}{″}$ in a year, so a full turn of $\qty{1296000}{″}$ takes about $\qty{25800}{yr}$. The precession rate is $\Omega = \qty{7.73e-12}{rad/s}$. With $L = \qty{5.86e33}{kg m^2/s}$ from @ex:earth-spin-l, the mean torque is $\Omega L\sin\qty{23.4}{°} = \qty{1.8e22}{N m}$. This torque is large, but the angular momentum of the Earth is larger still, so the turn is slow.

The axis now points within $\qty{1}{°}$ of the star [Polaris]{.idx}, our pole star. As the axis moves on its cone, the pole moves on a circle among the stars. In about $\qty{12000}{yr}$ the axis will point near Vega, one of the brightest stars of the northern sky, and Vega will be the pole star. Hipparchus found the precession about 130 BC: he compared the positions of stars in his time with records made about $\qty{150}{yr}$ before.

::: figure fig:earth-precession {fig=m1-09-earth-precession width=1}
The precession of the Earth's axis, not to scale. The Sun and the Moon pull on the equatorial bulge. The torque turns the axis on a cone of half angle $\qty{23.4}{°}$ about the line at right angles to the orbit. One turn takes about $\qty{25800}{yr}$. The north pole of the sky moves on a circle among the stars: it is near Polaris now, and it will be near Vega in about $\qty{12000}{yr}$.
:::
