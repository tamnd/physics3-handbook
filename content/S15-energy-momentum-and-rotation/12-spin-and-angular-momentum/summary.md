---
title: Summary
---

- Angular momentum. A body that turns about a fixed axis has the angular momentum $L = I\omega$ (@sec:amo-angular-momentum, @eq:amo-l). Its unit is kg m²/s. $I$ takes the place of the mass and $\omega$ the place of the speed in $p = m v$. Seen from a named side, a counterclockwise turn has a positive $L$.
- One small body. A small body has $L = m v r_\perp$ about an axis, where $r_\perp$ is the distance from the axis to its line of motion (@eq:amo-point). A body that moves in a straight line past a point has angular momentum about that point. With no net force, this $L$ stays the same along the whole line. A body that moves straight at the point has none.
- A torque changes $L$. The net torque equals the rate of change of the angular momentum, $\tau_\text{net} = \Delta L/\Delta t$ (@eq:amo-torque). For a fixed $I$, this is $\tau_\text{net} = I\alpha$ of Chapter 11. The disc of @ex:amo-disc has \qty{0.675}{kg m^2/s}, and a torque of $-\qty{0.225}{N m}$ stops it in \qty{3.0}{s}.
- Conservation. When no outside net torque acts on a system about an axis, its angular momentum about that axis stays the same: $I_1\omega_1 = I_2\omega_2$ (@sec:amo-conservation, @eq:amo-conservation). Internal forces come in equal and opposite pairs, so their torques add to zero. They can change $I$, but they cannot change $L$.
- Skater, diver and cat. A skater who pulls the arms in from \qty{3.5}{kg m^2} to \qty{1.0}{kg m^2} goes from 1.00 to 3.50 turns each second (@ex:amo-skater). A diver in the tuck brings $I$ down to about a quarter and turns about four times as fast. A falling cat keeps $L = 0$ and still lands on its feet, because it turns its two halves in opposite directions.
- Energy in a spin. With $L$ fixed, the rotational kinetic energy is $K_\text{rot} = L^2/(2I)$ (@sec:amo-spin-energy, @eq:amo-krot). When $I$ falls, $K_\text{rot}$ grows by the same factor. The skater gains \qty{173}{J}, from \qty{69.1}{J} to \qty{242}{J}. The pull of the arms is internal and gives no torque, but it does positive work, and the muscles supply that energy.
- The spinning Earth. The Earth has $I = 0.3308\,M R^2 = \qty{8.02e37}{kg m^2}$ and $L = \qty{5.85e33}{kg m^2/s}$ (@sec:amo-earth). The tides give a torque against its spin and pass angular momentum to the orbit of the Moon. The Moon moves away by \qty{38.3}{mm} each year.
- The length of the day. The IERS record from 1962 to 2026 shows swings of a few milliseconds over decades, not the slow growth over centuries. The core, the oceans and the air trade angular momentum with the solid Earth. Records of eclipses show that the day grows longer by \qty{1.8}{ms} per century on average.
- Kepler's second law. The pull of the Sun has no lever arm about the Sun, so the angular momentum of a planet about the Sun stays the same. So the line from the Sun sweeps equal areas in equal times. At the nearest and the furthest point, $v_1 r_1 = v_2 r_2$ (@eq:amo-kepler). The Earth moves at \qty{30.29}{km/s} in January and at \qty{29.29}{km/s} in July.
- The lab. A phone on the lap of a person on a swivel chair reads the angular velocity $\omega_z$ (@sec:amo-chair-lab). A pull of the arms raises the rate by the ratio $\omega_\text{in}/\omega_\text{out}$, so $I$ falls by the same factor. The arms move too, so runs with bottles and without give $I = (B_\text{out} - k_\text{b} B_\text{in})/(k_\text{b} - k_0)$ (@eq:amo-chair-i). The simulated runs give mean ratios of 1.50 and 1.40 and $I = \qty{4.5}{kg m^2}$, anywhere from about 3 to \qty{9}{kg m^2}.
- Misconceptions. A spin needs no torque to keep going; a torque changes $L$ (@sec:amo-misconceptions). A body need not be rigid to keep its angular momentum. With $L$ fixed, $K_\text{rot}$ changes when $I$ changes. A body that moves in a straight line past an axis has angular momentum about it.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L$ | the angular momentum of a body about an axis, in kg m²/s | @sec:amo-angular-momentum |
| $I$ | the moment of inertia of a body about the same axis, in kg m² | @sec:amo-angular-momentum |
| $\omega$ | the angular velocity, in rad/s | @sec:amo-angular-momentum |
| $m$, $v$ | the mass of a small body, in kg, and its speed, in m/s | @sec:amo-angular-momentum |
| $r$, $r_\perp$ | the distance of a small body from the axis, and the distance from the axis to its line of motion, in m | @sec:amo-angular-momentum |
| $\tau_\text{net}$ | the net torque of the outside forces about the axis, in N m | @sec:amo-angular-momentum |
| $\Delta L$, $\Delta t$ | the change of the angular momentum, in kg m²/s, and the time of the change, in s | @sec:amo-angular-momentum |
| $\alpha$ | the angular acceleration, in rad/s² | @sec:amo-angular-momentum |
| $I_1$, $\omega_1$ | the moment of inertia and the angular velocity before a change of shape | @sec:amo-conservation |
| $I_2$, $\omega_2$ | the moment of inertia and the angular velocity after a change of shape | @sec:amo-conservation |
| $\ell$ | the length of a thin rod, in m | @sec:amo-conservation |
| $K_\text{rot}$ | the rotational kinetic energy, in J | @sec:amo-spin-energy |
| $M$, $R$ | the mass of the Earth, in kg, and its mean radius, in m | @sec:amo-earth |
| $r_1$, $v_1$ | the distance from the Sun and the speed at the nearest point of an orbit | @sec:amo-earth |
| $r_2$, $v_2$ | the distance from the Sun and the speed at the furthest point of an orbit | @sec:amo-earth |
| $\omega_z$ | the reading of the phone gyroscope about its z axis, in rad/s | @sec:amo-chair-lab |
| $\omega_\text{out}$, $\omega_\text{in}$ | the readings immediately before and after a pull of the arms, in rad/s | @sec:amo-chair-lab |
| $k_\text{b}$, $k_0$ | the mean ratio $\omega_\text{in}/\omega_\text{out}$ of the runs with bottles and without | @sec:amo-chair-lab |
| $B_\text{out}$, $B_\text{in}$ | the moment of inertia $2mr^2$ of the two bottles with the arms out and in, in kg m² | @sec:amo-chair-lab |
| $\Delta I$ | the extra moment of inertia of the arms when they are out, in kg m² | @sec:amo-chair-lab |
