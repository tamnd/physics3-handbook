---
title: Solutions
---

## Check yourself

::: answer chk:linear-acceleration
1. The car speeds up at $A = (27.8\ \mathrm{m/s})/(8.0\ \mathrm{s}) = 3.47\ \mathrm{m/s^2}$. In the frame of the car the inertial force $-m\mathbf{A}$ points to the rear, so the dice hang to the rear, at $\arctan(A/g) = 19.5^\circ$ from the vertical.
2. (a) Yes: the train moves at a constant velocity, so its frame is inertial. (b) No: the lift accelerates. (c) No: the velocity of the car changes direction, so the car accelerates toward the centre of the curve.
3. The phone moves with the car, so $\mathbf{a}$ is $4.0\ \mathrm{m/s^2}$ to the rear. By @eq:accelerometer the reading is $\mathbf{a} - \mathbf{g}$: $\qty{4.0}{m/s^2}$ to the rear and $g = \const{g}$ up. Its size is $10.6\ \mathrm{m/s^2}$, at $22.2^\circ$ from the vertical, up and to the rear.
4. Zero, in all three directions. In the air the phone falls freely, so $\mathbf{a} = \mathbf{g}$ and $\mathbf{a} - \mathbf{g} = 0$. Air drag is small at these speeds.
:::

::: answer chk:equivalence-principle
1. With falling bodies in a small cabin, no: all bodies fall with the same acceleration $g$ in both cases. Over a long time in a large cabin, yes. On the Earth the gravity points to the centre of the Earth, so two balls dropped far apart move slowly toward each other. In the rocket they do not. This is a tidal effect, and the equivalence principle holds only in a small region.
2. No. The result is within one standard deviation of zero. At about 95 percent, $\eta$ is between $2 - 2 \times 3 = -4$ and $2 + 2 \times 3 = 8$ in units of $10^{-13}$, so $|\eta| < 8 \times 10^{-13}$.
3. The two balls fall for the same time, and the difference of their accelerations is $\eta g$. So the difference of the distances is $\eta$ times the drop: $10^{-3} \times 50\ \mathrm{m} = 5\ \mathrm{cm}$.
4. A flame on the Earth is long because hot gas is lighter than the air around it and rises. In free fall the effective gravity in the box is zero. There is no up, the hot gas does not rise, and the flame spreads the same way in all directions.
:::

::: answer chk:tides
1. The tidal acceleration points away from the centre of the Earth both on the side toward the Moon and on the far side (@fig:tidal-field). So the sea has two bulges, and a point of the Earth passes under both in each lunar day.
2. By @eq:tidal-acceleration, $a = 2GMR/d^3 = 5.87 \times 10^{-9}\ \mathrm{m/s^2}$. This is about 190 times less than the tidal acceleration of the Moon at the Earth, $1.10 \times 10^{-6}\ \mathrm{m/s^2}$.
3. The tidal acceleration is proportional to $1/d^3$, so it is larger by the factor $(1/0.94)^3 = 1.20$: about 20 percent.
4. High water comes every 12.42 h, so the second high water after it comes 24.84 h later, at about 10:50 the next day.
:::

::: answer chk:rotating-frames
1. To its right, seen from above: in the direction opposite to the turn. The force $-2m\boldsymbol{\Omega} \times \mathbf{v}'$ is at right angles to $\mathbf{v}'$, and for $\boldsymbol{\Omega}$ up and $\mathbf{v}'$ outward it points clockwise.
2. At a steady rate, only the centrifugal force, because $\mathbf{v}' = 0$ and $\dot{\boldsymbol{\Omega}} = 0$. When the turntable speeds up, the Euler force $-m\dot{\boldsymbol{\Omega}} \times \mathbf{r}$ acts too, against the direction of the turn.
3. $\Omega = 1200 \times 2\pi/(60\ \mathrm{s}) = 125.7\ \mathrm{rad/s}$, so $\Omega^2\rho = 3948\ \mathrm{m/s^2}$, which is 402 times $g$.
4. The power of the Coriolis force in the rotating frame is $(-2m\boldsymbol{\Omega} \times \mathbf{v}') \cdot \mathbf{v}'$. A cross product is at right angles to each of its two vectors, so this product is zero, and the force does no work.
:::

::: answer chk:centrifugal-force
1. At the equator and at the poles. By @eq:plumb-deviation the tilt is proportional to $\sin 2\lambda$, which is zero for $\lambda = 0$ and $\lambda = 90^\circ$. At the equator the centrifugal force points straight up, and at the poles it is zero.
2. Two turns a second is $\Omega = 4\pi\ \mathrm{rad/s} = 12.57\ \mathrm{rad/s}$. By @eq:paraboloid, $z = \Omega^2\rho^2/2g = (\qty{12.57}{rad/s})^2(\qty{0.10}{m})^2/(2 \times \const{g}) = \qty{8.0}{cm}$.
3. The centrifugal acceleration grows as $\Omega^2$, so it would be 4 times as large: $4 \times \qty{0.0339}{m/s^2} = \qty{0.136}{m/s^2}$.
4. The axis of the paraboloid of @eq:paraboloid is along $\mathbf{g}$, because the surface is at right angles to the sum of the weight and the centrifugal force. A liquid has no shape of its own, so a tilted dish would only spill. The mirror can look only straight up.
:::

::: answer chk:coriolis-force
1. To the right of the motion, so to the west. By @eq:coriolis-local the size is $2\Omega v'\sin\lambda = 2 \times 7.292 \times 10^{-5} \times 40 \times 0.5\ \mathrm{m/s^2} = 2.92 \times 10^{-3}\ \mathrm{m/s^2}$. The west rail pushes the train back to the east.
2. Straight below the point of release. At the pole $\cos\lambda = 0$, so @eq:eastward-deflection gives no deflection: the velocity of the fall is parallel to $\boldsymbol{\Omega}$, and $\boldsymbol{\Omega} \times \mathbf{v}' = 0$.
3. Clockwise, seen from above. In the southern half of the Earth the Coriolis force turns the air to the left of its motion, so the air that flows toward a low goes around it clockwise.
4. At the equator $\sin\lambda = 0$. The axis of the Earth is horizontal there, and the horizontal part of the Coriolis force on a horizontal swing is zero by @eq:coriolis-local. So nothing turns the plane in the frame of the ground.
:::

::: answer chk:limits
1. $\gamma = 1.01$ gives $v/c = \sqrt{1 - 1/1.01^2} = 0.140$, so $v = 0.140c = 4.2 \times 10^7\ \mathrm{m/s}$.
2. $7 \times 38.5\ \mu\mathrm{s} = 270\ \mu\mathrm{s}$. Light moves $\const{c} \times \qty{270}{µs} = \qty{81}{km}$ in that time.
3. $36\,525/87.969 = 415.2$ orbits. The turn is $415.2 \times 5.02 \times 10^{-7}\ \mathrm{rad} = 2.08 \times 10^{-4}\ \mathrm{rad}$, and one radian is $206\,265$ arcseconds, so it is 43.0 arcseconds a century.
4. $h/(mv) = \const{h}/(\qty{1e-15}{kg} \times \qty{1e-3}{m/s}) = 6.6 \times 10^{-16}\ \mathrm{m}$, smaller than a proton. The grain is far larger than its wavelength, so Newtonian mechanics holds for it.
:::

## Problems

::: answer exr:car-curve
(a) $4.5\ \mathrm{m/s^2}$, toward the centre of the curve, to the left. (b) $\theta = 24.6^\circ$, outward, to the right. (c) 1.10.
:::

::: solution exr:car-curve
(a) The car moves on a circle at a steady speed, so $a = v^2/r = (15\ \mathrm{m/s})^2/(50\ \mathrm{m}) = 4.5\ \mathrm{m/s^2}$, toward the centre. (b) In the frame of the car the inertial force $-m\mathbf{A}$ points away from the centre. The toy hangs at rest along $\mathbf{g} - \mathbf{A}$, so by @eq:bus-tilt $\tan\theta = A/g = \qty{4.5}{m/s^2}/\const{g}$ and $\theta = 24.6^\circ$, to the right. (c) The tension balances $m(\mathbf{g} - \mathbf{A})$, of size $m\sqrt{g^2 + A^2}$. The factor is $\sqrt{g^2 + A^2}/g = \sqrt{1 + (A/g)^2} = 1.10$.
:::

::: answer exr:lift-scale-reading
(a) $0.981\ \mathrm{m/s^2}$, down. (b) The lift moves down and speeds up, or it moves up and slows down. (c) Zero.
:::

::: solution exr:lift-scale-reading
(a) The scale reads $F_N/g$, so $F_N = 63.0\ \mathrm{kg} \times g$. By @eq:lift-scale, $F_N = m(g + A_y)$ with $A_y$ up. So $A_y = g(63.0/70.0 - 1) = -0.981\ \mathrm{m/s^2}$: the acceleration is $0.981\ \mathrm{m/s^2}$ down, one tenth of $g$. (b) The acceleration points down. The lift can move down faster and faster, or move up slower and slower. The scale cannot tell these two apart, and it cannot tell either from a lift at rest on a planet with the gravity $0.9g$. (c) In free fall $A_y = -g$ and $F_N = 0$: the scale reads zero.
:::

::: answer exr:car-accelerometer
$10.0\ \mathrm{m/s^2}$, at $11.5^\circ$ from the vertical. The reading leans forward: up and toward the front of the car.
:::

::: solution exr:car-accelerometer
The phone moves with the car, so $\mathbf{a}$ is $2.0\ \mathrm{m/s^2}$ forward. By @eq:accelerometer the reading is $\mathbf{a} - \mathbf{g}$. It has $\qty{2.0}{m/s^2}$ forward and $g = \const{g}$ up. Its size is $\sqrt{(\qty{2.0}{m/s^2})^2 + g^2} = \qty{10.01}{m/s^2}$, and its angle from the vertical is $\arctan(\qty{2.0}{m/s^2}/\const{g}) = 11.5^\circ$, toward the front. The reading points opposite to the effective gravity $\mathbf{g} - \mathbf{a}$ in the car, which leans to the rear and pushes you into your seat.
:::

::: answer exr:strap-period
(a) to (c) See the solution. (d) $1.34\ \mathrm{s}$ in the braking bus, against $1.42\ \mathrm{s}$ at rest.
:::

::: solution exr:strap-period
(a) Put the $x$ axis forward and the $y$ axis up, with the pivot at the origin. The bob is at $L(\sin\varphi, -\cos\varphi)$. In the frame of the bus, three forces act on it: the weight $(0, -mg)$, the inertial force $(mA, 0)$, forward, and the tension along the string. The bob moves on a circle, and the direction of increasing $\varphi$ is $(\cos\varphi, \sin\varphi)$. The tension has no part along this direction. So $mL\ddot\varphi = mA\cos\varphi - mg\sin\varphi$, which gives the equation. (b) At rest $\ddot\varphi = 0$, so $g\sin\varphi_0 = A\cos\varphi_0$ and $\tan\varphi_0 = A/g$. This is @eq:bus-tilt. (c) For a small $\epsilon$, $\sin(\varphi_0 + \epsilon) = \sin\varphi_0 + \epsilon\cos\varphi_0$ and $\cos(\varphi_0 + \epsilon) = \cos\varphi_0 - \epsilon\sin\varphi_0$. With (b), the right side becomes $-\epsilon(g\cos\varphi_0 + A\sin\varphi_0)$. Here $\cos\varphi_0 = g/\sqrt{g^2 + A^2}$ and $\sin\varphi_0 = A/\sqrt{g^2 + A^2}$, so $g\cos\varphi_0 + A\sin\varphi_0 = \sqrt{g^2 + A^2}$. The equation $L\ddot\epsilon = -\sqrt{g^2 + A^2}\,\epsilon$ is the equation of a pendulum in the gravity $\sqrt{g^2 + A^2}$ (Chapter 6). (d) $\sqrt{g^2 + A^2} = \qty{11.01}{m/s^2}$, so $T = 2\pi\sqrt{0.50/11.01} = 1.34\ \mathrm{s}$. At rest $T = 2\pi\sqrt{\qty{0.50}{m}/\const{g}} = \qty{1.42}{s}$. The strap swings faster in the braking bus.
:::

::: answer exr:helium-balloon
The balloon moves forward. The string leans forward by $17.0^\circ$ from the vertical.
:::

::: solution exr:helium-balloon
In the frame of the car the effective gravity is $\mathbf{g} - \mathbf{A}$. It points down and to the rear, so the ball rolls to the rear. By the equivalence principle, everything in the car, the air too, behaves as in a uniform gravity in this direction. The air is denser to the rear, as it is denser near the ground under normal gravity. A balloon lighter than air rises against the effective gravity: up and forward. The string lies along $\mathbf{g} - \mathbf{A}$, so it leans forward by $\arctan(\qty{3.0}{m/s^2}/\const{g}) = 17.0^\circ$. The ball and the balloon move in opposite directions because the balloon is lighter than the air that it pushes aside.
:::

::: answer exr:light-in-a-box
(a) About $5 \times 10^{-16}\ \mathrm{m}$. (b) The fall is less than the size of a proton, and no beam of light can be aimed or measured that well.
:::

::: solution exr:light-in-a-box
(a) The light crosses the box in $t = 3\ \mathrm{m}/c = 1.0 \times 10^{-8}\ \mathrm{s}$. In this time the box speeds up, so in its frame the ray falls by $\tfrac12 g t^2 = \tfrac12 \times \const{g} \times (\qty{1.0e-8}{s})^2 \sim 5 \times 10^{-16}\ \mathrm{m}$. (b) This is about half the size of a proton. The wavelength of visible light is $10^9$ times larger, and a beam spreads more than this over 3 m. Light must travel far to fall a measurable distance. Near the Sun it bends by $1.75''$, twice the Newtonian estimate, and this was measured in 1919 (Volume R2).
:::

::: answer exr:moon-overhead
(a) About $1 \times 10^{-7}$ of the weight, smaller. (b) About 8 mg. (c) The reading is again smaller, by the same amount.
:::

::: solution exr:moon-overhead
(a) Under the Moon the tidal acceleration points up, away from the centre of the Earth, and its size is $a_M = 1.10 \times 10^{-6}\ \mathrm{m/s^2}$. The weight that the scale feels drops by the fraction $a_M/g = 1.1 \times 10^{-7}$. (b) $70\ \mathrm{kg} \times 1.1 \times 10^{-7} \sim 8 \times 10^{-6}\ \mathrm{kg}$, about 8 mg, the mass of a grain of sand about 2 mm across. (c) On the far side the tidal acceleration also points away from the centre of the Earth (@fig:tidal-field), so the reading drops by the same amount. With the Moon on the horizon the tidal acceleration points down, with half the size, and the reading rises by about 4 mg.
:::

::: answer exr:black-hole
(a) $5.31 \times 10^3\ \mathrm{m/s^2}$, or 541 $g$. (b) 8150 km. (c) 29.5 km. (d) About $1 \times 10^{-3}\ \mathrm{m/s^2}$.
:::

::: solution exr:black-hole
(a) $GM = 10 \times \const{GM_sun} = \qty{1.327e21}{m^3/s^2}$. Along the line to the black hole, @eq:tidal-acceleration gives the difference $2GML/r^3 = 2 \times 1.327 \times 10^{21} \times 2.0/(10^6)^3 = 5.31 \times 10^3\ \mathrm{m/s^2}$, which is 541 times $g$. The body is pulled apart along its length. No human body can stand this. (b) Put $2GML/r^3 = g$: $r = (2GML/g)^{1/3} = (5.41 \times 10^{20}\ \mathrm{m^3})^{1/3} = 8.15 \times 10^6\ \mathrm{m}$, or 8150 km. (c) $r_s = 2GM/c^2 = 2.654 \times 10^{21}/(8.988 \times 10^{16})\ \mathrm{m} = 2.95 \times 10^4\ \mathrm{m}$, or 29.5 km. The fatal tides start far outside the horizon. (d) Now $GM = 5.31 \times 10^{26}\ \mathrm{m^3/s^2}$ and $r_s = 1.18 \times 10^{10}\ \mathrm{m}$. The difference is $2GML/r_s^3 = 1.3 \times 10^{-3}\ \mathrm{m/s^2}$. Because $r_s$ is proportional to $M$, the tide at the horizon is proportional to $1/M^2$. An astronaut can cross the horizon of a black hole of millions of solar masses and feel nothing.
:::

::: answer exr:boston-tide-data
(a) 3.04 m at spring tide and 2.28 m at neap tide. The measured range goes outside both, up to 3.72 m and down to 2.16 m. (b) Up to 0.44 m either way, so two neap tides can differ by up to 0.88 m, enough for the 0.63 m. (c) The equilibrium tide gives the periods but not the heights.
:::

::: solution exr:boston-tide-data
(a) At spring tide the two high waters come together, and the range is $2(1.33 + 0.19) = 3.04\ \mathrm{m}$. At neap tide the high water of one falls on the low water of the other, and the range is $2(1.33 - 0.19) = 2.28\ \mathrm{m}$. The largest measured range, 3.72 m, is 0.68 m above the first, and the smallest, 2.16 m, is 0.12 m below the second. So M2 and S2 do not explain the extremes. (b) N2 adds to M2 when the Moon is near the nearest point of its orbit and takes away from it near the farthest point. It changes the range by up to $\pm 2 \times 0.22\ \mathrm{m}$, so two tides at the same phase of the Moon can differ by up to $4 \times 0.22 = 0.88\ \mathrm{m}$. That is more than the measured 0.63 m. The daily periods K1 and O1 and the weather change the range of each day as well. (c) In the record S2 is $0.19/1.33 = 0.14$ of M2, three times less than the 0.46 of the equilibrium tide. The forces of the Sun and of the Moon have the same shape, so the difference comes from the way the ocean answers each period. The equilibrium tide gives the periods and the relative sizes of the forces. It does not give the heights of the tide at a port.
:::

::: answer exr:equilibrium-tide
(b) $h = \dfrac{GMR^2}{2gd^3}(3\cos^2\theta - 1) + \text{const}$. (c) The constant is zero, which gives @eq:equilibrium-tide. (d) $H = 0.358\ \mathrm{m}$ for the Moon and $0.165\ \mathrm{m}$ for the Sun.
:::

::: hint exr:equilibrium-tide
(a) Write $U$ with $\mathbf{r} = (x, y, z)$ and $\hat{\mathbf{d}} = (1, 0, 0)$, then take the three partial derivatives. (b) On the surface, at $r = R$, the sum $gh + U$ is the same at every point. (c) The average of $\cos^2\theta$ over the surface of a sphere is $1/3$. (d) Write $g = GM_E/R^2$ in the result of (b).
:::

::: answer exr:merry-go-round-aim
(a) $\beta = 38.2^\circ$, ahead of the friend, in the direction of the turn. (b) The ball leaves at the angle $\beta$ to the left of the line to the friend, and the Coriolis force bends it to the right, onto the friend. (c) $\beta = 19.1^\circ$.
:::

::: solution exr:merry-go-round-aim
(a) In the frame of the ground the ball moves on a straight line at 3.0 m/s and reaches the rim after $t = R/v = 0.667\ \mathrm{s}$, as in @ex:merry-go-round-throw. The friend must be at the point where it arrives. In this time the friend moves round the rim by $\Omega t = 0.667\ \mathrm{rad} = 38.2^\circ$, anticlockwise. So the child aims $38.2^\circ$ ahead of the friend, in the direction of the turn. (b) The child is on the axis, so the ball leaves in the rotating frame with the same velocity, at $38.2^\circ$ to the left of the line to the friend. The Coriolis force pushes it to the right of its motion, and the path curves onto the friend. (c) $t = 2.0/6.0\ \mathrm{s} = 0.333\ \mathrm{s}$, so $\beta = 0.333\ \mathrm{rad} = 19.1^\circ$. A faster throw spends less time in the air and needs less aim.
:::

::: answer exr:rotating-axes-2d
See the solution.
:::

::: solution exr:rotating-axes-2d
Write $C = \cos\Omega t$ and $S = \sin\Omega t$, so $\dot C = -\Omega S$ and $\dot S = \Omega C$. The first derivatives are
$$ \dot x = (\dot x' - \Omega y')C - (\dot y' + \Omega x')S, \qquad \dot y = (\dot x' - \Omega y')S + (\dot y' + \Omega x')C. $$
Differentiate again. The parts with $C$ and $S$ sort into
$$ \ddot x = (\ddot x' - 2\Omega\dot y' - \Omega^2 x')C - (\ddot y' + 2\Omega\dot x' - \Omega^2 y')S, $$
$$ \ddot y = (\ddot x' - 2\Omega\dot y' - \Omega^2 x')S + (\ddot y' + 2\Omega\dot x' - \Omega^2 y')C. $$
The force has the same rule between its parts: $F_x = F'_x C - F'_y S$ and $F_y = F'_x S + F'_y C$. So $m\ddot x = F_x$ and $m\ddot y = F_y$ hold if and only if $m(\ddot x' - 2\Omega\dot y' - \Omega^2 x') = F'_x$ and $m(\ddot y' + 2\Omega\dot x' - \Omega^2 y') = F'_y$, which are the two equations. For $\boldsymbol{\Omega} = \Omega\,\mathbf{e}_z$, $\boldsymbol{\Omega} \times \mathbf{v}' = \Omega(-\dot y', \dot x', 0)$ and $\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) = -\Omega^2(x', y', 0)$. Then @eq:rotating-newton, with $\dot{\boldsymbol{\Omega}} = 0$, has the parts $m\ddot x' = F'_x + 2m\Omega\dot y' + m\Omega^2 x'$ and $m\ddot y' = F'_y - 2m\Omega\dot x' + m\Omega^2 y'$, the same equations.
:::

::: answer exr:space-station
(a) $\Omega = 0.313\ \mathrm{rad/s}$, 2.99 turns a minute, with a period of 20.1 s. (b) 1.8 percent. (c) 1.065 with the spin and 0.937 against it. The Coriolis force gives most of the change.
:::

::: solution exr:space-station
(a) A person at rest on the floor feels the centrifugal force $m\Omega^2 r$, so $\Omega^2 r = g$ and $\Omega = \sqrt{\const{g}/\qty{100}{m}} = \qty{0.313}{rad/s}$. The period is $2\pi/\Omega = 20.1\ \mathrm{s}$, and the rate is $60/20.1 = 2.99$ turns a minute. (b) The centrifugal force per unit mass $\Omega^2\rho$ is proportional to the distance from the axis. The head is at 98.2 m, so it is smaller by $1.8/100$, or 1.8 percent. (c) The floor moves at $\Omega r = 31.32\ \mathrm{m/s}$ in the frame of the stars. With the spin she moves at 32.32 m/s on the circle, so the floor must push with $m(\qty{32.32}{m/s})^2/\qty{100}{m} = 1.065\,mg$. Against the spin she moves at 30.32 m/s, and the push is $0.937\,mg$. In the frame of the station, the Coriolis force $2m\Omega v'$ points outward when she walks with the spin and inward when she walks against it. It is $2 \times \qty{0.313}{rad/s} \times \qty{1.0}{m/s}/\const{g} = 0.064$ of her weight. The rest, $v'^2/(rg) = 0.001$, comes from her motion on the curved floor. A small station has a large $\Omega$, and these changes are one reason to make stations large.
:::

::: answer exr:euler-turntable
(a) The Euler force, along the circle and against the turn, and the centrifugal force, outward. (b) $\Omega = 5.42\ \mathrm{rad/s}$ at $t = 2.71\ \mathrm{s}$. (c) Forward, along the circle in the direction of the turn.
:::

::: hint exr:euler-turntable
(a) Use @def:rotating-inertial-forces with $\mathbf{v}' = 0$, because the coin is at rest on the turntable before it slides. (b) The Euler force per unit mass, $\dot\Omega r$, is constant, and the centrifugal force per unit mass, $\Omega^2 r$, grows. They are at right angles, so the friction must balance their sum, of size $r\sqrt{\dot\Omega^2 + \Omega^4}$. The coin slides when this sum reaches $\mu g$. (c) At the start $\Omega = 0$.
:::

::: answer exr:scale-equator
(a) 0.242 kg less. (b) 0.370 kg. (c) 1.41 h.
:::

::: solution exr:scale-equator
(a) At a pole the centrifugal force is zero. At the equator it points up, with the size $m\Omega^2 R = \qty{70.0}{kg} \times \qty{0.0339}{m/s^2} = \qty{2.37}{N}$, so the scale reads less by $\qty{2.37}{N}/\const{g} = \qty{0.242}{kg}$. (b) The force on the scale is $m$ times the local free fall, so the readings differ by $\qty{70.0}{kg} \times (\qty{9.8322}{m/s^2} - \qty{9.7803}{m/s^2})/\const{g} = \qty{0.370}{kg}$. The flat shape of the Earth adds about a half to the effect of the turn. (c) The person weighs nothing when $\Omega^2 R = g$, that is $\Omega = \sqrt{g/R} = 1.240 \times 10^{-3}\ \mathrm{rad/s}$. The day would last $2\pi/\Omega = 5066\ \mathrm{s} = 1.41\ \mathrm{h}$, the period of a satellite that skims the ground.
:::

::: answer exr:bead-on-rod
(b) After 1.15 s, at 0.980 m/s along the rod. (c) 0.196 N; it balances the Coriolis force.
:::

::: solution exr:bead-on-rod
(a) In the frame of the rod, the bead moves only along the rod. Along the rod the only force is the centrifugal force $m\Omega^2 r$, outward: the push of the rod is at right angles to it, and the weight is balanced by the vertical push of the rod. So $m\ddot r = m\Omega^2 r$. For $r = r_0\cosh(\Omega t)$, $\ddot r = \Omega^2 r_0\cosh(\Omega t) = \Omega^2 r$, with $r = r_0$ and $\dot r = 0$ at $t = 0$. (b) The bead reaches the end when $\cosh(\Omega t) = 0.50/0.10 = 5$, so $\Omega t = 2.292$ and $t = 1.15\ \mathrm{s}$. Its speed along the rod is $\dot r = r_0\Omega\sinh(\Omega t) = \Omega\sqrt{r^2 - r_0^2} = 2.0 \times \sqrt{0.25 - 0.01}\ \mathrm{m/s} = 0.980\ \mathrm{m/s}$. (c) The bead moves outward with the velocity $\dot r$ in the frame of the rod, so the Coriolis force $2m\Omega\dot r$ pushes it sideways, against the turn. The rod holds it on the rod, so the rod pushes it with $2 \times 0.050 \times 2.0 \times 0.980\ \mathrm{N} = 0.196\ \mathrm{N}$ in the sense of the turn. In the frame of the ground this push is what makes the bead turn faster and faster as it moves out.
:::

::: answer exr:liquid-surface
(c) At 13.2 rad/s, 2.10 turns a second. The bucket must be at least 0.20 m tall.
:::

::: solution exr:liquid-surface
(a) A small piece of water of mass $m$ at the surface has the potential energy $m g z - \tfrac12 m\Omega^2\rho^2$ in the frame of the bucket. The surface of a liquid at rest is a surface of constant potential energy, so $g z - \tfrac12\Omega^2\rho^2$ is constant. With $z = 0$ on the axis, $z = \Omega^2\rho^2/2g$. (b) Let $R$ be the radius of the bucket and $k = \Omega^2/2g$. The mean height is $\frac{1}{\pi R^2}\int_0^R k\rho^2\, 2\pi\rho\,\mathrm{d}\rho = \tfrac12 kR^2$, half the height at the wall. The volume of the water stays the same, so the mean level stays at the level at rest. The centre is $\tfrac12 kR^2$ below it, and the wall $\tfrac12 kR^2$ above it. (c) The centre reaches the bottom when $\tfrac12 kR^2 = 0.10\ \mathrm{m}$, so $\Omega^2R^2/2g = 0.20\ \mathrm{m}$ and $\Omega = \sqrt{2 \times \const{g} \times \qty{0.20}{m}}/\qty{0.15}{m} = 13.2\ \mathrm{rad/s}$, that is 2.10 turns a second. The water at the wall then stands 0.20 m above the bottom, so the bucket must be at least that tall.
:::

::: answer exr:foucault-latitude
(a) $4.16^\circ$ an hour, once in 86.5 h. (c) $29.9^\circ$.
:::

::: solution exr:foucault-latitude
(a) At the pole the rate is $360^\circ/23.934\ \mathrm{h} = 15.04^\circ$ an hour. By @eq:foucault-rate, in Da Nang it is $15.04 \times \sin 16.05^\circ = 4.16^\circ$ an hour, and a full turn takes $360/4.16 = 86.5$ hours. (b) Multiply $15.04^\circ$ an hour by the sine of your latitude. (c) A full turn takes $23.934\ \mathrm{h}/\sin\lambda$. For 48 h, $\sin\lambda = 23.934/48 = 0.4986$, so $\lambda = 29.9^\circ$.
:::

::: answer exr:cannon-ball
(a) 333 m/s and 294 m/s. (b) 61.9 m east. (c) 18.2 m west. (d) 43.7 m east of the target.
:::

::: solution exr:cannon-ball
(a) The horizontal speed is $20\,000\ \mathrm{m}/60\ \mathrm{s} = 333.3\ \mathrm{m/s}$. The shell rises for half the flight, so its vertical speed at the start is $g T/2 = 294.3\ \mathrm{m/s}$. (b) The acceleration $2\Omega v'_y\sin\lambda$ is constant, so the deflection is $\tfrac12(2\Omega v'_y\sin\lambda)T^2 = \Omega v'_y T^2\sin\lambda = 7.292 \times 10^{-5} \times 333.3 \times 3600 \times 0.7071\ \mathrm{m} = 61.9\ \mathrm{m}$ to the east. (c) With $v'_z = gT/2 - gt$, the acceleration along $x$ is $-2\Omega\cos\lambda\,(gT/2 - gt)$. Integrate twice from 0 to $T$: $-2\Omega\cos\lambda\,(gT^3/4 - gT^3/6) = -\Omega\cos\lambda\,gT^3/6$. This is $\qty{7.292e-5}{rad/s} \times 0.7071 \times \const{g} \times (\qty{60}{s})^3/6 = 18.2\ \mathrm{m}$ to the west. On the way up the shell is pushed west, and on the way down east. The push to the west comes first, so the shell drifts west during the whole flight. The push to the east on the way down only stops the drift at the landing. (d) The sum is $61.9 - 18.2 = 43.7\ \mathrm{m}$ to the east of the target. The deflection is small next to the range, so the speeds of (a) are good enough.
:::

::: answer exr:football-kick
(a) 3.60 s and 63.7 m. (b) 11.8 mm east and 3.9 mm west. (c) No: the net 8 mm is less than a tenth of the ball.
:::

::: solution exr:football-kick
(a) The ball leaves with the horizontal speed $v'_y$ and the vertical speed $v'_z$, both $25\cos 45^\circ\ \mathrm{m/s} = 17.68\ \mathrm{m/s}$. It flies for $T = 2v'_z/g = 3.604\ \mathrm{s}$ and lands $17.68 \times 3.604\ \mathrm{m} = 63.7\ \mathrm{m}$ away. (b) As in @exr:cannon-ball, the horizontal motion gives $\Omega v'_y T^2\sin\lambda = 7.292 \times 10^{-5} \times 17.68 \times 12.99 \times 0.7071\ \mathrm{m} = 11.8\ \mathrm{mm}$ east, and the vertical motion gives $\Omega\cos\lambda\,g T^3/6 = 3.9\ \mathrm{mm}$ west. (c) The net deflection is about 8 mm to the east, less than a tenth of the size of the ball. A light wind or a small error of the foot moves the ball by metres. The Coriolis force is of no use to the player.
:::

::: answer exr:foucault-no-coriolis
(a) With `-lat 0` the plane does not turn: the pendulum swings on one line. (b) About $10.3^\circ$, equal to $200 \times 0.0517^\circ$. (c) Anticlockwise, at about $8.39^\circ$ an hour.
:::

::: solution exr:foucault-no-coriolis
(a) In Paris the angle in `turn.csv` grows on a straight line to $272^\circ$ in 24 h, at $11.33^\circ$ an hour. With `-lat 0` it stays at zero. With no Coriolis term, @eq:foucault-equations are two separate oscillators with the same frequency $\omega_0$, and a ball let go from rest swings on a line that does not turn. So all the turn of the plane comes from the Coriolis force. (b) Find the angle of two turning points one period apart. The turn of one period is $11.33^\circ$ an hour times $16.42\ \mathrm{s}/3600\ \mathrm{s}$, $0.0517^\circ$, so with the rotation 200 times larger it is $10.3^\circ$. The program gives the same: the turn is proportional to $\Omega$. (c) At $-33.9^\circ$, $\sin\lambda < 0$, so the plane turns anticlockwise, at $15.04 \times \sin 33.9^\circ = 8.39^\circ$ an hour.
:::

::: answer exr:foucault-equations
(c) The plane turns clockwise in the northern half of the Earth, at $\Omega\sin\lambda$. (d) $w = A\cos\omega t + \mathrm{i}(\Omega_z A/\omega)\sin\omega t$, with $\omega = \sqrt{\omega_0^2 + \Omega_z^2}$.
:::

::: hint exr:foucault-equations
(a) Add the first equation to $\mathrm{i}$ times the second. (b) Differentiate the product twice; the terms with $\dot w$ cancel, and the two terms with $\Omega_z^2 w$ add up to $\Omega_z^2 w$. (c) The equation for $w$ is that of a pendulum with no Coriolis term, so $w$ swings on a fixed line or a fixed thin ellipse. Multiplying by $\mathrm{e}^{-\mathrm{i}\Omega_z t}$ turns a point of the plane by the angle $-\Omega_z t$. (d) Find $\zeta(0)$ and $\dot\zeta(0)$, and from them $w(0) = A$ and $\dot w(0) = \mathrm{i}\Omega_z A$. At an end of the swing, find the velocity $\dot\zeta$ of the ball.
:::

::: answer exr:electron-tube
(a) $0.313c$. (b) $\gamma = 1.049$, $v = 0.302c$. (c) 3.6 percent.
:::

::: solution exr:electron-tube
(a) $v/c = \sqrt{2K/mc^2} = \sqrt{2 \times 25/511.0} = 0.313$. (b) $\gamma = 1 + K/mc^2 = 1 + 25/511.0 = 1.0489$. Then $v/c = \sqrt{1 - 1/\gamma^2} = 0.302$. (c) $0.313/0.302 = 1.036$, so Newton's speed is 3.6 percent too large. At 25 keV the correction is already a few percent.
:::

::: answer exr:marble-lab
(a) $1.08\ \mathrm{m/s^2}$ and 6.9 cm. (b) 14 percent. (c) About $6.9$ per metre.
:::

::: solution exr:marble-lab
(a) $2\Omega v = 2 \times 1.92 \times 0.28\ \mathrm{m/s^2} = 1.08\ \mathrm{m/s^2}$. The radius of curvature is $1/14.4\ \mathrm{m} = 6.9\ \mathrm{cm}$, so the path in the frame of the turntable is strongly curved. (b) At 4 cm from the axis, $\Omega^2 r = 1.92^2 \times 0.04\ \mathrm{m/s^2} = 0.147\ \mathrm{m/s^2}$, which is 14 percent of the Coriolis acceleration. Near the edge of the window the centrifugal force pushes the marble outward and adds to the bend of the path, so the fitted curvature is a little too large. A smaller window makes this bias smaller, but it has fewer points and so a larger uncertainty. (c) By @eq:marble-curvature the curvature is $2\Omega/v$, so it halves: $2 \times 1.92/0.56$ per metre, about 6.9 per metre.
:::

::: answer exr:equivalence-data
(a) Near 2078, between about 2071 and 2087. (b) 4.3 standard uncertainties. (c) No: the pull is 1.3.
:::

::: solution exr:equivalence-data
(a) From $6.9 \times 10^{-15}$ to $10^{-17}$ is $\log_{10}(6.9 \times 10^{-15}/10^{-17}) = 2.84$ orders of magnitude. At 0.51 orders each decade this takes 56 years, so the trend reaches $10^{-17}$ near 2078. With 0.58 and 0.44 orders each decade it takes 49 or 65 years: between about 2071 and 2087. Such a forecast is weak: the trend is a description of the past. (b) $(1 \times 10^{-14} - (-1.5 \times 10^{-15}))/(2.7 \times 10^{-15}) = 4.3$. MICROSCOPE excludes the prediction. (c) The pull is $1.3/1.0 = 1.3$. A result within two standard uncertainties of zero is what random errors give about 95 times in 100, so it is no evidence of a violation. They stated a bound.
:::
