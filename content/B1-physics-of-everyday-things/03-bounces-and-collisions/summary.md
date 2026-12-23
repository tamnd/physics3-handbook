---
title: Summary
---

- Measuring the bounce. Each sport fixes the bounce of its ball by a drop test onto a named surface, and with no air the test gives $e = \sqrt{h_1/h_0}$ (@eq:e-from-heights). The value of $e$ belongs to the ball and the surface together, and the ball keeps the fraction $e^2$ of its kinetic energy. The squash rule has two temperatures, and the warm ball must bounce about twice as high. For independent errors of the two heights, $\sigma_e/e$ is half the root of the sum of the squares of the relative errors (@eq:bnc-e-heights-unc); a scale error common to both heights cancels. For a light ball the drag lowers the speed at the floor (@eq:bnc-fall-drag) and the height of the rise (@eq:bnc-rise-drag), so $\sqrt{h_1/h_0}$ is smaller than the true $e$. For a ping-pong ball dropped from $\qty{305}{mm}$ to $\qty{250}{mm}$, it is $0.905$ in place of $0.941$. The clicks of the bounces give $e$ at each speed of impact (@sec:bnc-measuring-e).
- Where the energy goes. In the spring and damper model a ball obeys $m\ddot x = -kx - b\dot x$ while it touches the floor (@eq:bnc-spring-damper). For $\gamma < 2\omega_0$ the contact time is half a period, $t_\mathrm{c} = \pi/\omega_\mathrm{d}$ (@eq:bnc-contact-time), and $e = \exp(-\pi\gamma/(2\omega_\mathrm{d}))$ (@eq:bnc-damper-e); in this model neither depends on the speed. A tennis ball has $t_\mathrm{c} \approx \qty{5}{ms}$ and a peak force of some hundreds of times its weight. The model force jumps at the touch and is negative near the end, which a real ball does not do. The loop of the force against the squash holds the lost energy $(1 - e^2)\frac12 mv^2$ (@eq:bnc-loop-area), and most of it becomes internal energy of the rubber. For a Hertz contact, $F = Kx^{3/2}$ (@eq:bnc-hertz) and $t_\mathrm{c} \propto v^{-1/5}$ (@eq:bnc-hertz-time). A cold squash ball hardly bounces because its rubber turns most of the work of each squash into internal energy. Warming lowers the losses of the rubber, while the air inside sets little of the loss. A hundred hard hits can warm the ball by up to about $\qty{19}{K}$ (@sec:bnc-where-energy-goes).
- Spin and angle. The bottom of a ball slides along the floor at $u = v_x - R\omega$ (@eq:bnc-slip-speed). The angular momentum about the contact point is the same before and after a short contact. So a solid ball that rolls when it leaves has $v_x' = (5v_x + 2a)/7$ (@eq:bnc-roll-speed), and a ball with no spin keeps $5/7$ of its speed along the floor, whatever $\mu$ and $e$ are. This holds only if $|u| \le \frac72\mu(1 + e)v_y$ (@eq:bnc-roll-condition); otherwise the ball slides through the contact (@eq:bnc-slide). A ball with $I = \kappa mR^2$ and no spin keeps $1/(1 + \kappa)$. Topspin makes a ball leave faster and lower; backspin makes it leave slower and steeper. In the model of Garwin a superball reverses the slip, $u' = -u$, and loses no energy, so with no spin it keeps $3/7$ of its speed along the floor and leaves with topspin (@eq:bnc-superball). Real balls grip and bend, which changes the numbers by some percent (@sec:bnc-spin-and-angle).
- Bats and rackets. A ball that hits a rod held at a pivot gives the impulse $J_\mathrm{P} = J(mdq/I_\mathrm{P} - 1)$ at the pivot (@eq:bnc-hand-impulse). It is zero at the centre of percussion, $q_\mathrm{c} = I_\mathrm{P}/(md)$ (@eq:bnc-percussion), which is $2L/3$ for a uniform rod held at one end and moves when the hand moves. In the short contact a bat acts as a free body of the effective mass $m/(1 + ms^2/I_\mathrm{cm})$ at the point of the hit (@eq:bnc-effective-mass). A hit at a node of the first bending mode, at $0.224L$ from each end of a uniform bar, starts no vibration of that mode. The sweet spot is the region near these points where a hit feels best and sends the ball well. On a bat it is about $\qty{3}{cm}$ wide, and on a racket the points lie further apart (@sec:bnc-bats-and-rackets).
- Stacked balls. If the large ball bounces from the floor before it meets the small one, and both collisions have the same $e$, the top ball leaves at $v_\mathrm{top} = v\,(e(2 + e) - r)/(1 + r)$ (@eq:bnc-stack) and rises to $H$ of @eq:bnc-stack-height. For $e = 1$ and $r \to 0$ this is $3v$ and $9h$, and $n$ elastic balls give $(2^n - 1)v$. A real stack does less, from the losses, the air, the order of the collisions and the aim. A ping-pong ball on a basketball dropped from $\qty{1}{m}$ rises to $\qty{8.89}{m}$ in the elastic model with no air, to $\qty{4.47}{m}$ with the air, and to $\qty{3.11}{m}$ with $e = 0.8$ and the air (@sec:bnc-stacked-balls).
- The lab. A phone records the clicks of a squash ball dropped from $\qty{1.00}{m}$ at three temperatures. The first interval gives $e_0 = \tau_1\sqrt{g/(8h_0)}$ (@eq:bnc-e-first-interval), and the later intervals give $e_n$ at lower speeds. In the simulated sample record $e_0$ is $0.301$ at $\qty{5}{°C}$, $0.381$ at $\qty{22}{°C}$ and $0.539$ at $\qty{45}{°C}$, each $\pm 0.002$, so the energy kept at a bounce grows about three times from cold to warm (@lab:bnc-squash-sound).
- Misconceptions. A bounce lasts some milliseconds, not an instant. The value of $e$ belongs to the collision and changes with the speed, the surface and the temperature. No real ball keeps its height. The sweet spot is not the centre of the strings. Friction at the contact changes the spin. The lost energy becomes internal energy and sound, and it warms the ball (@sec:bnc-misconceptions).

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| coefficient of restitution from heights, no air | $e$ | $\sqrt{h_1/h_0}$ | $1$ |
| relative uncertainty of $e$ from heights | $\sigma_e/e$ | $\frac12\sqrt{(\sigma_1/h_1)^2 + (\sigma_0/h_0)^2}$ | $1$ |
| speed at the floor with drag | $v$ | $v_t\sqrt{1 - \mathrm{e}^{-2gh_0/v_t^2}}$ | $\mathrm{m/s}$ |
| height of the rise with drag | $h_1$ | $(v_t^2/2g)\ln(1 + v'^2/v_t^2)$ | $\mathrm{m}$ |
| contact time of the linear model | $t_\mathrm{c}$ | $\pi/\omega_\mathrm{d}$ | $\mathrm{s}$ |
| coefficient of restitution of the model | $e$ | $\exp(-\pi\gamma/(2\omega_\mathrm{d}))$ | $1$ |
| energy lost in one bounce | $\oint F\,\mathrm{d}x$ | $(1 - e^2)\frac12 mv^2$ | $\mathrm{J}$ |
| contact time of a Hertz contact | $t_\mathrm{c}$ | $\propto v^{-1/5}$ | $\mathrm{s}$ |
| slip speed of the bottom of the ball | $u$ | $v_x - R\omega$ | $\mathrm{m/s}$ |
| speed of a solid ball that rolls when it leaves | $v_x'$ | $(5v_x + 2a)/7$ | $\mathrm{m/s}$ |
| condition to roll when it leaves | $\lvert u \rvert$ | $\le \frac72\mu(1 + e)v_y$ | $\mathrm{m/s}$ |
| superball with no spin | $v_x'$ | $\frac37 v_x$ | $\mathrm{m/s}$ |
| impulse at the pivot | $J_\mathrm{P}$ | $J(mdq/I_\mathrm{P} - 1)$ | $\mathrm{N\,s}$ |
| centre of percussion | $q_\mathrm{c}$ | $I_\mathrm{P}/(md)$ | $\mathrm{m}$ |
| effective mass at the point of the hit | $m_\mathrm{eff}$ | $m/(1 + ms^2/I_\mathrm{cm})$ | $\mathrm{kg}$ |
| speed of the top ball of a stack | $v_\mathrm{top}$ | $v\,(e(2 + e) - r)/(1 + r)$ | $\mathrm{m/s}$ |
| $e$ from the first interval | $e_0$ | $\tau_1\sqrt{g/(8h_0)}$ | $1$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\sigma_e$ | the standard uncertainty of $e$ | @sec:bnc-measuring-e |
| $\sigma_0$ | the standard uncertainty of the drop height | @sec:bnc-measuring-e |
| $\sigma_1$ | the standard uncertainty of the bounce height | @sec:bnc-measuring-e |
| $v_t$ | the terminal speed of the ball | @sec:bnc-measuring-e |
| $v'$ | the speed of the ball at the end of the bounce | @sec:bnc-measuring-e |
| $x$ | the squash, the distance the centre has moved since the first touch | @sec:bnc-where-energy-goes |
| $k$ | the stiffness of the spring of the model ball | @sec:bnc-where-energy-goes |
| $b$ | the constant of the damper of the model ball | @sec:bnc-where-energy-goes |
| $\gamma$ | the damping rate $b/m$ | @sec:bnc-where-energy-goes |
| $\omega_\mathrm{d}$ | the angular frequency of the damped oscillation | @sec:bnc-where-energy-goes |
| $t_\mathrm{c}$ | the contact time of a bounce | @sec:bnc-where-energy-goes |
| $K$ | the constant of the Hertz law | @sec:bnc-where-energy-goes |
| $x_\mathrm{m}$ | the largest squash | @sec:bnc-where-energy-goes |
| $v_x$ | the speed along the floor before the bounce | @sec:bnc-spin-and-angle |
| $v_y$ | the speed down before the bounce | @sec:bnc-spin-and-angle |
| $a$ | the rim speed $R\omega$, positive for topspin | @sec:bnc-spin-and-angle |
| $u$ | the slip speed of the bottom of the ball, $v_x - a$ | @sec:bnc-spin-and-angle |
| $J_x$ | the friction impulse of the floor | @sec:bnc-spin-and-angle |
| $J_y$ | the normal impulse of the floor | @sec:bnc-spin-and-angle |
| $\kappa$ | the ratio $I/(mR^2)$ | @sec:bnc-spin-and-angle |
| $q$ | the distance of the hit from the hand | @sec:bnc-bats-and-rackets |
| $d$ | the distance of the centre of mass from the hand | @sec:bnc-bats-and-rackets |
| $J_\mathrm{P}$ | the impulse at the hand | @sec:bnc-bats-and-rackets |
| $I_\mathrm{P}$ | the moment of inertia about the hand | @sec:bnc-bats-and-rackets |
| $q_\mathrm{c}$ | the distance of the centre of percussion from the hand | @sec:bnc-bats-and-rackets |
| $s$ | the distance of the hit from the centre of mass | @sec:bnc-bats-and-rackets |
| $m_\mathrm{eff}$ | the effective mass of a bat at the point of the hit | @sec:bnc-bats-and-rackets |
| $M$ | the mass of the large ball | @sec:bnc-stacked-balls |
| $m$ | the mass of the small ball | @sec:bnc-stacked-balls |
| $r$ | the mass ratio $m/M$ | @sec:bnc-stacked-balls |
| $v_\mathrm{top}$ | the speed of the top ball after the collision | @sec:bnc-stacked-balls |
| $H$ | the height of the rise of the top ball | @sec:bnc-stacked-balls |
| $\tau_n$ | the time between click $n$ and click $n + 1$ | @sec:bnc-sound-lab |
| $e_0$ | the coefficient of restitution of the first bounce | @sec:bnc-sound-lab |
