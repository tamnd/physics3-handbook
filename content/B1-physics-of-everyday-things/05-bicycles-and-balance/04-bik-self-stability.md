---
title: Self-stability
---

Push a bicycle along with no rider, let go, and it can roll on for many metres before it falls. Nobody steers it, yet it stays up. In @sec:bik-steering-geometry we saw that a leaning bicycle turns its front wheel into the lean. That is the balance by steering of @sec:bik-balance-by-steering, done by the bicycle itself. This section asks at which speeds it works, and which parts of the bicycle make it work.

## A bicycle that rides on its own

Steering into a lean helps only at the right speed. At a walking pace the steer that holds a lean, $\const{g}w\phi/v^2$, is large (@sec:bik-balance-by-steering). The small self-steer cannot bring the contacts back in time, and the bicycle falls. At a higher speed the same steer moves the contacts fast, and the lean dies out. Too much speed brings a new problem: the bicycle steers too little, too late, and it falls over slowly.

A bicycle has **self-stability** at a speed when, with no rider and no control, a small lean or steer dies out by itself. A bicycle that is self-stable at a speed comes back upright after a small sideways push. The rider then needs to do nothing to stay up. The range of speeds depends on the design.

## The benchmark bicycle

To find this range, we need equations for the lean and the steer together. In 1899 Whipple wrote them for a bicycle made of four rigid parts. These are the back wheel, the frame with the rider, the front frame of the fork and handlebars, and the front wheel. The wheels are thin, they touch the ground at one point and they roll without slipping. The rider is a rigid body fixed to the frame, with the hands off the handlebars. In 2007 Meijaard and his colleagues checked these equations and gave a model bicycle with all its numbers, the benchmark bicycle [@meijaard2007]. @fig:bik-benchmark shows it, and the table gives its main numbers [@meijaard2007].

::: figure fig:bik-benchmark {fig=b1-05-benchmark width=0.6}
The benchmark bicycle of Meijaard and his colleagues, from the side and to scale, with the front to the right. The wheelbase is $\qty{1.02}{m}$, the trail is $\qty{0.08}{m}$ and the head angle is $72°$. The quartered circles mark the centres of mass of the frame with the rider, $\qty{85}{kg}$, and of the front frame, $\qty{4}{kg}$. The back wheel has the radius $\qty{0.30}{m}$ and the front wheel $\qty{0.35}{m}$.
:::

| Part | Number |
| --- | --- |
| wheelbase $w$ | $\qty{1.02}{m}$ |
| trail $c$ | $\qty{0.08}{m}$ |
| head angle $\theta$ | $72°$ |
| back wheel | radius $\qty{0.30}{m}$, mass $\qty{2}{kg}$ |
| frame with the rider | mass $\qty{85}{kg}$, centre of mass $\qty{0.3}{m}$ ahead of the back contact and $\qty{0.9}{m}$ high |
| front frame | mass $\qty{4}{kg}$, centre of mass $\qty{0.9}{m}$ ahead of the back contact and $\qty{0.7}{m}$ high |
| front wheel | radius $\qty{0.35}{m}$, mass $\qty{3}{kg}$, moment of inertia about the axle $\qty{0.28}{kg\,m^2}$ |

For a small lean $\phi$ and a small steer $\delta$ at the constant speed $v$, the equations are linear. Put the two angles in the column $\mathbf{q}$. Then
$$ \mathbf{M}\ddot{\mathbf{q}} + v\,\mathbf{C}_1\dot{\mathbf{q}} + \left(\const{g}\,\mathbf{K}_0 + v^2\,\mathbf{K}_2\right)\mathbf{q} = \mathbf{0} , \qquad \mathbf{q} = \begin{pmatrix} \phi \\ \delta \end{pmatrix} , $$ {#eq:bik-benchmark}
where $\mathbf{M}$, $\mathbf{C}_1$, $\mathbf{K}_0$ and $\mathbf{K}_2$ are 2 by 2 matrices of numbers, found from the design [@meijaard2007]. The first row is the balance of torques about the lean, the second about the steering axis. $\mathbf{M}$ holds the masses and the moments of inertia. $\mathbf{K}_0$ holds the torques of the weight, such as the fall of @eq:bik-fall and the self-steer of @eq:bik-steer-torque. The terms in $v$ and $v^2$ hold the turn of @eq:bik-steer-lean and the spin of the wheels. @eq:bik-benchmark is @eq:bik-steer-lean made complete.

How do we read the motion from @eq:bik-benchmark? Try a motion in which both angles grow or shrink at the same rate, $\mathbf{q} = \mathbf{q}_0 e^{\lambda t}$. Then $\ddot{\mathbf{q}} = \lambda^2\mathbf{q}$, and @eq:bik-benchmark becomes
$$ \left(\lambda^2\mathbf{M} + \lambda v\,\mathbf{C}_1 + \const{g}\,\mathbf{K}_0 + v^2\,\mathbf{K}_2\right)\mathbf{q}_0 = \mathbf{0} . $$ {#eq:bik-eigen}
This has a solution $\mathbf{q}_0 \ne \mathbf{0}$ only when the determinant of the matrix is zero. The determinant is a polynomial of degree four in $\lambda$, so there are four rates $\lambda$, the eigenvalues. Each one is a way that the bicycle can move. A real $\lambda$ gives a lean that grows or dies out without a swing. A pair of complex $\lambda = \sigma \pm i\omega$ gives a swing with the angular frequency $\omega$, and its size changes as $e^{\sigma t}$. The bicycle is self-stable when every eigenvalue has a negative real part.

## The weave and capsize speeds

@fig:bik-eigenvalues shows the real parts of the four eigenvalues of the benchmark bicycle against the speed. At rest there are two pairs, $\pm\qty{3.13}{s^{-1}}$ and $\pm\qty{5.53}{s^{-1}}$. The pair $\pm\qty{3.13}{s^{-1}}$ is mostly lean. It is the fall of @sec:bik-balance-by-steering, with the time constant $1/\qty{3.13}{s^{-1}} = \qty{0.319}{s}$. The pair $\pm\qty{5.53}{s^{-1}}$ is mostly steer: the handlebars flop to one side.

::: figure fig:bik-eigenvalues {fig=b1-05-eigenvalues width=0.9 interactive=bik-eigenvalues}
The real parts of the eigenvalues of the benchmark bicycle against the speed, from @eq:bik-eigen. Where two eigenvalues form a complex pair, one curve, the weave, shows their common real part. The weave curve crosses zero at $v_\mathrm{w} = \qty{4.29}{m/s}$, and the capsize curve at $v_\mathrm{c} = \qty{6.02}{m/s}$. Between them, in the shaded range, all the real parts are negative, and the bicycle is self-stable. In the moving figure you set the speed, and the motion after a push and the eigenvalues at that speed are shown.
:::

At $\qty{0.684}{m/s}$ the two growing rates join into a complex pair, the *weave* [@meijaard2007]. In the weave the bicycle swings from side to side, and the steer swings with the lean. Below $v_\mathrm{w} = \qty{4.29}{m/s}$ the swing grows. Above it the swing dies out [@meijaard2007]. A third eigenvalue, the *capsize*, is real. It is negative up to $v_\mathrm{c} = \qty{6.02}{m/s}$, and above $v_\mathrm{c}$ it is small and positive. The fourth, the castering, is large and negative at all speeds. It is the front wheel lining up with its motion, as the wheel of a shopping trolley does.

So the benchmark bicycle is self-stable from $\qty{4.29}{m/s}$ to $\qty{6.02}{m/s}$, or from $\qty{15.5}{km/h}$ to $\qty{21.7}{km/h}$. Above $v_\mathrm{c}$ the bicycle falls over in a slow spiral. At $\qty{7}{m/s}$ the capsize eigenvalue is $\qty{0.103}{s^{-1}}$, so the lean grows by the factor $e$ in $\qty{9.7}{s}$. A rider corrects such a slow fall with no effort, and so a capsize at high speed does not trouble riders.

::: example ex:bik-weave-5 (The weave at 5 m/s)
At $v = \qty{5.0}{m/s}$ the weave of the benchmark bicycle has the eigenvalues $\lambda = -0.775 \pm 4.465i$ in $\unit{s^{-1}}$ [@meijaard2007]. Find the time of one swing and the distance that the bicycle rolls in it. Find also the time in which the size of the swing halves.

*Estimate.* The angular frequency is about $\qty{4.5}{s^{-1}}$, so one swing takes about $2\pi/\qty{4.5}{s^{-1}} \approx \qty{1.4}{s}$, and the bicycle rolls about $\qty{7}{m}$. The size falls as $e^{-0.8t}$, so it halves in a little less than a second.

*Solution.* One swing takes
$$ T = \frac{2\pi}{\omega} = \frac{2\pi}{\qty{4.465}{s^{-1}}} = \qty{1.407}{s} . $$
In this time the bicycle rolls $vT = \qty{5.0}{m/s} \times \qty{1.407}{s} = \qty{7.04}{m}$. The size of the swing is $e^{\sigma t}$ times the size at the start, with $\sigma = \qty{-0.775}{s^{-1}}$. It halves when $e^{\sigma t} = 1/2$, at
$$ t = \frac{\ln 2}{0.775}\ \unit{s} = \qty{0.894}{s} . $$

*Check.* After one swing the size is $e^{-0.775 \times 1.407} = 0.336$ of the size at the start. So a push at $\qty{5}{m/s}$ makes a few small swings that die out. The track of the front wheel winds around the back track with a wavelength of about $\qty{7}{m}$.
:::

## The gyroscope of the front wheel

Many people say that a bicycle stays up because its wheels are gyroscopes. The spinning front wheel does steer the bicycle, but in a different way. The front wheel of the benchmark bicycle has the moment of inertia $I = \qty{0.28}{kg\,m^2}$ about its axle [@meijaard2007]. It turns at $v/r$ radians a second, so its spin angular momentum is $L = Iv/r$. At $\qty{5}{m/s}$, $L = \qty{0.28}{kg\,m^2} \times \qty{5}{m/s}/\qty{0.35}{m} = \qty{4.0}{kg\,m^2/s}$.

When the bicycle starts to lean with the rate $\dot\phi$, the axle of the front wheel tilts with it. So $\mathbf{L}$ turns at the rate $\dot\phi$. By @eq:torque-angular-momentum-system, this needs a torque of size $L\dot\phi$ about a vertical line, as in the precession of @eq:precession-rate. The fork turns freely about the steering axis, so it cannot give this torque. Instead the wheel turns about the steering axis, into the lean. At a lean rate of $\qty{0.2}{rad/s}$ at $\qty{5}{m/s}$ the torque is $\qty{4.0}{kg\,m^2/s} \times \qty{0.2}{s^{-1}} = \qty{0.8}{N m}$. That is the size of the torque of the trail at a lean of a few degrees (@sec:bik-steering-geometry).

Could the gyroscope hold the bicycle up directly instead? Take a rider and a bicycle of $\qty{80}{kg}$ with $h = \qty{1.1}{m}$, model values, leaning by $5°$. The weight has a torque of $\qty{80}{kg} \times \const{g} \times \qty{1.1}{m} \times \sin 5° = \qty{75.2}{N m}$ about the contact line. A spinning wheel balances such a torque only by precession, at the rate $\Omega = \qty{75.2}{N m}/\qty{4.0}{kg\,m^2/s} = \qty{18.8}{rad/s}$ about the vertical. The front wheel would have to swing round three times a second. So the gyroscope does not hold the bicycle up; it helps the bicycle to steer.

## A bicycle with no gyroscope and no trail

The gyroscope and the trail both steer the wheel into the lean, so a bicycle may need neither of them. In 2011 Kooijman and his colleagues built a bicycle to test this, the two-mass-skate bicycle (@fig:bik-tms). Beside each wheel it had a second wheel off the ground that spun the other way. So each pair had no spin angular momentum. Its trail was $\qty{-4}{mm}$: the contact point was ahead of the steering axis. The head angle was $83°$ and the wheelbase $\qty{0.750}{m}$ [@kooijman2011].

::: figure fig:bik-tms {fig=b1-05-tms width=0.6}
The two-mass-skate bicycle of Kooijman and his colleagues, from the side, with the front to the right, not to scale. Each wheel has a second wheel above it, off the ground, that spins the other way, as the curved arrows show. The steering axis is nearly upright, and it meets the ground a little behind the front contact, so the trail is negative. A mass on the front frame sits ahead of the steering axis, and a second mass sits on the back frame.
:::

Pushed in a gym and then struck from the side, the bicycle came back upright on its own [@kooijman2011]. The model of @eq:bik-benchmark, with its numbers, has a range of self-stable speeds too. What made it work was the place of the masses. The mass of the front frame sat ahead of the steering axis. So its weight turned the wheel into a lean, as the trail does on a normal bicycle. The same study showed the reverse. A model bicycle with a positive trail and spinning wheels, but with other masses, is unstable at all speeds [@kooijman2011].

So no single part keeps a bicycle up. The trail, the spin of the front wheel and the mass of the front all turn the wheel into a lean. Self-stability comes from how they work together with the speed [@meijaard2007; @kooijman2011].

::: check chk:bik-self-stability
1. At $\qty{6}{m/s}$ the weave of the benchmark bicycle has the eigenvalues $-1.526 \pm 5.877i$ in $\unit{s^{-1}}$. Find the time of one swing.
2. A real eigenvalue is $\qty{-0.323}{s^{-1}}$. How long does the motion take to fall to $1/e$ of its size?
3. Why can the spinning front wheel not hold a still bicycle up?
:::
