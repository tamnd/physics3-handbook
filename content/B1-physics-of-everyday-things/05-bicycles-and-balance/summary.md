---
title: Summary
---

- Balance by steering. Seen from behind, a bicycle and its rider are an upside down pendulum that leans by $\phi$ about the contact line. Put the mass at one point at the distance $h$, and hold the handlebars straight. Then a still bicycle follows $\ddot\phi = \phi/T_\mathrm{f}^2$ for a small lean, with the time constant $T_\mathrm{f} = \sqrt{h/\const{g}}$ (@eq:bik-fall). From rest at $\phi_0$ it reaches $\phi_1$ at $t_1 = T_\mathrm{f}\operatorname{arcosh}(\phi_1/\phi_0)$ (@eq:bik-fall-time). For $h = \qty{1.1}{m}$, $T_\mathrm{f} = \qty{0.335}{s}$, and the fall from $5°$ to $30°$ takes $\qty{0.830}{s}$. The start enters only through a logarithm, so a still bicycle cannot stay up by luck. A rider balances by steering the contacts back under the centre of mass. A steer $\delta$ gives a circle of radius $R = w/\delta$ (@eq:bik-turn-radius). For small angles and a slow steer, $h\ddot\phi = \const{g}\phi - (v^2/w)\delta$ (@eq:bik-steer-lean). The steer that holds a lean is $\const{g}w\phi/v^2$. For $5°$ of lean it is $12.3°$ at $\qty{2.0}{m/s}$ but $1.59°$ at $\qty{20}{km/h}$, and at rest no steer helps. The front track swings about the back track. The tangent to the back track, drawn forward by $w$, lands on the front track (@sec:bik-balance-by-steering).
- Turning and leaning. In a steady turn on flat ground, the force of the ground points along the bicycle to the centre of mass. The lean is $\tan\phi = v^2/(\const{g}R)$ (@eq:bik-lean), with $R$ the radius of the path of the centre of mass. It does not depend on the mass or the height, and it is $17.5°$ at $\qty{20}{km/h}$ on a turn of $\qty{10}{m}$. Static friction limits the lean to $\tan\phi \le \mu_s$ (@eq:bik-lean-limit). The smallest radius is $R_\mathrm{min} = v^2/(\mu_s\const{g})$ (@eq:bik-min-radius), $\qty{3.93}{m}$ at $\qty{20}{km/h}$ with $\mu_s = 0.8$. Braking or pedalling hard in a turn leaves less friction for the turn. To lean into a turn, the rider first steers the other way, which is countersteering: to turn left, you first steer right. A countersteer of $2°$ at $\qty{20}{km/h}$ gives about $1°$ of lean in $\qty{0.20}{s}$ (@sec:bik-turning).
- Steering geometry. The steering axis makes the head angle $\theta$ with the ground, and the fork puts the axle ahead of it by the offset $d$. The trail is $c = (r\cos\theta - d)/\sin\theta$ (@eq:bik-trail). The normal trail, the distance of the contact point from the axis, is $c_\mathrm{n} = r\cos\theta - d$ (@eq:bik-normal-trail). Both hold for a thin tyre with the wheel straight ahead. A road bicycle with $73°$, $\qty{45}{mm}$ and $r = \qty{0.34}{m}$ has $c = \qty{56.9}{mm}$. One degree of head angle changes the trail by about $\qty{6}{mm}$. The contact point is behind the axis, so a sideways push lines the wheel up with the motion, as on a shopping trolley. A lean turns the wheel into the lean with the torque $F_\mathrm{N,F}c_\mathrm{n}\sin\phi$ (@eq:bik-steer-torque), $\qty{1.49}{N m}$ at $5°$. In a steady turn, with the friction shared in proportion to the loads, this torque and that of the friction cancel. Negative trail makes no-hands riding hard, but trail by itself does not make a bicycle ride on its own (@sec:bik-steering-geometry).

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
