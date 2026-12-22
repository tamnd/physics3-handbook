---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $\const{g}$ for the free-fall acceleration unless the problem gives other values, and leave out the air unless the problem says otherwise. A value marked as a model value is a round number for a model, not a measurement.

## Measuring the bounce

::: exercise exr:bnc-energy-kept (How many bounces?) {level=1 kind=computation}
Four balls bounce on a hard floor with no air: a ping-pong ball with $e = 0.94$, a tennis ball with $e = 0.745$, a basketball with $e = 0.767$ and a cold squash ball with $e = 0.35$. Take $e$ to be the same at every bounce. (a) What fraction of its kinetic energy does each ball keep at a bounce? (b) @fig:bnc-exr-energy-kept shows the height after each bounce as a fraction of the drop height. After how many bounces does each ball first rise to less than $1$ percent of the drop height? (c) Why does the figure use a logarithmic axis for the height?
:::

::: figure fig:bnc-exr-energy-kept {fig=b1-03-exr-energy-kept width=0.75}
The height $h_n$ after the bounce $n$ as a fraction of the drop height $h_0$, on a logarithmic axis, for four balls with a constant $e$ and no air. The dashed line is $1$ percent of the drop height.
:::

::: exercise exr:bnc-height-unc (Does the ball pass?) {level=1 kind=computation}
A squash ball at $\qty{23}{°C}$ is dropped from $h_0 = (254.0 \pm 0.5)\ \mathrm{cm}$, and a video gives the top of its bounce at $h_1 = (31 \pm 1)\ \mathrm{cm}$. The rule asks for a bounce to at least $12$ percent of the drop height. (a) Find $e$ and its uncertainty with @eq:bnc-e-heights-unc. (b) How many standard uncertainties is $e$ above the lowest $e$ that the rule allows? Can the test tell whether the ball passes? (c) The rule compares $h_1$ with $0.12\,h_0$. How small must the uncertainty of $h_1$ be for the difference to be twice its standard uncertainty?
:::

::: exercise exr:bnc-squash-model (The spring and damper of a squash ball) {level=1 kind=computation}
In the spring and damper model a squash ball of $\qty{24}{g}$ has a contact time of $\qty{3.0}{ms}$, a model value, at every temperature. Cold, it has $e = 0.35$; warm, it has $e = 0.55$. (a) For each ball find $\omega_\mathrm{d}$, $\gamma$ and $\omega_0$ with @eq:bnc-contact-time and @eq:bnc-damper-e. (b) Find the stiffness $k$ and the damping constant $b$ of each ball. (c) Which of the two constants does the warming change more? Compare with the cause of the change in @sec:bnc-where-energy-goes.
:::

## Where the energy goes

::: exercise exr:bnc-hertz-scaling (Faster and shorter) {level=1 kind=computation}
A steel ball dropped from $\qty{0.10}{m}$ onto a steel block stays in contact for $\qty{50}{µs}$. Take the contact to follow the law of Hertz, @eq:bnc-hertz, with no losses. (a) Find the contact time for a drop from $\qty{1.0}{m}$. (b) By what factor does the largest squash $x_\mathrm{m}$ grow? (c) By what factor does the peak force $K x_\mathrm{m}^{3/2}$ grow? Compare it with the factor for the speed.
:::

::: exercise exr:bnc-loop-work (The loop of a model ball) {level=2 kind=computation}
In a model of a tennis ball of $\qty{57.7}{g}$, the force of the floor on the ball while it squashes is $F = \qty{250}{N} \times (x/\qty{8}{mm})^{3/2}$, up to the largest squash $x_\mathrm{m} = \qty{8}{mm}$. While the ball springs back the force is $F = \qty{250}{N} \times (x/\qty{8}{mm})^{3}$, as in @fig:bnc-exr-loop. (a) Find the work done on the ball in the squash and the work that the ball gets back. (b) Find the energy lost, and $e$ from @eq:bnc-loop-area. (c) At what speed did the ball hit the floor? (d) Where does the force of the loop fall to zero, and what does the model assume there?
:::

::: figure fig:bnc-exr-loop {fig=b1-03-exr-loop width=0.7}
The force of the floor on a model tennis ball against its squash. The upper curve is the squash, $F \propto x^{3/2}$; the lower curve is the spring back, $F \propto x^3$. Both end at $\qty{250}{N}$ at $x = \qty{8}{mm}$. The shaded area between the curves is the energy lost.
:::

::: exercise exr:bnc-squash-cooling (A squash ball in a rally) {level=2 kind=computation}
A squash ball of $\qty{24}{g}$ at $\qty{23}{°C}$ is hit 30 times a minute at $\qty{30}{m/s}$, with $e = 0.45$ at each hit, as in @ex:bnc-squash-warm. Take that all the lost energy stays in the ball, and that the ball gives heat to the air at the rate $\beta\,(T - T_\mathrm{air})$ with $\beta = \qty{0.20}{W/K}$, a model value. Take the specific heat capacity of @ex:bnc-squash-warm. (a) Find the mean power of the losses. (b) Find the temperature at which the ball stops warming. (c) Solve $mc\,\mathrm{d}T/\mathrm{d}t = P - \beta(T - T_\mathrm{air})$, and find the time for the ball to warm by $\qty{15}{K}$. @fig:bnc-exr-cooling draws the solution. (d) The model keeps $e$ fixed. How does the real change of $e$ with the temperature change the answer?
:::

::: figure fig:bnc-exr-cooling {fig=b1-03-exr-cooling width=0.75}
The rise in temperature of a model squash ball in a rally against the time. The ball warms toward a steady rise, the dashed line. The dotted lines mark the time at which the rise reaches $\qty{15}{K}$.
:::

::: exercise exr:bnc-tennis-drag (The air in the tennis test) {level=2 kind=computation}
Redo the analysis of @ex:bnc-pingpong-test for a tennis ball. Take $m = \qty{57.7}{g}$, a diameter of $\qty{6.7}{cm}$, $C_\mathrm{D} = 0.55$ and the density of the air $\rho = \qty{1.2}{kg/m^3}$. (a) Find the terminal speed and the speed at the floor for a drop from $\qty{254}{cm}$, with @eq:bnc-fall-drag. Compare with the speed with no air. (b) Find the range of $e$ that the rebound band of $134.62$ to $\qty{147.32}{cm}$ allows with the drag. (c) Do the same for a basketball of $\qty{600}{g}$ and diameter $\qty{23.9}{cm}$ with $C_\mathrm{D} = 0.5$, dropped from $\qty{1800}{mm}$ with a band of $1035$ to $\qty{1085}{mm}$. For which ball does the air change $e$ more?
:::

::: exercise exr:bnc-model-peak (The peak force of the model) {level=3 kind=derivation}
In the spring and damper model of @eq:bnc-spring-damper the floor pushes on the ball with $F = kx + b\dot x$. (a) Use the solution $x(t)$ of @sec:bnc-where-energy-goes to show that
$$ F(t) = m v\,\mathrm{e}^{-\gamma t/2}\left[\frac{\omega_0^2 - \gamma^2/2}{\omega_\mathrm{d}}\,\sin(\omega_\mathrm{d} t) + \gamma\cos(\omega_\mathrm{d} t)\right] . $$
(b) Find the time of the peak force and the peak force for the tennis ball of @ex:bnc-tennis-contact. (c) Show that $F$ falls to zero before $t_\mathrm{c}$, and find when. What does a real ball do at this moment?
:::

::: exercise exr:bnc-lab-warm (The warm ball of the lab) {level=2 kind=data}
Use the click times of the warm ball in the simulated record of @lab:bnc-squash-sound, with an error of $\qty{1}{ms}$ in each click. (a) Find the intervals $\tau_n$, and $e_n$, $v_n$ and $\sigma_{e_n}$ for $n = 1$ to $5$ with @eq:e-from-intervals and @eq:e-uncertainty. (b) Does $e_n$ change with the speed within its errors? (c) Find the mean $(\tau_6/\tau_1)^{1/5}$ and its uncertainty. Why is this mean safer than the mean of the five $e_n$? (d) Compare the mean with $e_0$ of the first bounce. What does the difference tell you about $e$ at higher speeds?
:::

## Spin and angle

::: exercise exr:bnc-pingpong-table (A ping-pong ball on the table) {level=2 kind=computation}
A ping-pong ball with no spin hits the table at $v_x = \qty{6.0}{m/s}$ along the table and $v_y = \qty{3.0}{m/s}$ down. Take $e = 0.9$, $\mu = 0.25$ and the ball as a thin shell, with $I = \frac23 m R^2$. (a) Redo the derivation of @eq:bnc-roll-condition for a ball with $I = \kappa m R^2$, and show that the ball rolls at the end of the contact if $|u| \le \mu(1 + e)v_y(1 + \kappa)/\kappa$. (b) Does this ball roll or slide? (c) Find $v_x'$, $a' = R\omega'$ and $v_y'$ after the bounce. (d) Find the angles of the path to the table before and after the bounce, as in @fig:bnc-exr-table.
:::

::: figure fig:bnc-exr-table {fig=b1-03-exr-table width=0.75}
A ping-pong ball with no spin bounces on a table. It arrives at the angle $\theta_\mathrm{in}$ to the table and leaves at $\theta_\mathrm{out}$, with topspin from the friction. The arrows show the velocity before and after the bounce.
:::

## Bats and rackets

::: exercise exr:bnc-racket-cop (The centre of percussion of a racket) {level=1 kind=computation}
A model racket has a mass of $\qty{0.34}{kg}$ and its centre of mass $\qty{0.33}{m}$ from the butt. Its moment of inertia about an axis $\qty{0.10}{m}$ from the butt, across the frame, is $\qty{0.032}{kg m^2}$. (a) A player holds it at $\qty{0.10}{m}$ from the butt. Where is the centre of percussion, measured from the butt? (b) Find $I_\mathrm{cm}$, and the centre of percussion for a hand at $\qty{0.05}{m}$ from the butt. Does a hand further down the handle move the centre of percussion toward the tip or toward the hand?
:::

::: exercise exr:bnc-bat-percussion (A bat with a heavy barrel) {level=2 kind=computation}
Model a wooden bat of length $\qty{0.84}{m}$ as a uniform rod of $\qty{0.60}{kg}$ and a point mass of $\qty{0.30}{kg}$ at $\qty{0.70}{m}$ from the knob, the end of the handle, as in @fig:bnc-exr-bat. A player holds it at $\qty{0.15}{m}$ from the knob. (a) Find the centre of mass and the moment of inertia about the hand. (b) Find the centre of percussion with @eq:bnc-percussion. How far is it from the end of the barrel? (c) Compare it with the node that Cross found in @sec:bnc-bats-and-rackets.
:::

::: figure fig:bnc-exr-bat {fig=b1-03-exr-bat width=0.8}
A model bat: a uniform rod with a point mass in the barrel. The hand is near the knob. The marks show the centre of mass and the centre of percussion for this hand.
:::

::: exercise exr:bnc-best-point (The best point of a swung bat) {level=3 kind=computation}
A uniform bat of length $L = \qty{0.84}{m}$ and mass $M = \qty{0.885}{kg}$ turns about its knob at $\Omega = \qty{50}{rad/s}$ at the moment of the hit, so a point at the distance $z$ from the knob moves at $\Omega z$. A ball of $\qty{0.145}{kg}$ meets it head on at $\qty{40}{m/s}$, with $e = 0.5$ for the ball and the bat. Treat the bat as free during the hit, as in @sec:bnc-bats-and-rackets. (a) Use @eq:bnc-effective-mass to show that the ball leaves at
$$ v_\mathrm{out} = \frac{(e - r)\,v_\mathrm{b} + (1 + e)\,\Omega z}{1 + r} , \qquad r = \frac{m_\mathrm{ball}}{m_\mathrm{eff}(z)} . $$
(b) Find $v_\mathrm{out}$ at the centre of mass, at $z = 2L/3$ and at the tip. (c) Find the point of the fastest ball, as in @fig:bnc-exr-best-point. (d) Where is the best point for a bat at rest?
:::

::: figure fig:bnc-exr-best-point {fig=b1-03-exr-best-point width=0.75}
The speed of the ball after the hit against the point of impact on a swung model bat, measured from the knob. The marks show the centre of mass, the point $2L/3$ and the point of the fastest ball.
:::

## Stacked balls

::: exercise exr:bnc-stack-unequal (A tennis ball on a basketball) {level=2 kind=computation}
A tennis ball of $\qty{57.7}{g}$ sits on a basketball of $\qty{600}{g}$, and the two fall from $\qty{1.00}{m}$. The basketball bounces on the floor with $e_1 = 0.77$, and the two balls collide with $e_2 = 0.70$. (a) Show that the tennis ball leaves at
$$ v_\mathrm{top} = \frac{e_1 - r + e_2(1 + e_1)}{1 + r}\,v . $$
(b) Find how high the tennis ball rises with no air. (c) Find the height with the drag of a terminal speed of $\qty{22}{m/s}$, with @eq:bnc-rise-drag. (d) Compare with two elastic balls.
:::

::: exercise exr:bnc-three-ball-e (A stack with losses) {level=3 kind=derivation}
A stack of $n$ balls falls at the speed $v$ onto a hard floor. Each ball is much lighter than the one below it, and every collision has the same $e$. (a) Show that the top ball leaves at $u_n = \left[(1 + e)^n - 1\right] v$. (b) Check the result for $n = 2$ against @eq:bnc-stack with $r = 0$, and for $e = 1$ against @sec:bnc-stacked-balls. (c) With $e = 0.8$, how many balls give the top ball at least ten times the speed $v$? (d) Why does a real stack of many balls not reach this speed?
:::
