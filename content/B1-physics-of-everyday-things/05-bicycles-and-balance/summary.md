---
title: Summary
---

- Balance by steering. Seen from behind, a bicycle and its rider are an upside down pendulum that leans by $\phi$ about the contact line. Put the mass at one point at the distance $h$, and hold the handlebars straight. Then a still bicycle follows $\ddot\phi = \phi/T_\mathrm{f}^2$ for a small lean, with the time constant $T_\mathrm{f} = \sqrt{h/\const{g}}$ (@eq:bik-fall). From rest at $\phi_0$ it reaches $\phi_1$ at $t_1 = T_\mathrm{f}\operatorname{arcosh}(\phi_1/\phi_0)$ (@eq:bik-fall-time). For $h = \qty{1.1}{m}$, $T_\mathrm{f} = \qty{0.335}{s}$, and the fall from $5°$ to $30°$ takes $\qty{0.830}{s}$. The start enters only through a logarithm, so a still bicycle cannot stay up by luck. A rider balances by steering the contacts back under the centre of mass. A steer $\delta$ gives a circle of radius $R = w/\delta$ (@eq:bik-turn-radius). For small angles and a slow steer, $h\ddot\phi = \const{g}\phi - (v^2/w)\delta$ (@eq:bik-steer-lean). The steer that holds a lean is $\const{g}w\phi/v^2$. For $5°$ of lean it is $12.3°$ at $\qty{2.0}{m/s}$ but $1.59°$ at $\qty{20}{km/h}$, and at rest no steer helps. The front track swings about the back track. The tangent to the back track, drawn forward by $w$, lands on the front track (@sec:bik-balance-by-steering).
- Turning and leaning. In a steady turn on flat ground, the force of the ground points along the bicycle to the centre of mass. The lean is $\tan\phi = v^2/(\const{g}R)$ (@eq:bik-lean), with $R$ the radius of the path of the centre of mass. It does not depend on the mass or the height, and it is $17.5°$ at $\qty{20}{km/h}$ on a turn of $\qty{10}{m}$. Static friction limits the lean to $\tan\phi \le \mu_s$ (@eq:bik-lean-limit). The smallest radius is $R_\mathrm{min} = v^2/(\mu_s\const{g})$ (@eq:bik-min-radius), $\qty{3.93}{m}$ at $\qty{20}{km/h}$ with $\mu_s = 0.8$. Braking or pedalling hard in a turn leaves less friction for the turn. To lean into a turn, the rider first steers the other way, which is countersteering: to turn left, you first steer right. A countersteer of $2°$ at $\qty{20}{km/h}$ gives about $1°$ of lean in $\qty{0.20}{s}$ (@sec:bik-turning).
- Steering geometry. The steering axis makes the head angle $\theta$ with the ground, and the fork puts the axle ahead of it by the offset $d$. The trail is $c = (r\cos\theta - d)/\sin\theta$ (@eq:bik-trail). The normal trail, the distance of the contact point from the axis, is $c_\mathrm{n} = r\cos\theta - d$ (@eq:bik-normal-trail). Both hold for a thin tyre with the wheel straight ahead. A road bicycle with $73°$, $\qty{45}{mm}$ and $r = \qty{0.34}{m}$ has $c = \qty{56.9}{mm}$. One degree of head angle changes the trail by about $\qty{6}{mm}$. The contact point is behind the axis, so a sideways push lines the wheel up with the motion, as on a shopping trolley. A lean turns the wheel into the lean with the torque $F_\mathrm{N,F}c_\mathrm{n}\sin\phi$ (@eq:bik-steer-torque), $\qty{1.49}{N m}$ at $5°$. In a steady turn, with the friction shared in proportion to the loads, this torque and that of the friction cancel. Negative trail makes no-hands riding hard, but trail by itself does not make a bicycle ride on its own (@sec:bik-steering-geometry).
- Self-stability. A bicycle is self-stable at a speed when, with no rider, a small lean or steer dies out by itself. For a small lean and steer at a constant speed, the benchmark bicycle obeys $\mathbf{M}\ddot{\mathbf{q}} + v\,\mathbf{C}_1\dot{\mathbf{q}} + (\const{g}\,\mathbf{K}_0 + v^2\,\mathbf{K}_2)\mathbf{q} = \mathbf{0}$ (@eq:bik-benchmark). A motion $\mathbf{q}_0e^{\lambda t}$ gives four eigenvalues (@eq:bik-eigen). A pair $\sigma \pm i\omega$ is a swing whose size changes as $e^{\sigma t}$, and the bicycle is self-stable when every real part is negative. The weave dies out above $v_\mathrm{w} = \qty{4.29}{m/s}$, and the capsize grows slowly above $v_\mathrm{c} = \qty{6.02}{m/s}$, so the benchmark bicycle is self-stable from $\qty{15.5}{km/h}$ to $\qty{21.7}{km/h}$. At $\qty{5}{m/s}$ one swing takes $\qty{1.41}{s}$ and its size halves in $\qty{0.894}{s}$. The spin of the front wheel turns it into a lean with the torque $L\dot\phi$, $\qty{0.8}{N m}$ at $\qty{0.2}{rad/s}$, but it cannot hold the bicycle up directly. A bicycle with no spin and a negative trail can still ride on its own, because of where its masses are (@sec:bik-self-stability).
- Power and braking. The rolling resistance is $F_\mathrm{r} = C_\mathrm{rr}\,m\const{g}$ (@eq:bik-rolling). On flat ground in still air the power is $P = (C_\mathrm{rr}\,m\const{g} + \frac12 C_\mathrm{D}A\,\rho\,v^2)v$ (@eq:bik-power). For the model rider of $\qty{80}{kg}$ it is $\qty{107.6}{W}$ at $\qty{25}{km/h}$. Above about $\qty{15}{km/h}$ the drag takes most of it, and twice the power gives only 31 percent more speed. While the bicycle slows at the rate $a$, the load on the back wheel is $F_\mathrm{N,R} = m(\const{g}b - ah)/w$ (@eq:bik-rear-load). The back wheel lifts at $a_\mathrm{max} = \const{g}b/h$ (@eq:bik-brake-limit), $\qty{5.35}{m/s^2}$ for $h = \qty{1.1}{m}$ and $b = \qty{0.6}{m}$, if $\mu_s > b/h$. Otherwise the front tyre slides first (@sec:bik-power-and-braking).
- The lab. A bicycle with no rider is pushed at five speeds, and a phone on the frame records the roll rate. Two peaks of the same sign give $\sigma = \ln(A_2/A_1)/T_\mathrm{w}$ and $\omega = 2\pi/T_\mathrm{w}$ (@eq:bik-weave-rate). In the simulated sample record the weave grows at $\qty{3.79}{m/s}$ and dies out at $\qty{4.86}{m/s}$, so $\sigma$ changes sign near $v_\mathrm{w}$ (@lab:bik-riderless).
- Misconceptions. The wheels do not hold a bicycle up as gyroscopes, and the trail by itself does not keep it up. A rider turns by first steering the other way, not only by leaning the body. A slow bicycle is harder to balance, and a still one cannot be balanced with the handlebars held straight (@sec:bik-misconceptions).

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| time constant of the fall of a still bicycle | $T_\mathrm{f}$ | $\sqrt{h/\const{g}}$ | $\mathrm{s}$ |
| time to fall from $\phi_0$ to $\phi_1$, small lean | $t_1$ | $T_\mathrm{f}\operatorname{arcosh}(\phi_1/\phi_0)$ | $\mathrm{s}$ |
| radius of the turn for a small steer | $R$ | $w/\delta$ | $\mathrm{m}$ |
| lean of a moving bicycle, small angles | $\ddot\phi$ | $(\const{g}\phi - v^2\delta/w)/h$ | $\mathrm{rad/s^2}$ |
| lean in a steady turn | $\phi$ | $\arctan(v^2/(\const{g}R))$ | $\mathrm{rad}$ |
| smallest radius of a turn | $R_\mathrm{min}$ | $v^2/(\mu_s\const{g})$ | $\mathrm{m}$ |
| trail | $c$ | $(r\cos\theta - d)/\sin\theta$ | $\mathrm{m}$ |
| normal trail | $c_\mathrm{n}$ | $r\cos\theta - d$ | $\mathrm{m}$ |
| steer torque of the ground on a leaning front wheel | $\tau$ | $F_\mathrm{N,F}\,c_\mathrm{n}\sin\phi$ | $\mathrm{N\,m}$ |
| rate of a motion of the benchmark bicycle | $\lambda$ | a root of $\det(\lambda^2\mathbf{M} + \lambda v\,\mathbf{C}_1 + \const{g}\,\mathbf{K}_0 + v^2\,\mathbf{K}_2) = 0$ | $\mathrm{s^{-1}}$ |
| spin angular momentum of the front wheel | $L$ | $Iv/r$ | $\mathrm{kg\,m^2/s}$ |
| rolling resistance | $F_\mathrm{r}$ | $C_\mathrm{rr}\,m\const{g}$ | $\mathrm{N}$ |
| power to ride on flat ground in still air | $P$ | $(C_\mathrm{rr}\,m\const{g} + \frac12 C_\mathrm{D}A\,\rho\,v^2)v$ | $\mathrm{W}$ |
| load on the back wheel while braking | $F_\mathrm{N,R}$ | $m(\const{g}b - ah)/w$ | $\mathrm{N}$ |
| largest deceleration before the back wheel lifts | $a_\mathrm{max}$ | $\const{g}b/h$ | $\mathrm{m/s^2}$ |
| growth rate of the weave from two peaks | $\sigma$ | $\ln(A_2/A_1)/T_\mathrm{w}$ | $\mathrm{s^{-1}}$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\phi$ | the lean angle of the bicycle and the rider from the vertical | @sec:bik-balance-by-steering |
| $h$ | the distance of the centre of mass from the contact line | @sec:bik-balance-by-steering |
| $T_\mathrm{f}$ | the time constant of the fall of a still bicycle | @sec:bik-balance-by-steering |
| $\phi_0$, $\phi_1$ | the lean at the start and at the end of a fall | @sec:bik-balance-by-steering |
| $t_1$ | the time to fall from $\phi_0$ to $\phi_1$ | @sec:bik-balance-by-steering |
| $\delta$ | the steer angle of the front wheel | @sec:bik-balance-by-steering |
| $w$ | the wheelbase, the distance between the two contacts | @sec:bik-balance-by-steering |
| $R$ | the radius of a turn | @sec:bik-balance-by-steering |
| $F_\mathrm{N}$ | the vertical force of the ground on the two wheels | @sec:bik-turning |
| $F_\mathrm{f}$ | the friction force of the ground across the wheels | @sec:bik-turning |
| $\mu_s$ | the coefficient of static friction between the tyres and the road | @sec:bik-turning |
| $R_\mathrm{min}$ | the smallest radius of a turn at a speed | @sec:bik-turning |
| $\theta$ | the head angle, between the steering axis and the ground | @sec:bik-steering-geometry |
| $d$ | the fork offset | @sec:bik-steering-geometry |
| $r$ | the radius of the front wheel with its tyre | @sec:bik-steering-geometry |
| $c$ | the trail | @sec:bik-steering-geometry |
| $c_\mathrm{n}$ | the normal trail | @sec:bik-steering-geometry |
| $F_\mathrm{N,F}$ | the vertical force of the ground on the front wheel | @sec:bik-steering-geometry |
| $F_\mathrm{f,F}$ | the friction force of the ground on the front wheel | @sec:bik-steering-geometry |
| $\tau$ | the torque about the steering axis | @sec:bik-steering-geometry |
| $\mathbf{q}$ | the column of the lean and the steer | @sec:bik-self-stability |
| $\mathbf{M}$ | the matrix of the masses and the moments of inertia of the benchmark bicycle | @sec:bik-self-stability |
| $\mathbf{C}_1$ | the matrix of the terms in $v$ of the benchmark bicycle | @sec:bik-self-stability |
| $\mathbf{K}_0$ | the matrix of the torques of the weight of the benchmark bicycle | @sec:bik-self-stability |
| $\mathbf{K}_2$ | the matrix of the terms in $v^2$ of the benchmark bicycle | @sec:bik-self-stability |
| $\lambda$ | an eigenvalue, the rate of a motion | @sec:bik-self-stability |
| $\sigma$ | the real part of an eigenvalue, the rate of growth of a swing | @sec:bik-self-stability |
| $\omega$ | the angular frequency of a swing | @sec:bik-self-stability |
| $v_\mathrm{w}$ | the weave speed | @sec:bik-self-stability |
| $v_\mathrm{c}$ | the capsize speed | @sec:bik-self-stability |
| $I$ | the moment of inertia of the front wheel about its axle | @sec:bik-self-stability |
| $L$ | the spin angular momentum of the front wheel | @sec:bik-self-stability |
| $\Omega$ | the rate of precession | @sec:bik-self-stability |
| $F_\mathrm{r}$ | the rolling resistance | @sec:bik-power-and-braking |
| $C_\mathrm{rr}$ | the coefficient of rolling resistance | @sec:bik-power-and-braking |
| $C_\mathrm{D}A$ | the drag coefficient times the front area | @sec:bik-power-and-braking |
| $\rho$ | the density of the air | @sec:bik-power-and-braking |
| $P$ | the power of the rider | @sec:bik-power-and-braking |
| $a$ | the deceleration | @sec:bik-power-and-braking |
| $b$ | the distance of the centre of mass behind the front contact | @sec:bik-power-and-braking |
| $F_\mathrm{N,R}$ | the vertical force of the ground on the back wheel | @sec:bik-power-and-braking |
| $a_\mathrm{max}$ | the largest deceleration before the back wheel lifts | @sec:bik-power-and-braking |
| $T_\mathrm{w}$ | the period of the weave | @lab:bik-riderless |
| $A_1$ | the size of the first peak of the roll rate | @lab:bik-riderless |
| $A_2$ | the size of the second peak of the roll rate | @lab:bik-riderless |
