---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $\const{g}$ for the free-fall acceleration unless the problem gives other values, and leave out the air unless the problem says otherwise. A value marked as a model value is a round number for a model, not a measurement.

## The standing jump

::: exercise exr:jmp-hang-time (Hang time) {level=1 kind=computation}
A basketball player jumps, and the centre of mass rises $\qty{0.90}{m}$ from take-off to the top. The player lands in the posture of take-off. (a) Find the take-off speed and the flight time. (b) Find the time $t_\mathrm{top}$ that the centre of mass spends in the top $\qty{0.30}{m}$ of its rise, as in @fig:jmp-exr-hang. What fraction of the flight is this? (c) Find the speed of the centre of mass at $\qty{0.60}{m}$ above take-off. Why does the player seem to hang in the air?
:::

::: figure fig:jmp-exr-hang {fig=b1-02-exr-hang width=0.65}
The height $y$ of the centre of mass against the time in a jump that rises $\qty{0.90}{m}$. The shaded band is the top $\qty{0.30}{m}$ of the rise, and the arrow marks the time $t_\mathrm{top}$ that the centre of mass spends in it.
:::

::: exercise exr:jmp-trapezoid (A force plate record in three parts) {level=2 kind=computation}
A person of $\qty{60}{kg}$ makes a squat jump from rest. @fig:jmp-exr-trapezoid is a model of the force plate record. $F_\mathrm{N}$ rises in a straight line from the weight at $t = 0$ to $\qty{1400}{N}$ at $\qty{0.10}{s}$. It stays at $\qty{1400}{N}$ to $\qty{0.25}{s}$, and falls in a straight line to zero at take-off, at $\qty{0.32}{s}$. (a) Find the impulse of $F_\mathrm{N}$ and the net impulse of the push. (b) Find the take-off speed and the height of the jump. (c) At what time is the upward speed largest, and what is it? (d) Find the mean force over the time, as a multiple of the weight. The area under the speed gives a push distance of $d = \qty{0.480}{m}$. Find the mean force over the distance with @eq:jmp-push-height, and compare the two means.
:::

::: figure fig:jmp-exr-trapezoid {fig=b1-02-exr-trapezoid width=0.7}
The ground force $F_\mathrm{N}$ of a squat jump of a person of $\qty{60}{kg}$ against the time, a model record. The force rises from the weight, stays level and falls to zero at take-off. The level line is the weight $mg$.
:::

::: exercise exr:jmp-force-means (Two means of a falling force) {level=3 kind=derivation}
In a squat jump from rest at $t = 0$, let the ground force fall in a straight line, $F_\mathrm{N} = mg\,(3 - 2t/t_\mathrm{p})$, up to take-off at $t_\mathrm{p}$. The model leaves out the short last fall of the force from $mg$ to zero. (a) Find $v(t)$, the take-off speed $v_0$, the push distance $d$ and the height $h$, in terms of $g$ and $t_\mathrm{p}$. (b) Show that the mean force over the time is $2\,mg$ and the mean force over the distance is $1.75\,mg$, for every $t_\mathrm{p}$. (c) Show that for any push the mean force over the distance is $\int F_\mathrm{N} v\,\mathrm{d}t \big/ \int v\,\mathrm{d}t$. Explain why a force that falls while the speed rises has a mean over the distance below its mean over the time.
:::

## The power of a jump

::: exercise exr:jmp-two-stage (A push in two stages) {level=2 kind=computation}
A person of $\qty{70}{kg}$ makes a squat jump from rest. In a model of the push, the ground force is $2.6\,mg$ for $\qty{0.12}{s}$ and then $1.6\,mg$ for $\qty{0.16}{s}$, up to take-off. @fig:jmp-exr-two-stage shows the force and the power. (a) Find the speed at the step of the force and at take-off. (b) Find the push distance, the height of the jump, the energy of the push and the mean power. (c) Find the power at the instant before the step, at the instant after it and at take-off. (d) Find the ratio of the peak power to the mean power. Compare it with a constant push and with the model record of @sec:jmp-power.
:::

::: figure fig:jmp-exr-two-stage {fig=b1-02-exr-two-stage width=0.75}
A squat jump with a push in two stages, a model. Top: the ground force per weight against the time. Bottom: the power $P = F_\mathrm{N} v$ in kilowatts, with the mean power over the push (dashed).
:::

::: exercise exr:jmp-power-limit (When the power is the limit) {level=2 kind=computation}
Take the model values that jump muscle gives at most $\qty{300}{W}$ per kilogram and that the fraction $\phi = 0.20$ of the body is jump muscle. A person makes a squat jump with a constant force over the push distance $d$. (a) Show that the peak power per kilogram of body comes at take-off and is $g(1 + h/d)\sqrt{2gh}$. (b) For $d = \qty{0.45}{m}$, find the height at which the peak power reaches the limit (@fig:jmp-exr-power-limit). Find the force per weight and the push time. (c) Find the height for $d = \qty{0.30}{m}$ and $d = \qty{0.60}{m}$. Does a deeper crouch help when the power sets the limit? (d) Show that the mean power per kilogram is half of the peak, whatever $d$ is.
:::

::: figure fig:jmp-exr-power-limit {fig=b1-02-exr-power-limit width=0.75}
The peak power per kilogram of body of a constant push against the height of the jump, for two push distances. The dashed level line is the limit of the problem, and the dots mark where each curve meets it.
:::

## Running fast

::: exercise exr:jmp-jogger-step (A jogger from a video) {level=1 kind=computation}
A jogger runs at $\qty{4.0}{m/s}$ and makes 2.9 steps a second. A video gives a contact time of $\qty{0.24}{s}$. (a) Find the step length and the step time. (b) Find the aerial time, the mean vertical force in the contact per weight, and the peak force per weight of a half sine by @eq:jmp-fmax. (c) Find the swing time from @eq:jmp-swing and the contact length. Check that @eq:jmp-step-length gives the step length of (a).
:::

::: exercise exr:jmp-swing-shorter (A faster swing) {level=2 kind=computation}
In @mod:jmp-runner take $L_\mathrm{c} = \qty{1.0}{m}$ and a mean force in the contact of $\bar F_\mathrm{c}/W = 2.3$. (a) Find the top speed for $t_\mathrm{sw} = \qty{0.34}{s}$, with the contact time, the aerial time and the step frequency. (b) A runner with the same force and contact length swings the leg in $\qty{0.32}{s}$. Find the top speed and the gain in percent. (c) What force per weight would give the same gain with $t_\mathrm{sw} = \qty{0.34}{s}$? (d) Show that the step length is the same in (a) and (b). @fig:jmp-exr-swing shows the top speed against the force for the two swing times.
:::

::: figure fig:jmp-exr-swing {fig=b1-02-exr-swing width=0.7}
The top speed of @eq:jmp-top-speed against the mean force in the contact per weight, with $L_\mathrm{c} = \qty{1.0}{m}$, for two swing times. The dots mark $\bar F_\mathrm{c}/W = 2.3$.
:::

::: exercise exr:jmp-speed-limit (A limit on the rate of force) {level=3 kind=derivation}
Weyand and his colleagues found that the time to apply the force, not the force itself, limits the speed. As a model, let the mean force per weight in the contact grow with the contact time, $\bar F_\mathrm{c}/W = r\,t_\mathrm{c}$, with a fixed rate $r$. (a) With $L_\mathrm{c} = v t_\mathrm{c}$, show that @eq:jmp-top-speed becomes $t_\mathrm{sw} v^2 + L_\mathrm{c} v - 2rL_\mathrm{c}^2 = 0$. (b) Take $r$ from the sprinters at top speed, 2.08 weights in $\qty{0.108}{s}$, with $L_\mathrm{c} = \qty{1.0}{m}$ and $t_\mathrm{sw} = \qty{0.34}{s}$. Find the top speed. (c) Find the top speed for a rate 10 percent larger. What rate does a top speed of $\qty{12.35}{m/s}$ need? (d) Find the top speed for $L_\mathrm{c} = \qty{1.2}{m}$ at the rate of (b).
:::

## Legs as springs

::: exercise exr:jmp-pogo (A pogo stick) {level=1 kind=computation}
A child on a pogo stick has a mass of $\qty{45}{kg}$ with the stick. Treat the spring of the stick, $k = \qty{8.0}{kN/m}$, as the massless leg of @mod:jmp-spring-mass. The child lands at $v_\mathrm{l} = \qty{2.0}{m/s}$. (a) Find $\omega$ and the half period. (b) Find the sag $s_\mathrm{e}$, the amplitude $A$ and the peak force, also as a multiple of the weight. (c) Find the exact contact time. (d) Find the flight time and the number of bounces a second. (e) Find the largest compression of the spring and the rise of the centre of mass in the flight.
:::

::: exercise exr:jmp-faster-run (The runner speeds up) {level=2 kind=computation}
The runner of @ex:jmp-run-stiffness, of $\qty{70}{kg}$ with $L_0 = \qty{0.90}{m}$, now runs at $\qty{7.0}{m/s}$. A video gives $t_\mathrm{c} = \qty{0.16}{s}$ and $t_\mathrm{a} = \qty{0.14}{s}$. (a) Find $F_\mathrm{max}$, $\Delta y$ and $k_\mathrm{vert}$. (b) Find $\Delta L$ and $k_\mathrm{leg}$. (c) Find the angle $\theta_0$ of the leg at touch-down, at this speed and at $\qty{5.0}{m/s}$ (@fig:jmp-exr-leg-angle). (d) Which stiffness changes with the speed, and which stays nearly the same? Compare with @fig:jmp-stiffness-speed.
:::

::: figure fig:jmp-exr-leg-angle {fig=b1-02-exr-leg-angle width=0.6}
One contact of the runner, drawn to scale, seen from the side. The leg is drawn at touch-down, in the middle of the contact and at take-off. The dashed arc has the rest length $L_0$, and $\theta_0$ is the angle of the leg from the vertical at touch-down. The dimensions mark the shortening $\Delta L$ and the contact length $v t_\mathrm{c}$.
:::

::: exercise exr:jmp-contact-approx (The contact time for a strong push) {level=3 kind=derivation}
Let $n = F_\mathrm{max}/(mg)$ for a hop on a spring leg. (a) Show from @eq:jmp-contact-exact that $t_\mathrm{c}/(\pi\sqrt{m/k}) = 1 + (2/\pi)\arcsin\bigl(1/(n - 1)\bigr)$. (b) For a large $n$, show that the factor is about $1 + 2/\bigl(\pi(n - 1)\bigr)$. Find the error of this form at $n = 2.5$, 3, 5 and 10 (@fig:jmp-exr-contact-factor). (c) A force plate shows that a person of $\qty{70}{kg}$ hops on the spot with $t_\mathrm{c} = \qty{0.25}{s}$ and a peak force of $3.0\,mg$. Find $k$ from the exact formula and from the half period of @eq:jmp-half-period. Which value is right, and why?
:::

::: figure fig:jmp-exr-contact-factor {fig=b1-02-exr-contact-factor width=0.7}
The contact time of a hop on a spring leg divided by the half period, against $n = F_\mathrm{max}/(mg)$. The solid curve is the exact factor and the dashed curve is the first-order form of the problem.
:::

## Size and the jump

::: exercise exr:jmp-cat (A cat jumps onto a table) {level=1 kind=computation}
A cat of $\qty{4.0}{kg}$ jumps from a crouch. Its centre of mass rises $h = \qty{1.0}{m}$ after a push of $d = \qty{0.25}{m}$; both are model values. (a) Find $w\phi$ from @eq:jmp-height-size. With $w = \qty{50}{J/kg}$, what fraction of jump muscle does the cat need? (b) Find the take-off speed and the push time for a constant force. (c) Find the mean power per kilogram of body by @eq:jmp-push-power, then add the lift in the push. Find the total per kilogram of muscle. (d) Find the force per weight in the push.
:::

::: exercise exr:jmp-beamon-altitude (The thin air of Mexico City) {level=2 kind=context}
Bob Beamon jumped $\qty{8.90}{m}$ in Mexico City in 1968 (@sec:jmp-scaling). The city lies at an altitude of $\qty{2240}{m}$ [@olympedia1968marathon], at a latitude of about $19^\circ$ north. There the formula for the normal gravity of @moritz2000, less $\qty{3.086e-6}{m/s^2}$ per metre of height, gives $g = \qty{9.779}{m/s^2}$. The standard atmosphere gives the air a density $\rho = \qty{0.982}{kg/m^3}$ there, against $\qty{1.225}{kg/m^3}$ at sea level [@ussa1976]. At sea level take $\const{g}$. (a) With the same take-off speed and angle, the range of the flight goes as $1/g$. How much did the lower $g$ add? (b) Take the model value that the air takes 2 percent of the range at sea level, in proportion to the density. How much did the thinner air add? (c) What would the jump have been at sea level? What part of the gain of $\qty{0.55}{m}$ over the old record do the two effects explain? What does this model leave out?
:::

::: exercise exr:jmp-arch-trunk (A heavy trunk in the flop) {level=3 kind=derivation}
@eq:jmp-arc-gap spreads the mass evenly along the arc. In a real body most of the mass is in the trunk, at the top of the arc. Take $\ell = \qty{1.8}{m}$ and $\alpha = \qty{1.0}{rad}$, as in @ex:jmp-fosbury. Put 2/3 of the mass evenly on the middle half of the arc and 1/3 evenly on the two outer quarters. (a) Find how far below the centre of the circle the centre of mass of each part lies, as a fraction of $R = \ell/(2\alpha)$. (b) Find $\delta$, and compare it with the even arc (@fig:jmp-exr-arch). (c) Find $\delta$ when the middle half holds 3/4 of the mass and when it holds all of it. What does this mean for the claim that the centre of mass passes below the bar?
:::

::: figure fig:jmp-exr-arch {fig=b1-02-exr-arch width=0.65}
A body bent over the bar as an arc of a circle, with a thick middle half for the trunk. The dots mark the centre of mass of the even arc and of the arc with the heavy trunk. The dimensions give the distances $\delta_\mathrm{uniform}$ and $\delta_\mathrm{trunk}$ below the top of the arc.
:::

## The lab

::: exercise exr:jmp-lab-tilt (A tilted phone) {level=1 kind=data}
In @lab:jmp-phone-jump, suppose the phone sits in the pouch tilted by the angle $\theta$ from the vertical, and the jump is straight up. The $y$ axis then reads $(F_\mathrm{N}/m)\cos\theta$. (a) Show that the still reading $R_0$, the sum of @eq:jmp-lab-speed and $v_0$ all scale by $\cos\theta$, and the height from $v_0$ by $\cos^2\theta$. (b) The sample result from $v_0$ is $\qty{37.7}{cm}$. What would a tilt of $\qty{10}{°}$ give, and a tilt of $\qty{20}{°}$? (c) What tilt would explain all of the difference from the $\qty{39.9}{cm}$ of the flight time? (d) Does the tilt change the flight time? Which reading of the phone would show the tilt?
:::

::: exercise exr:jmp-lab-landing (A low landing) {level=2 kind=data}
In the sample record of @lab:jmp-phone-jump the centre of mass lands lower than at take-off. Take the mean height from $v_0$ in the table, $\qty{37.74}{cm}$, as the true height. (a) Find $v_0$ and the flight time for a landing at the height of take-off. (b) Find the flight time and the height from @eq:jmp-height-flight when the landing is lower by $D = 1$, 2, 3, 4 and $\qty{5}{cm}$. Find the error $\Delta h$ of each, and show that $\Delta h \approx D/2$ for a small $D$ (@fig:jmp-exr-landing). (c) What drop would explain all of the mean difference of $\qty{2.14}{cm}$ in the table? (d) The count of the readings adds $\qty{6}{ms}$ to the flight. What error does it give at the flight time of (a)? Do the two causes explain the difference?
:::

::: figure fig:jmp-exr-landing {fig=b1-02-exr-landing width=0.75}
The error $\Delta h$ of the height from the flight time against the drop $D$ of the landing, at the mean take-off speed of the sample record (solid), and the line $D/2$ (dashed). The band is the mean difference of the two heights in the sample record, with its standard uncertainty.
:::

::: exercise exr:jmp-lab-pairs (Why pair the heights?) {level=3 kind=data}
Use the five pairs of heights in the table of @lab:jmp-phone-jump. (a) Find the standard uncertainty of the difference of the two means if you treat the two methods as unpaired, $u = \sqrt{u_1^2 + u_2^2}$. Compare it with the paired uncertainty of the five differences. How many uncertainties is the difference in each case? (b) Find the correlation of the two heights over the five jumps. Why does pairing help? (c) How many jumps would each way need to show the difference at three standard uncertainties? How many would each need for $u = \qty{0.1}{cm}$?
:::
