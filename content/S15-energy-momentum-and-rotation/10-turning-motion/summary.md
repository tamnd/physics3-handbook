---
title: Summary
---

- The radian. An angle in radians is the arc that it cuts from a circle divided by the radius of the circle, $\theta = s/r$ (@sec:rot-angle, @eq:rot-radian). One full turn is $2\pi$ rad, so $2\pi\ \mathrm{rad} = \qty{360}{°}$ and one radian is about \qty{57.3}{°} (@eq:rot-turn). One radian is the angle whose arc is as long as the radius.
- The arc. A point at the distance $r$ from the axis of a turning body moves along the arc $s = r\theta$ (@eq:rot-arc). This rule holds only when $\theta$ is in radians, and then the unit rad drops out of the product. A door that turns through the same angle moves its handle further than a point near the hinges.
- The sign. Name the side from which you look along the axis. Seen from that side, a counterclockwise angular displacement $\Delta\theta$ is positive and a clockwise one is negative.
- Angular velocity. The angular velocity of a body is the angle it turns through divided by the time, $\omega = \Delta\theta/\Delta t$, in rad/s (@sec:rot-angular-velocity, @eq:rot-omega). It has the sign of the turn. Every point of a rigid body turns through the same angle in the same time, so the whole body has one angular velocity.
- Turns per minute. A rate in rpm divided by 60 gives the frequency $f$ in hertz, and the period is $T = 1/f$. Then $\omega = 2\pi/T = 2\pi f$ (@eq:rot-period).
- The speed of a point. A point at the distance $r$ from the axis moves at the speed $v = \omega r$, with $\omega$ in rad/s (@eq:rot-speed). Points far from the axis move fast, and the axis does not move. The ground at the equator moves at about \qty{465}{m/s} as the Earth turns.
- Angular acceleration. The angular acceleration is the change of the angular velocity divided by the time, $\alpha = \Delta\omega/\Delta t$, in rad/s² (@sec:rot-angular-acceleration, @eq:rot-alpha). When $\alpha$ and $\omega$ have the same sign, the body turns faster. When their signs differ, it slows down.
- Constant angular acceleration. The four equations of @tbl:rot-twins hold only when $\alpha$ is constant: $\omega = \omega_0 + \alpha t$, $\Delta\theta = \frac{1}{2}(\omega_0 + \omega)t$, $\Delta\theta = \omega_0 t + \frac{1}{2}\alpha t^2$ and $\omega^2 = \omega_0^2 + 2\alpha\Delta\theta$ (@eq:rot-omega-t, @eq:rot-theta-mean, @eq:rot-theta-t, @eq:rot-omega2). They are the equations of motion along a line, with $\theta$, $\omega$ and $\alpha$ in place of $x$, $v$ and $a$. Choose the equation that leaves out the quantity you neither know nor need.
- The tangential acceleration. A point at the distance $r$ from the axis speeds up along its circle with the tangential acceleration $a_t = \alpha r$ (@eq:rot-tangential). A fan at 1200 rpm that stops steadily in \qty{8.0}{s} has $\alpha = -\qty{15.7}{rad/s^2}$, and it turns 80 times as it stops.
- The lab. A phone face up on a turntable reads $\omega_z$, its angular velocity about the axis out of the screen (@sec:rot-gyroscope-lab). On Android phones, a counterclockwise turn seen from above reads positive. A turntable that slows by itself gives a straight line of $\omega_z$ against time, and the slope of the line is $\alpha$. In simulated readings, a lazy Susan let go at \qty{4.20}{rad/s} slowed at \qty{-0.200}{rad/s^2} and stopped after \qty{21.0}{s}. The area under the line gave 7.02 turns, and the count gave 7.
- Misconceptions. The points of a turning body share one angular velocity, but each point has its own speed. A radian is a ratio, the same on every circle. The angular velocity, in rad/s, belongs to the whole body, and the speed, in m/s, to one point. A point of a body that turns at a steady rate still accelerates, toward the centre (@sec:rot-misconceptions).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\theta$, $\Delta\theta$ | an angle, and the angular displacement of a body, in radians (rad) | @sec:rot-angle |
| $s$ | the length of an arc, in metres (m) | @sec:rot-angle |
| $r$ | the radius of a circle, or the distance of a point from the axis, in m | @sec:rot-angle |
| $\omega$, $\omega_0$ | the angular velocity, and its value at the start, in rad/s | @sec:rot-angular-velocity |
| $T$ | the period, the time for one turn, in seconds (s) | @sec:rot-angular-velocity |
| $f$ | the frequency, the number of turns in each second, in hertz (Hz) | @sec:rot-angular-velocity |
| $v$ | the speed of a point of a turning body, in m/s | @sec:rot-angular-velocity |
| $\alpha$ | the angular acceleration, in rad/s² | @sec:rot-angular-acceleration |
| $t$ | the time from the start, in s | @sec:rot-angular-acceleration |
| $a_t$ | the tangential acceleration of a point, in m/s² | @sec:rot-angular-acceleration |
| $\omega_z$ | the reading of the gyroscope of a phone: its angular velocity about its own $z$ axis, out of the screen, in rad/s | @sec:rot-gyroscope-lab |
