---
title: Solutions
---

## Check yourself

::: answer chk:bnc-ready
1. $e = \sqrt{1.2/2.0} = 0.775$, and the ball keeps $e^2 = 0.60$ of its kinetic energy.
2. Take the direction away from the wall as positive. The impulse is $m(v' - v) = \qty{0.060}{kg} \times (\qty{15}{m/s} + \qty{20}{m/s}) = \qty{2.1}{N s}$, away from the wall.
3. $I = \frac25 m R^2 = 0.4 \times \qty{0.14}{kg} \times (\qty{0.026}{m})^2 = \qty{3.79e-5}{kg m^2}$.
4. $\omega = v/R = \qty{1.5}{m/s}/\qty{0.030}{m} = \qty{50}{rad/s}$.
5. $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2/4} = \sqrt{360000 - 10000}\ \mathrm{rad/s} = \qty{592}{rad/s}$.
:::

::: answer chk:bnc-measuring-e
1. $e = \sqrt{1060/1800} = 0.767$, and it keeps $e^2 = 0.589$ of its kinetic energy.
2. By @eq:bnc-e-heights-unc, $\frac12\sqrt{2^2 + 0.5^2}$ percent, which is $1.0$ percent.
3. Smaller. The drag slows the ball on the way down, so it hits the floor slower than $\sqrt{2gh_0}$, and it slows the ball on the way up, so it stops below $v'^2/(2g)$. Both make $h_1$ smaller than $e^2 h_0$.
:::

::: answer chk:bnc-where-energy-goes
1. The contact time is $t_\mathrm{c} = \pi/\omega_\mathrm{d}$. For a ball with the same $e$, the ratio $\gamma/\omega_\mathrm{d}$ is the same, and $\omega_\mathrm{d}$ is a fixed fraction of $\omega_0 = \sqrt{k/m}$. Four times the mass halves $\omega_0$, so the contact time doubles.
2. $\gamma/\omega_\mathrm{d} = -2\ln 0.50/\pi = 0.441$.
3. The energy lost in one bounce, $\left(1 - e^2\right)\frac12 m v^2$ by @eq:bnc-loop-area. It becomes internal energy, sound and vibration.
4. By @eq:bnc-hertz-time, $t_\mathrm{c} \propto v^{-1/5}$, so the contact time becomes $2^{-1/5} = 0.871$ times as long.
:::

::: answer chk:bnc-spin-and-angle
1. The ball rolls when it leaves, so by @eq:bnc-roll-speed with $a = 0$, $v_x' = \frac57 \times \qty{7.0}{m/s} = \qty{5.0}{m/s}$. The spin is $\omega = v_x'/R = \qty{5.0}{m/s}/\qty{0.030}{m} = \qty{167}{rad/s}$, topspin.
2. The friction acts at the point of contact, so it has no torque about that point, and the angular momentum about it does not change, whatever the size of the friction. The normal force passes through the point too. The coefficient of friction only decides whether the ball reaches rolling before it leaves, by @eq:bnc-roll-condition.
3. Nothing. With $u = 0$ the point of contact does not slide, so in the model no friction acts. The ball leaves with the same $v_x$ and the same spin.
4. By @eq:bnc-superball, $v_x' = \frac37 \times \qty{3.5}{m/s} = \qty{1.5}{m/s}$, in the same direction as before, with $a' = \qty{5.0}{m/s}$.
:::

::: answer chk:bnc-bats-and-rackets
1. $q_\mathrm{c} = \frac23 L = \qty{0.80}{m}$ from the held end.
2. For $q < q_\mathrm{c}$ the factor $m d q/I_\mathrm{P}$ in @eq:bnc-hand-impulse is less than 1, so $J_\mathrm{P}$ is opposite to $J$. The hand pushes against the push of the ball, so the handle pushes on the hand in the direction in which the ball pushes the bat.
3. At a node the bat does not move in this mode. The ball pushes on a point that stays still, so it does no work on the mode and gives it no energy. Little vibration reaches the hands.
:::

::: answer chk:bnc-stacked-balls
1. The big ball leaves the floor at $v$ upward and meets the small ball, which still moves down at $v$. Their relative speed is $2v$. In an elastic collision with a much heavier ball the relative speed reverses, so the small ball leaves at $2v$ relative to the big ball, which moves up at $v$: $3v$ in all.
2. By @eq:bnc-stack, $v_\mathrm{top} = (3 - 1)v/2 = v$, so the top ball rises to the drop height. The bottom ball does not stop. Balls of equal mass in an elastic collision exchange their velocities, so it moves down again at $v$, and the total momentum stays zero. The bottom ball stops at $r = 1/3$, where the top ball leaves at $2v$.
3. $H = 9h = \qty{4.5}{m}$.
:::

## Problems

::: answer exr:bnc-energy-kept
(a) $0.884$, $0.555$, $0.588$ and $0.123$. (b) After $38$, $8$, $9$ and $3$ bounces.
:::

::: solution exr:bnc-energy-kept
(a) Each bounce keeps the fraction $e^2$ of the kinetic energy: $0.94^2 = 0.884$ for the ping-pong ball, $0.745^2 = 0.555$ for the tennis ball, $0.767^2 = 0.588$ for the basketball and $0.35^2 = 0.123$ for the squash ball. (b) The height after $n$ bounces is $h_n = e^{2n}h_0$. It falls below $0.01\,h_0$ when $n > \ln 0.01/(2\ln e)$. This is $37.2$ for the ping-pong ball, $7.82$ for the tennis ball, $8.68$ for the basketball and $2.19$ for the squash ball. So the first bounce below $1$ percent is the bounce $38$, $8$, $9$ and $3$. (c) The heights fall by a constant factor at each bounce. On a logarithmic axis each ball then gives points on a straight line, with the slope $2\log_{10} e$ per bounce. The four balls fit on one figure although their heights differ by many powers of ten.
:::

::: answer exr:bnc-height-unc
(a) $e = 0.349 \pm 0.006$. (b) $0.5$ standard uncertainties: the test cannot tell. (c) About $\qty{0.25}{cm}$.
:::

::: solution exr:bnc-height-unc
(a) $e = \sqrt{31/254.0} = 0.3494$. The relative errors are $1/31 = 0.0323$ and $0.5/254.0 = 0.0020$, so by @eq:bnc-e-heights-unc $\sigma_e/e = \frac12\sqrt{0.0323^2 + 0.0020^2} = 0.0162$ and $\sigma_e = 0.0056$. (b) The lowest $e$ that the rule allows is $\sqrt{0.12} = 0.3464$. The measured $e$ is $0.0029$ above it, which is $0.52\,\sigma_e$. A true $e$ below the limit often gives a reading this high, so the test cannot tell whether the ball passes. (c) The rule asks for $h_1 \ge 0.12\,h_0 = \qty{30.48}{cm}$, with the uncertainty $0.12 \times \qty{0.5}{cm} = \qty{0.06}{cm}$. The difference $h_1 - 0.12\,h_0 = \qty{0.52}{cm}$ must be at least twice its standard uncertainty, so $\sqrt{\sigma_1^2 + (\qty{0.06}{cm})^2} \le \qty{0.26}{cm}$, which gives $\sigma_1 \le \qty{0.25}{cm}$.
:::

::: answer exr:bnc-squash-model
(a) $\omega_\mathrm{d} = \qty{1047}{rad/s}$ for both. Cold: $\gamma = \qty{700}{s^{-1}}$, $\omega_0 = \qty{1104}{rad/s}$. Warm: $\gamma = \qty{399}{s^{-1}}$, $\omega_0 = \qty{1066}{rad/s}$. (b) Cold: $k = \qty{29.3}{kN/m}$, $b = \qty{16.8}{N s/m}$. Warm: $k = \qty{27.3}{kN/m}$, $b = \qty{9.57}{N s/m}$. (c) The damping constant.
:::

::: solution exr:bnc-squash-model
(a) By @eq:bnc-contact-time, $\omega_\mathrm{d} = \pi/t_\mathrm{c} = \pi/\qty{3.0}{ms} = \qty{1047}{rad/s}$ for both balls. By @eq:bnc-damper-e, $\gamma/\omega_\mathrm{d} = -2\ln e/\pi$, which is $0.6683$ cold and $0.3806$ warm. So $\gamma = \qty{699.9}{s^{-1}}$ cold and $\qty{398.6}{s^{-1}}$ warm. With $\omega_\mathrm{d}^2 = \omega_0^2 - \gamma^2/4$, $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2/4}$, which is $\qty{1104}{rad/s}$ cold and $\qty{1066}{rad/s}$ warm. (b) $k = m\omega_0^2$ and $b = m\gamma$. Cold: $k = \qty{0.024}{kg} \times (\qty{1104}{rad/s})^2 = \qty{29.3}{kN/m}$ and $b = \qty{16.8}{N s/m}$. Warm: $k = \qty{27.3}{kN/m}$ and $b = \qty{9.57}{N s/m}$. (c) The damping constant falls by $43$ percent, the stiffness by only $7$ percent. This fits @sec:bnc-where-energy-goes: warming lowers the losses of the rubber. With a fixed contact time the model must also lower $k$ a little; a real ball need not keep its contact time.
:::

::: answer exr:bnc-hertz-scaling
(a) $\qty{39.7}{µs}$. (b) $2.51$. (c) $3.98$, more than the factor $3.16$ of the speed.
:::

::: solution exr:bnc-hertz-scaling
The speed at the block is $\sqrt{2gh}$, so ten times the height gives $\sqrt{10} = 3.162$ times the speed. (a) By @eq:bnc-hertz-time, $t_\mathrm{c} \propto v^{-1/5}$, so the contact time becomes $10^{-1/10} = 0.794$ times as long: $0.794 \times \qty{50}{µs} = \qty{39.7}{µs}$. (b) By @der:bnc-hertz-time, $x_\mathrm{m} \propto v^{4/5}$, so $x_\mathrm{m}$ grows by $10^{2/5} = 2.51$. (c) The peak force is $K x_\mathrm{m}^{3/2} \propto v^{6/5}$, so it grows by $10^{3/5} = 3.98$. The force grows faster than the speed, because the contact is shorter: the change of momentum grows as $v$, and it takes less time.
:::

::: answer exr:bnc-loop-work
(a) $\qty{0.800}{J}$ in and $\qty{0.500}{J}$ back. (b) $\qty{0.300}{J}$ and $e = 0.791$. (c) $\qty{5.27}{m/s}$. (d) At $x = 0$.
:::

::: solution exr:bnc-loop-work
Write $F_0 = \qty{250}{N}$ and $X = \qty{8}{mm}$. (a) The work of the squash is $\int_0^X F_0 (x/X)^{3/2}\,\mathrm{d}x = \frac25 F_0 X = \frac25 \times \qty{250}{N} \times \qty{0.008}{m} = \qty{0.800}{J}$. The ball gets back $\int_0^X F_0 (x/X)^3\,\mathrm{d}x = \frac14 F_0 X = \qty{0.500}{J}$. (b) The loop encloses $\qty{0.800}{J} - \qty{0.500}{J} = \qty{0.300}{J}$. All the kinetic energy goes into the squash, so $\frac12 m v^2 = \qty{0.800}{J}$, and by @eq:bnc-loop-area $1 - e^2 = 0.300/0.800$. So $e^2 = 0.625$ and $e = 0.791$. (c) $v = \sqrt{2 \times \qty{0.800}{J}/\qty{0.0577}{kg}} = \qty{5.27}{m/s}$. (d) Both curves reach zero only at $x = 0$, so the model ball leaves the floor with its full round shape. A real ball recovers its shape more slowly than it leaves, and it leaves the floor when the force falls to zero while it is still a little flat.
:::

::: answer exr:bnc-squash-cooling
(a) $\qty{4.31}{W}$. (b) A rise of $\qty{21.5}{K}$, so about $\qty{44.5}{°C}$. (c) $\qty{269}{s}$, about four and a half minutes. (d) The real ball warms more slowly and less.
:::

::: solution exr:bnc-squash-cooling
(a) By @ex:bnc-squash-warm each hit loses $\qty{8.613}{J}$. At 30 hits a minute, one hit every $\qty{2}{s}$, the mean power is $P = \qty{8.613}{J}/\qty{2}{s} = \qty{4.307}{W}$. (b) The ball stops warming when it gives heat to the air as fast as it gains it: $\beta\,\Delta T = P$, so $\Delta T = \qty{4.307}{W}/\qty{0.20}{W/K} = \qty{21.53}{K}$, and the ball reaches $\qty{44.5}{°C}$. (c) With $\Delta T = T - T_\mathrm{air}$ the equation is $mc\,\mathrm{d}\Delta T/\mathrm{d}t = P - \beta\Delta T$. From $\Delta T = 0$ at $t = 0$ its solution is $\Delta T = (P/\beta)\left(1 - \mathrm{e}^{-t/t_0}\right)$ with the time constant $t_0 = mc/\beta$. Here $mc = \qty{0.024}{kg} \times \qty{1880}{J/(kg K)} = \qty{45.12}{J/K}$ and $t_0 = \qty{225.6}{s}$. The rise reaches $\qty{15}{K}$ at $t = -t_0\ln(1 - 15/21.53) = \qty{225.6}{s} \times 1.193 = \qty{269}{s}$. (d) As the ball warms, $e$ grows and each hit loses less energy, so $P$ falls. The ball warms more slowly than the model says, and its steady rise is less than $\qty{21.5}{K}$.
:::

::: answer exr:bnc-tennis-drag
(a) $v_t = \qty{22.1}{m/s}$, and the ball reaches the floor at $\qty{6.88}{m/s}$ in place of $\qty{7.06}{m/s}$. (b) $e$ from $0.757$ to $0.793$, in place of $0.728$ to $0.762$. (c) $e$ from $0.783$ to $0.802$, in place of $0.758$ to $0.776$. The air changes $e$ of the tennis ball a little more.
:::

::: solution exr:bnc-tennis-drag
(a) The area is $A = \pi (\qty{0.0335}{m})^2 = \qty{3.526e-3}{m^2}$, and $v_t = \sqrt{2mg/(\rho C_\mathrm{D} A)} = \qty{22.06}{m/s}$. Then $2gh_0/v_t^2 = 0.1024$, and by @eq:bnc-fall-drag $v = \qty{22.06}{m/s} \times \sqrt{1 - \mathrm{e}^{-0.1024}} = \qty{6.882}{m/s}$. With no air the speed is $\sqrt{2gh_0} = \qty{7.059}{m/s}$. (b) As in @ex:bnc-pingpong-test, $v' = v_t\sqrt{\mathrm{e}^{2gh_1/v_t^2} - 1}$. For $h_1 = \qty{1.3462}{m}$ this is $\qty{5.210}{m/s}$, so $e = 5.210/6.882 = 0.757$. For $h_1 = \qty{1.4732}{m}$ it is $\qty{5.457}{m/s}$ and $e = 0.793$. With no air the band gives $0.728$ to $0.762$. (c) For the basketball $v_t = \qty{20.91}{m/s}$, $2gh_0/v_t^2 = 0.0808$, and $v = \qty{5.825}{m/s}$ in place of $\qty{5.943}{m/s}$. The band gives $v' = \qty{4.559}{m/s}$ to $\qty{4.671}{m/s}$, so $e = 0.783$ to $0.802$. The air raises $e$ by $0.029$ to $0.031$ for the tennis ball and by $0.024$ to $0.026$ for the basketball. For the basketball the change is larger than the width of the band of the rule, $0.018$. For the tennis ball it is nearly as large as the band, $0.034$. So a test that leaves out the air is not exact.
:::

::: answer exr:bnc-model-peak
(b) The peak is $\qty{236}{N}$, at $t = \qty{1.99}{ms}$. (c) $F = 0$ at $t = \qty{4.55}{ms}$, which is $0.942\,t_\mathrm{c}$.
:::

::: hint exr:bnc-model-peak
(a) With $k = m\omega_0^2$ and $b = m\gamma$, $F = m(\omega_0^2 x + \gamma\dot x)$. Differentiate $x(t)$ and collect the terms in $\sin$ and in $\cos$. (b) Write $F \propto \mathrm{e}^{-\gamma t/2}(A\sin\omega_\mathrm{d}t + B\cos\omega_\mathrm{d}t)$ and set $\mathrm{d}F/\mathrm{d}t = 0$; this gives $\tan(\omega_\mathrm{d}t) = (\omega_\mathrm{d}A - \gamma B/2)/(\gamma A/2 + \omega_\mathrm{d}B)$. Take $\omega_\mathrm{d} = \qty{650.8}{rad/s}$, $\gamma = \qty{119.2}{s^{-1}}$ and $\omega_0 = \qty{653.6}{rad/s}$ from the example. (c) $F = 0$ where $\tan(\omega_\mathrm{d}t) = -B/A$, in the second half of the swing. A real ball leaves the floor there, a little before $t_\mathrm{c}$, while it is still squashed.
:::

::: answer exr:bnc-lab-warm
(a) $e_n = 0.567$, $0.562$, $0.587$, $0.571$ and $0.558$, at $v_n = 2.39$, $1.35$, $0.76$, $0.45$ and $\qty{0.26}{m/s}$, with $\sigma_{e_n} = 0.004$, $0.007$, $0.013$, $0.021$ and $0.037$. (b) No change is seen. (c) $0.569 \pm 0.006$. (d) $e_0 = 0.539 \pm 0.002$ is lower by about five standard uncertainties.
:::

::: solution exr:bnc-lab-warm
(a) The intervals are $\tau_1$ to $\tau_6 = 0.487$, $0.276$, $0.155$, $0.091$, $0.052$ and $\qty{0.029}{s}$. By @eq:e-from-intervals $e_1 = 0.276/0.487 = 0.567$ at $v_1 = g\tau_1/2 = \qty{2.39}{m/s}$, and by @eq:e-uncertainty $\sigma_{e_1} = (\qty{1}{ms}/\qty{0.487}{s})\sqrt{1 + 1.567^2 + 0.567^2} = 0.004$. The other bounces give the values of the answer in the same way. (b) All five values lie within about one standard uncertainty of $0.567$, so this record shows no change of $e$ with the speed between $\qty{0.26}{m/s}$ and $\qty{2.4}{m/s}$. The errors grow from $0.004$ to $0.037$ because the intervals become short. (c) $(0.029/0.487)^{1/5} = 0.5688$. The intervals $\tau_1$ and $\tau_6$ share no click, so their errors $\sqrt2\,\sigma$ are independent, and $\sigma/0.5688 = \frac15\sqrt{(\sqrt2 \times 0.001/0.029)^2 + (\sqrt2 \times 0.001/0.487)^2} = 0.0098$, so the mean is $0.569 \pm 0.006$. Neighbouring values $e_n$ and $e_{n+1}$ share the interval $\tau_{n+1}$, which is in the numerator of one and the denominator of the other. Their errors are correlated, and a mean that treats them as independent gives a wrong uncertainty. The product of the five $e_n$ is $\tau_6/\tau_1$, so the safer mean uses only these two intervals. (d) The difference is $0.569 - 0.539 = 0.030$, and its uncertainty is $\sqrt{0.0056^2 + 0.002^2} = 0.006$, so it is about five standard uncertainties. The first bounce, at $\qty{4.43}{m/s}$, loses more energy than the slower bounces: $e$ falls at higher speeds. The rules test, at $\qty{7.06}{m/s}$, would give a lower $e$ still. The record is simulated, and the model that made it has this trend built in; your own record tests whether a real ball has it.
:::

::: answer exr:bnc-pingpong-table
(b) It slides: $u = \qty{6.0}{m/s}$ is more than the limit $\qty{3.56}{m/s}$. (c) $v_x' = \qty{4.58}{m/s}$, $a' = \qty{2.14}{m/s}$ and $v_y' = \qty{2.7}{m/s}$. (d) $26.6°$ before and $30.5°$ after.
:::

::: solution exr:bnc-pingpong-table
(a) Let the friction give the impulse $J_x$ against the slip. It changes $v_x$ by $-J_x/m$ and, by its torque $J_x R$ about the centre, changes $a = R\omega$ by $J_x R^2/I = J_x/(\kappa m)$. The ball rolls at the end if $v_x - J_x/m = a + J_x/(\kappa m)$, which needs $J_x = m u\,\kappa/(1 + \kappa)$. The floor gives the normal impulse $(1 + e)m v_y$, and the friction can give at most $\mu$ times this. So the ball rolls if $|u|\,\kappa/(1 + \kappa) \le \mu(1 + e)v_y$. For $\kappa = \frac25$ the factor $(1 + \kappa)/\kappa$ is $\frac72$, as in @eq:bnc-roll-condition. (b) For $\kappa = \frac23$ the factor is $\frac52$, and the limit is $\frac52 \times 0.25 \times 1.9 \times \qty{3.0}{m/s} = \qty{3.56}{m/s}$. With no spin, $u = v_x = \qty{6.0}{m/s}$, so the ball slides through the whole contact. (c) The friction gives its largest impulse, $\mu(1 + e)m v_y$, so $v_x' = \qty{6.0}{m/s} - 0.25 \times 1.9 \times \qty{3.0}{m/s} = \qty{4.575}{m/s}$ and $a' = \qty{1.425}{m/s}/\kappa = \qty{2.138}{m/s}$, topspin. $v_y' = e v_y = \qty{2.7}{m/s}$. (d) Before the bounce, $\arctan(3.0/6.0) = 26.6°$. After it, $\arctan(2.7/4.575) = 30.5°$. The ball leaves more steeply than it came, because the friction takes more of $v_x$ than the bounce takes of $v_y$.
:::

::: answer exr:bnc-racket-cop
(a) $\qty{0.509}{m}$ from the butt. (b) $I_\mathrm{cm} = \qty{0.0140}{kg m^2}$, and the centre of percussion is $\qty{0.477}{m}$ from the butt. It moves toward the hand.
:::

::: solution exr:bnc-racket-cop
(a) The centre of mass is $d = \qty{0.33}{m} - \qty{0.10}{m} = \qty{0.23}{m}$ from the hand. By @eq:bnc-percussion, $q_\mathrm{c} = \qty{0.032}{kg m^2}/(\qty{0.34}{kg} \times \qty{0.23}{m}) = \qty{0.409}{m}$ from the hand, which is $\qty{0.509}{m}$ from the butt. (b) By the parallel axis theorem (M1, @eq:parallel-axis), $I_\mathrm{cm} = \qty{0.032}{kg m^2} - \qty{0.34}{kg} \times (\qty{0.23}{m})^2 = \qty{0.01401}{kg m^2}$. For a hand at $\qty{0.05}{m}$, $d = \qty{0.28}{m}$ and $I_\mathrm{P} = \qty{0.01401}{kg m^2} + \qty{0.34}{kg} \times (\qty{0.28}{m})^2 = \qty{0.04067}{kg m^2}$. Then $q_\mathrm{c} = \qty{0.04067}{kg m^2}/(\qty{0.34}{kg} \times \qty{0.28}{m}) = \qty{0.427}{m}$ from the hand, $\qty{0.477}{m}$ from the butt. The hand moved $\qty{5}{cm}$ toward the butt, and the centre of percussion moved $\qty{3.2}{cm}$ the same way, toward the hand.
:::

::: answer exr:bnc-bat-percussion
(a) $\qty{0.513}{m}$ from the knob, and $I_\mathrm{P} = \qty{0.170}{kg m^2}$. (b) $\qty{0.519}{m}$ from the hand, $\qty{0.669}{m}$ from the knob and $\qty{0.171}{m}$ from the end of the barrel. (c) Close to the node $\qty{17}{cm}$ from the end of the barrel.
:::

::: solution exr:bnc-bat-percussion
(a) The rod has its centre at $\qty{0.42}{m}$ from the knob, so the centre of mass of the bat is $(\qty{0.60}{kg} \times \qty{0.42}{m} + \qty{0.30}{kg} \times \qty{0.70}{m})/\qty{0.90}{kg} = \qty{0.513}{m}$ from the knob, and $d = \qty{0.363}{m}$ from the hand. About the hand the rod gives, by the parallel axis theorem, $\frac{1}{12} \times \qty{0.60}{kg} \times (\qty{0.84}{m})^2 + \qty{0.60}{kg} \times (\qty{0.27}{m})^2 = \qty{0.0790}{kg m^2}$, and the point mass gives $\qty{0.30}{kg} \times (\qty{0.55}{m})^2 = \qty{0.0908}{kg m^2}$. So $I_\mathrm{P} = \qty{0.170}{kg m^2}$. (b) By @eq:bnc-percussion, $q_\mathrm{c} = \qty{0.1698}{kg m^2}/(\qty{0.90}{kg} \times \qty{0.3633}{m}) = \qty{0.519}{m}$ from the hand. This is $\qty{0.669}{m}$ from the knob and $\qty{0.84}{m} - \qty{0.669}{m} = \qty{0.171}{m}$ from the end of the barrel. (c) Cross found a node of the first mode $\qty{17}{cm}$ from the end of the barrel. In this model the centre of percussion lies within a centimetre of it, so a hit there gives the hand neither a jolt nor much vibration.
:::

::: answer exr:bnc-best-point
(b) $\qty{38.6}{m/s}$ at the centre of mass, $\qty{43.7}{m/s}$ at $2L/3$ and $\qty{34.3}{m/s}$ at the tip. (c) At $z = \qty{0.58}{m}$, $\qty{0.26}{m}$ from the tip, with $\qty{43.8}{m/s}$. (d) At the centre of mass.
:::

::: hint exr:bnc-best-point
(a) During the hit the point of impact acts as a free body of mass $m_\mathrm{eff}$ that moves at $\Omega z$ toward the ball. Use the momentum and the rule of @eq:collision-e for the ball and this body. (b) Here $I_\mathrm{cm} = ML^2/12$ and $s = z - L/2$. At the centre of mass $m_\mathrm{eff} = M$; at the tip $m_\mathrm{eff} = M/4$. (c) Compute $v_\mathrm{out}$ at many points, or set its derivative to zero. Further out the bat moves faster, but it seems lighter. (d) For $\Omega = 0$ only the first term is left, and it is largest where $m_\mathrm{eff}$ is largest.
:::

::: answer exr:bnc-stack-unequal
(b) $v_\mathrm{top} = \qty{7.73}{m/s}$ and $H = \qty{3.05}{m}$. (c) $\qty{2.87}{m}$. (d) Two elastic balls give $\qty{7.02}{m}$.
:::

::: solution exr:bnc-stack-unequal
(a) The basketball leaves the floor at $e_1 v$ upward and at once meets the tennis ball, which still moves down at $v$. Take up as positive, and let the basketball leave the collision at $V$. The momentum gives $M e_1 v - m v = M V + m v_\mathrm{top}$, and the rule of restitution gives $v_\mathrm{top} - V = e_2(e_1 v + v)$. Put $V$ from the second equation into the first and divide by $M$, with $r = m/M$; this gives the result. (b) Here $r = 57.7/600 = 0.0962$, so $v_\mathrm{top}/v = (0.77 - 0.0962 + 0.70 \times 1.77)/1.0962 = 1.745$. With $v = \sqrt{2\const{g} \times \qty{1.00}{m}} = \qty{4.43}{m/s}$, $v_\mathrm{top} = \qty{7.73}{m/s}$, and the ball rises to $v_\mathrm{top}^2/(2g) = 1.745^2 \times \qty{1.00}{m} = \qty{3.05}{m}$. (c) By @eq:bnc-rise-drag with $v_\mathrm{top}$ in place of $v'$, $H = \frac{(\qty{22}{m/s})^2}{2\const{g}}\ln\!\left(1 + \frac{(\qty{7.73}{m/s})^2}{(\qty{22}{m/s})^2}\right) = \qty{24.67}{m} \times 0.1164 = \qty{2.87}{m}$. (d) With $e_1 = e_2 = 1$ the factor is $(3 - r)/(1 + r) = 2.649$, and $H = 2.649^2 \times \qty{1.00}{m} = \qty{7.02}{m}$. The losses take more than half of the height, and the air takes a further $6$ percent.
:::

::: answer exr:bnc-three-ball-e
(c) Five balls: four give $9.50\,v$ and five give $17.9\,v$.
:::

::: hint exr:bnc-three-ball-e
(a) Use induction. Ball $n$ leaves at $u_n$ and meets ball $n + 1$, which still moves down at $v$; their relative speed is $u_n + v$. A ball far lighter than the one below leaves at $u_{n+1} = u_n + e(u_n + v)$, so $u_{n+1} + v = (1 + e)(u_n + v)$. Start from $u_1 = ev$, the bounce of the bottom ball on the floor. (b) $(1 + e)^2 - 1 = e(2 + e)$, and for $e = 1$, $2^n - 1$. (c) Solve $(1.8)^n - 1 \ge 10$. (d) Think of the mass ratios, the order of the collisions, the aim and the air on a small top ball.
:::
